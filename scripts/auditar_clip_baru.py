"""Audita un video crudo con FFmpeg silencedetect y faster-whisper (small, int8).

Detecta silencios muertos (> 0.45 s), obtiene marcas de tiempo palabra por palabra
y sugiere segmentos de habla limpios listos para `preparar_clip_baru.py`.
"""

from __future__ import annotations

import argparse
import json
import re
import subprocess
import tempfile
from pathlib import Path

from faster_whisper import WhisperModel

from baru_hf_common import probe_duration


def detect_silences(wav_path: Path, noise_db: str = "-35dB", min_dur: float = 0.45) -> list[dict[str, float]]:
    """Ejecuta ffmpeg silencedetect sobre el audio WAV mono."""
    proc = subprocess.run(
        [
            "ffmpeg",
            "-hide_banner",
            "-i",
            str(wav_path),
            "-af",
            f"silencedetect=noise={noise_db}:d={min_dur}",
            "-f",
            "null",
            "-",
        ],
        capture_output=True,
        text=True,
        check=True,
    )
    silences: list[dict[str, float]] = []
    cur_start: float | None = None
    for line in proc.stderr.splitlines():
        m_start = re.search(r"silence_start:\s*([0-9.]+)", line)
        if m_start:
            cur_start = float(m_start.group(1))
        m_end = re.search(r"silence_end:\s*([0-9.]+)\s*\|\s*silence_duration:\s*([0-9.]+)", line)
        if m_end and cur_start is not None:
            silences.append(
                {
                    "start": round(cur_start, 3),
                    "end": round(float(m_end.group(1)), 3),
                    "duration": round(float(m_end.group(2)), 3),
                }
            )
            cur_start = None
    return silences


def suggest_speech_segments(
    duration: float, silences: list[dict[str, float]], pad: float = 0.12
) -> list[list[float]]:
    """Convierte la lista de silencios en segmentos activos con margen natural."""
    segments: list[list[float]] = []
    cursor = 0.0
    for s in silences:
        seg_end = min(duration, s["start"] + pad)
        if seg_end - cursor >= 0.35:
            segments.append([round(max(0.0, cursor), 3), round(seg_end, 3)])
        cursor = max(cursor, s["end"] - pad)
    if duration - cursor >= 0.35:
        segments.append([round(max(0.0, cursor), 3), round(duration, 3)])
    return segments or [[0.0, round(duration, 3)]]


def main() -> None:
    parser = argparse.ArgumentParser(description="Audita un clip crudo BARU con Whisper y silencedetect.")
    parser.add_argument("--src", required=True, help="Ruta al video crudo (ej. media-entrada/videos/clip.mp4)")
    parser.add_argument("--out-json", required=True, help="Ruta de salida para el JSON de auditoría")
    parser.add_argument("--language", default="es", help="Idioma para faster-whisper (default: es)")
    parser.add_argument("--silence-min", type=float, default=0.45, help="Umbral mínimo de silencio (s)")
    parser.add_argument("--noise-db", default="-35dB", help="Umbral de ruido para silencedetect")
    args = parser.parse_args()

    src_path = Path(args.src).resolve()
    out_path = Path(args.out_json).resolve()
    out_path.parent.mkdir(parents=True, exist_ok=True)

    duration = probe_duration(src_path)

    with tempfile.TemporaryDirectory(prefix="baru_audit_") as tmp:
        wav_path = Path(tmp) / "audio_16k.wav"
        subprocess.run(
            [
                "ffmpeg",
                "-y",
                "-loglevel",
                "error",
                "-i",
                str(src_path),
                "-vn",
                "-ac",
                "1",
                "-ar",
                "16000",
                "-c:a",
                "pcm_s16le",
                str(wav_path),
            ],
            check=True,
        )

        silences = detect_silences(wav_path, noise_db=args.noise_db, min_dur=args.silence_min)
        model = WhisperModel("small", device="cpu", compute_type="int8")
        segments_iter, info = model.transcribe(
            str(wav_path),
            language=args.language,
            word_timestamps=True,
            vad_filter=True,
        )

        words: list[dict[str, object]] = []
        full_text_parts: list[str] = []
        for seg in segments_iter:
            full_text_parts.append(seg.text.strip())
            if seg.words:
                for w in seg.words:
                    words.append(
                        {
                            "word": w.word.strip(),
                            "start": round(float(w.start), 3),
                            "end": round(float(w.end), 3),
                            "prob": round(float(w.probability), 3),
                        }
                    )

    suggested = suggest_speech_segments(duration, silences)
    report = {
        "source": str(src_path),
        "duration": duration,
        "language": info.language,
        "silence_threshold_sec": args.silence_min,
        "silences": silences,
        "suggested_segments": suggested,
        "transcript": " ".join(full_text_parts).strip(),
        "words": words,
    }
    out_path.write_text(json.dumps(report, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(
        f"Auditoria lista: {out_path} | duracion={duration}s | silencios={len(silences)} | "
        f"segmentos_sugeridos={len(suggested)} | palabras={len(words)}"
    )


if __name__ == "__main__":
    main()
