"""Preprocesa un video grabado de BARU con FFmpeg para Hyperframes (1080x1920, 30 fps).

Recorta segmentos limpios (sin silencios > 0.45 s ni muletillas), deja 0.25-0.50 s de aire
inicial (tpad), elimina marca de agua CapCut opcional (delogo), ajusta velocidad si hace
falta y normaliza audio a -16 LUFS / 48 kHz.
"""

from __future__ import annotations

import argparse
import json
import subprocess
from pathlib import Path


def parse_segments(segments_str: str) -> list[tuple[float, float]]:
    """Convierte '0.5-12.3,13.1-25.0' en lista de tuplas (inicio, fin)."""
    result: list[tuple[float, float]] = []
    for part in segments_str.split(","):
        part = part.strip()
        if not part:
            continue
        s_str, e_str = part.split("-", 1)
        s_val, e_val = float(s_str), float(e_str)
        if e_val <= s_val:
            raise ValueError(f"Segmento inválido: {part}")
        result.append((s_val, e_val))
    if not result:
        raise ValueError("No se encontraron segmentos válidos.")
    return result


def build_clean_clip(
    src: Path,
    out_video: Path,
    segments: list[tuple[float, float]],
    speed: float = 1.0,
    lead_in: float = 0.30,
    delogo: str | None = None,
) -> dict:
    """Ejecuta el pipeline FFmpeg y devuelve el reporte ffprobe del archivo generado."""
    if not (0.25 <= lead_in <= 0.50):
        raise ValueError("lead_in debe estar entre 0.25 y 0.50 segundos.")
    if not (0.5 <= speed <= 2.0):
        raise ValueError("speed fuera de rango seguro (0.5 - 2.0).")

    filter_parts: list[str] = []
    concat_inputs: list[str] = []
    delogo_chain = f",delogo={delogo}" if delogo else ""

    for idx, (s, e) in enumerate(segments):
        v_label = f"v{idx}"
        a_label = f"a{idx}"
        if idx == 0:
            filter_parts.append(
                f"[0:v]trim=start={s}:end={e},setpts=PTS-STARTPTS,"
                f"tpad=start_duration={lead_in}:start_mode=clone{delogo_chain}[{v_label}]"
            )
            delay_ms = int(round(lead_in * 1000))
            filter_parts.append(
                f"[0:a]atrim=start={s}:end={e},asetpts=PTS-STARTPTS,"
                f"adelay={delay_ms}|{delay_ms}[{a_label}]"
            )
        else:
            filter_parts.append(
                f"[0:v]trim=start={s}:end={e},setpts=PTS-STARTPTS{delogo_chain}[{v_label}]"
            )
            filter_parts.append(
                f"[0:a]atrim=start={s}:end={e},asetpts=PTS-STARTPTS[{a_label}]"
            )
        concat_inputs.append(f"[{v_label}][{a_label}]")

    n = len(segments)
    v_speed = f"setpts=PTS/{speed}," if abs(speed - 1.0) > 1e-3 else ""
    a_speed = f"atempo={speed}," if abs(speed - 1.0) > 1e-3 else ""

    filter_complex = (
        ";".join(filter_parts)
        + ";"
        + "".join(concat_inputs)
        + f"concat=n={n}:v=1:a=1[vcat][acat];"
        + f"[vcat]{v_speed}scale=1080:1920:force_original_aspect_ratio=increase,"
        + "crop=1080:1920,fps=30,format=yuv420p[vout];"
        + f"[acat]{a_speed}highpass=f=85,lowpass=f=11000,"
        + "acompressor=threshold=-20dB:ratio=3.0:attack=12:release=140:makeup=2.5dB,"
        + "loudnorm=I=-16:TP=-1.5:LRA=8,aresample=48000[aout]"
    )

    out_video.parent.mkdir(parents=True, exist_ok=True)
    subprocess.run(
        [
            "ffmpeg",
            "-y",
            "-i",
            str(src),
            "-filter_complex",
            filter_complex,
            "-map",
            "[vout]",
            "-map",
            "[aout]",
            "-c:v",
            "libx264",
            "-preset",
            "medium",
            "-crf",
            "18",
            "-g",
            "30",
            "-keyint_min",
            "30",
            "-pix_fmt",
            "yuv420p",
            "-c:a",
            "aac",
            "-b:a",
            "192k",
            str(out_video),
        ],
        check=True,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )

    probe = json.loads(
        subprocess.check_output(
            [
                "ffprobe",
                "-v",
                "error",
                "-show_entries",
                "format=duration",
                "-show_entries",
                "stream=codec_type,width,height,r_frame_rate,duration",
                "-of",
                "json",
                str(out_video),
            ],
            text=True,
        )
    )
    return probe


def main() -> None:
    parser = argparse.ArgumentParser(description="Preprocesa un video crudo de BARU para Hyperframes.")
    parser.add_argument("--src", required=True, help="Video crudo de entrada")
    parser.add_argument("--out", required=True, help="Video limpio de salida (ej. videos-hyperframes/<reel>/assets/clip_clean.mp4)")
    parser.add_argument("--segments", help="Segmentos a conservar: '0.5-12.3,13.1-25.0'")
    parser.add_argument("--audit-json", help="JSON generado por auditar_clip_baru.py (usa suggested_segments)")
    parser.add_argument("--speed", type=float, default=1.0, help="Velocidad (1.0 por defecto; 1.1 o 1.2 si el ritmo lo pide)")
    parser.add_argument("--lead-in", type=float, default=0.30, help="Aire inicial en segundos (0.25 a 0.50)")
    parser.add_argument("--capcut-delogo", action="store_true", help="Aplica delogo CapCut estándar (x=50:y=54:w=156:h=152)")
    parser.add_argument("--delogo", help="Coordenadas delogo personalizadas 'x=..:y=..:w=..:h=..'")
    args = parser.parse_args()

    src_path = Path(args.src).resolve()
    out_path = Path(args.out).resolve()

    if args.segments:
        segments = parse_segments(args.segments)
    elif args.audit_json:
        audit = json.loads(Path(args.audit_json).read_text(encoding="utf-8"))
        segments = [(float(s), float(e)) for s, e in audit["suggested_segments"]]
    else:
        raise SystemExit("Debes pasar --segments o --audit-json.")

    delogo_val = args.delogo or ("x=50:y=54:w=156:h=152" if args.capcut_delogo else None)
    probe = build_clean_clip(
        src=src_path,
        out_video=out_path,
        segments=segments,
        speed=args.speed,
        lead_in=args.lead_in,
        delogo=delogo_val,
    )
    print(json.dumps(probe, indent=2))


if __name__ == "__main__":
    main()
