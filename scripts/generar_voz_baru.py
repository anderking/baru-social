"""Genera locución natural en español latino (edge-tts) y BGM opcional cálida para BARU.

Uso rápido:
  python scripts/generar_voz_baru.py --config mi_guion.json --out-dir videos-hyperframes/mi-reel/assets --with-bgm
  python scripts/generar_voz_baru.py --text "Barras de chocolate BARU..." --out-dir videos-hyperframes/mi-reel/assets
"""

from __future__ import annotations

import argparse
import asyncio
import json
import math
import random
import struct
import subprocess
import tempfile
import wave
from pathlib import Path
from typing import Any

import edge_tts

from baru_hf_common import probe_duration

DEFAULT_VOICE = "es-VE-SebastianNeural"
DEFAULT_RATE = "+0%"
DEFAULT_PITCH = "+0Hz"


async def synth_scene(
    idx: int,
    text: str,
    voice: str,
    rate: str,
    tmp_dir: Path,
    pitch: str = DEFAULT_PITCH,
) -> tuple[Path, float, list[dict[str, Any]]]:
    """Sintetiza una escena con edge-tts y captura marcas WordBoundary."""
    mp3_path = tmp_dir / f"scene_{idx:02d}.mp3"
    communicate = edge_tts.Communicate(
        text, voice, rate=rate, pitch=pitch, boundary="WordBoundary"
    )
    words: list[dict[str, Any]] = []
    with open(mp3_path, "wb") as f:
        async for chunk in communicate.stream():
            if chunk["type"] == "audio":
                f.write(chunk["data"])
            elif chunk["type"] == "WordBoundary":
                words.append(
                    {
                        "word": chunk["text"],
                        "start": round(chunk["offset"] / 10_000_000.0, 3),
                        "end": round((chunk["offset"] + chunk["duration"]) / 10_000_000.0, 3),
                    }
                )
    dur = probe_duration(mp3_path)
    return mp3_path, dur, words


def align_with_whisper(audio_path: Path, language: str = "es") -> list[dict[str, Any]]:
    """Respaldo con faster-whisper (small, int8) si WordBoundary viene vacío."""
    from faster_whisper import WhisperModel

    model = WhisperModel("small", device="cpu", compute_type="int8")
    segments_iter, _ = model.transcribe(
        str(audio_path), language=language, word_timestamps=True, vad_filter=True
    )
    words: list[dict[str, Any]] = []
    for seg in segments_iter:
        if seg.words:
            for w in seg.words:
                words.append(
                    {
                        "word": w.word.strip(),
                        "start": round(float(w.start), 3),
                        "end": round(float(w.end), 3),
                    }
                )
    return words


def generate_warm_chocolateria_bgm(
    out_wav: Path, total_sec: float, scenes: list[dict[str, Any]]
) -> None:
    """Sintetiza una pista instrumental cálida (92 BPM, Rhodes + bajo suave + chimes)."""
    sr = 44100
    n_samples = int((total_sec + 0.8) * sr)
    bpm = 92.0
    beat_sec = 60.0 / bpm
    bar_sec = beat_sec * 4.0

    # Progresión cálida de pastelería / chocolatería: Fmaj7 -> Dm9 -> Bbmaj7 -> C13
    chords = [
        [174.61, 220.00, 261.63, 329.63],  # Fmaj7
        [146.83, 220.00, 261.63, 329.63],  # Dm9
        [233.08, 293.66, 349.23, 440.00],  # Bbmaj7
        [130.81, 220.00, 293.66, 349.23],  # C13
    ]
    bass_roots = [87.31, 73.42, 58.27, 65.41]
    chime_times = [s["start"] for s in scenes[1:]]
    rng = random.Random(2026)
    lp_noise = 0.0

    with wave.open(str(out_wav), "w") as wf:
        wf.setnchannels(1)
        wf.setsampwidth(2)
        wf.setframerate(sr)
        frames = bytearray()

        for i in range(n_samples):
            t = i / sr
            master_env = 1.0
            if t < 0.40:
                master_env *= t / 0.40
            if t > total_sec - 1.0:
                master_env *= max(0.0, (total_sec - t) / 1.0)

            bar_idx = int(t // bar_sec) % len(chords)
            bar_t = t % bar_sec
            beat_pos = bar_t / beat_sec

            chord = chords[bar_idx]
            chord_t = bar_t % (bar_sec * 0.5)
            rhodes_env = (1.0 - math.exp(-chord_t * 45.0)) * math.exp(-chord_t * 1.45)
            rhodes = 0.0
            for f in chord:
                rhodes += 0.13 * math.sin(2.0 * math.pi * f * t)
            rhodes *= rhodes_env * 0.24

            bass_f = bass_roots[bar_idx]
            bass_env = (1.0 - math.exp(-bar_t * 32.0)) * math.exp(-bar_t * 1.1)
            bass = 0.14 * math.sin(2.0 * math.pi * bass_f * t) * bass_env

            kick = 0.0
            for kb, amp in ((0.0, 0.15), (2.0, 0.13)):
                dt = (beat_pos - kb) * beat_sec
                if 0.0 <= dt < 0.15:
                    kf = 52.0 + 68.0 * math.exp(-dt * 34.0)
                    kick += amp * math.sin(2.0 * math.pi * kf * dt) * math.exp(-dt * 18.0)

            noise = rng.uniform(-1.0, 1.0)
            lp_noise = lp_noise * 0.88 + noise * 0.12
            shaker = 0.0
            eighth_t = ((beat_pos * 2.0) % 1.0) * (beat_sec * 0.5)
            if 0.0 <= eighth_t < 0.03:
                shaker = 0.018 * (noise - lp_noise) * math.exp(-eighth_t * 110.0)

            val = (rhodes + bass + kick + shaker) * master_env

            for ct in chime_times:
                dt = t - ct
                if 0.0 <= dt < 0.35:
                    env = (1.0 - math.exp(-dt * 140.0)) * math.exp(-dt * 9.0)
                    val += 0.07 * math.sin(2.0 * math.pi * 880.0 * dt) * env

            sample = int(max(-1.0, min(1.0, val)) * 32767)
            frames.extend(struct.pack("<h", sample))
        wf.writeframes(frames)


async def build_voiceover(
    scenes: list[dict[str, Any]],
    out_dir: Path,
    voice: str = DEFAULT_VOICE,
    rate: str = DEFAULT_RATE,
    pitch: str = DEFAULT_PITCH,
    gap: float = 0.25,
    lead_in: float = 0.25,
    with_bgm: bool = False,
    force_whisper: bool = False,
    continuous: bool = False,
) -> dict[str, Any]:
    """Sintetiza escenas, concatena con FFmpeg normalizado y genera audio_meta.json."""
    out_dir.mkdir(parents=True, exist_ok=True)
    cursor = lead_in
    timeline_scenes: list[dict[str, Any]] = []
    all_words: list[dict[str, Any]] = []

    with tempfile.TemporaryDirectory(prefix="baru_tts_") as tmp:
        tmp_dir = Path(tmp)
        concat_inputs: list[tuple[Path, float, float]] = []

        if continuous:
            full_text = " ".join(str(sc["text"]).strip() for sc in scenes if sc.get("text"))
            mp3_path, raw_dur, words = await synth_scene(
                0, full_text, voice, rate, tmp_dir, pitch=pitch
            )
            if force_whisper or not words:
                words = align_with_whisper(mp3_path)
            last_end = max((float(w["end"]) for w in words), default=raw_dur)
            usable_dur = min(raw_dur, round(last_end + 0.14, 3))
            start_t = round(cursor, 3)
            end_t = round(start_t + usable_dur, 3)
            timeline_scenes.append(
                {
                    "id": "narracion_continua",
                    "start": start_t,
                    "end": end_t,
                    "audioDur": round(usable_dur, 3),
                }
            )
            for w in words:
                all_words.append(
                    {
                        "word": w["word"],
                        "start": round(start_t + float(w["start"]), 3),
                        "end": round(start_t + float(w["end"]), 3),
                        "scene": "narracion_continua",
                    }
                )
            concat_inputs.append((mp3_path, start_t, usable_dur))
            cursor = end_t
        else:
            for idx, sc in enumerate(scenes):
                sc_id = sc.get("id") or f"escena_{idx + 1}"
                sc_voice = sc.get("voice", voice)
                sc_rate = sc.get("rate", rate)
                sc_pitch = sc.get("pitch", pitch)
                sc_gap = float(sc.get("gap", gap))
                mp3_path, raw_dur, words = await synth_scene(
                    idx, sc["text"], sc_voice, sc_rate, tmp_dir, pitch=sc_pitch
                )
                if force_whisper or not words:
                    words = align_with_whisper(mp3_path)

                last_end = max((float(w["end"]) for w in words), default=raw_dur)
                usable_dur = min(raw_dur, round(last_end + 0.10, 3))
                start_t = round(cursor, 3)
                end_t = round(start_t + usable_dur + sc_gap, 3)
                timeline_scenes.append(
                    {
                        "id": sc_id,
                        "start": start_t,
                        "end": end_t,
                        "audioDur": round(usable_dur, 3),
                        "gapAfter": sc_gap,
                    }
                )
                display_words = sc.get("display_words")
                for w_idx, w in enumerate(words):
                    word_txt = (
                        display_words[w_idx]
                        if isinstance(display_words, list) and w_idx < len(display_words)
                        else w["word"]
                    )
                    all_words.append(
                        {
                            "word": word_txt,
                            "start": round(start_t + float(w["start"]), 3),
                            "end": round(start_t + float(w["end"]), 3),
                            "scene": sc_id,
                        }
                    )
                concat_inputs.append((mp3_path, start_t, usable_dur))
                cursor = end_t

        total_sec = round(cursor + 0.45, 2)
        vo_out = out_dir / "voiceover.mp3"

        cmd = ["ffmpeg", "-y", "-loglevel", "error"]
        filter_parts: list[str] = []
        for idx, (path, st, trim_dur) in enumerate(concat_inputs):
            cmd.extend(["-i", str(path)])
            delay_ms = int(round(st * 1000))
            filter_parts.append(
                f"[{idx}:a]atrim=start=0:end={trim_dur:.3f},asetpts=PTS-STARTPTS,"
                f"adelay={delay_ms}|{delay_ms}[a{idx}]"
            )

        mix_inputs = "".join(f"[a{idx}]" for idx in range(len(concat_inputs)))
        filter_parts.append(
            f"{mix_inputs}amix=inputs={len(concat_inputs)}:normalize=0,"
            "highpass=f=80,lowpass=f=10500,equalizer=f=220:t=q:w=1.2:g=1.6,"
            f"loudnorm=I=-16:TP=-1.5:LRA=8,aresample=48000,apad=whole_dur={total_sec:.3f}[vo]"
        )
        cmd.extend(
            [
                "-filter_complex",
                ";".join(filter_parts),
                "-map",
                "[vo]",
                "-b:a",
                "192k",
                "-t",
                str(total_sec),
                str(vo_out),
            ]
        )
        subprocess.run(cmd, check=True)

        bgm_file = None
        if with_bgm:
            bgm_wav = tmp_dir / "bgm.wav"
            bgm_mp3 = out_dir / "bgm.mp3"
            generate_warm_chocolateria_bgm(bgm_wav, total_sec, timeline_scenes)
            subprocess.run(
                [
                    "ffmpeg",
                    "-y",
                    "-loglevel",
                    "error",
                    "-i",
                    str(bgm_wav),
                    "-af",
                    "highpass=f=35,aresample=48000,alimiter=limit=0.92",
                    "-b:a",
                    "160k",
                    "-t",
                    str(total_sec),
                    str(bgm_mp3),
                ],
                check=True,
            )
            bgm_file = bgm_mp3.name

    meta = {
        "totalDurationSec": total_sec,
        "voice": voice,
        "rate": rate,
        "voiceoverFile": "voiceover.mp3",
        "bgmFile": bgm_file,
        "scenes": timeline_scenes,
        "words": all_words,
    }
    meta_path = out_dir / "audio_meta.json"
    meta_path.write_text(json.dumps(meta, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    return meta


def main() -> None:
    parser = argparse.ArgumentParser(description="Genera voz en off natural y BGM opcional para BARU.")
    parser.add_argument("--config", help="JSON con {'voice': ..., 'rate': ..., 'scenes': [{'id': ..., 'text': ...}]}")
    parser.add_argument("--text", help="Texto único rápido si no se usa --config")
    parser.add_argument("--out-dir", required=True, help="Carpeta assets/ de destino")
    parser.add_argument("--voice", default=DEFAULT_VOICE, help=f"Voz edge-tts (default: {DEFAULT_VOICE})")
    parser.add_argument("--rate", default=DEFAULT_RATE, help=f"Velocidad edge-tts (default: {DEFAULT_RATE})")
    parser.add_argument("--pitch", default=DEFAULT_PITCH, help=f"Tono edge-tts (default: {DEFAULT_PITCH})")
    parser.add_argument("--gap", type=float, default=0.25, help="Pausa entre escenas en segundos")
    parser.add_argument("--lead-in", type=float, default=0.25, help="Aire inicial en segundos")
    parser.add_argument("--with-bgm", action="store_true", help="Genera bgm.mp3 cálida de acompañamiento")
    parser.add_argument("--whisper-align", action="store_true", help="Fuerza alineación con faster-whisper small/int8")
    parser.add_argument("--continuous", action="store_true", help="Sintetiza todas las escenas en una sola locución fluida")
    args = parser.parse_args()

    if args.config:
        cfg = json.loads(Path(args.config).read_text(encoding="utf-8"))
        scenes = cfg["scenes"]
        voice = cfg.get("voice", args.voice)
        rate = cfg.get("rate", args.rate)
        pitch = cfg.get("pitch", args.pitch)
        continuous = bool(cfg.get("continuous", args.continuous))
    elif args.text:
        scenes = [{"id": "escena_1", "text": args.text}]
        voice = args.voice
        rate = args.rate
        pitch = args.pitch
        continuous = args.continuous
    else:
        raise SystemExit("Debes pasar --config o --text.")

    meta = asyncio.run(
        build_voiceover(
            scenes=scenes,
            out_dir=Path(args.out_dir).resolve(),
            voice=voice,
            rate=rate,
            pitch=pitch,
            gap=args.gap,
            lead_in=args.lead_in,
            with_bgm=args.with_bgm,
            force_whisper=args.whisper_align,
            continuous=continuous,
        )
    )
    print(
        f"Locucion lista: duracion={meta['totalDurationSec']}s | escenas={len(meta['scenes'])} | "
        f"palabras={len(meta['words'])} | voz={meta['voice']}"
    )


if __name__ == "__main__":
    main()
