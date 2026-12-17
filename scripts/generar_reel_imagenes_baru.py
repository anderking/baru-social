"""Genera un proyecto Hyperframes modular 100% animado con imágenes IA o fotos de BARU.

Combina:
- Escenas modulares (<= 3 .clip por HTML) con movimiento Ken Burns suave en el hijo <img>.
- Estética oficial BARU: pastilla superior `#462722`, título editorial Playfair Display,
  tarjeta crema `#EFE8DE` con tinta `#3D2016` y zonas seguras 9:16.
- Locución natural (`voiceover.mp3`), música opcional (`bgm.mp3`) y subtítulos palabra a palabra.
"""

from __future__ import annotations

import argparse
import html
import json
import shutil
from pathlib import Path
from typing import Any

from baru_hf_common import (
    BARU_PALETTE,
    HYPERFRAMES_DIR,
    build_captions_html,
    chunk_list,
    normalize_and_group_words,
    prepare_project_dirs,
    probe_duration,
)


def build_image_scenes_html(
    comp_id: str,
    scenes: list[dict[str, Any]],
    assets_dir: Path,
    comp_duration: float,
) -> str:
    """Genera una subcomposición de escenas con imágenes (<= 3 .clip)."""
    clips_markup: list[str] = []
    js_calls: list[str] = []

    for idx, sc in enumerate(scenes):
        sid = f"{comp_id}-sc-{idx + 1}"
        inner_id = f"{sid}-inner"
        img_id = f"{sid}-img"
        hdr_id = f"{sid}-hdr"
        start = float(sc["start"])
        dur = float(sc["duration"])
        is_first = "true" if (comp_id == "scenes-1" and idx == 0 and start <= 0.05) else "false"
        is_last = "true" if (start + dur >= comp_duration - 0.05) else "false"
        pill = html.escape(str(sc.get("pill", "BARU • BARQUISIMETO & CABUDARE")))
        title = html.escape(str(sc.get("title", "")))
        subtitle = html.escape(str(sc.get("subtitle", "")))
        card_headline = html.escape(str(sc.get("card_headline", "")))
        card_sublines_raw = sc.get("card_sublines")
        if card_sublines_raw:
            subline_items = "".join(
                f"<div>{html.escape(str(line))}</div>" for line in card_sublines_raw
            )
            subline_block = f'<div class="bottom-sublines">{subline_items}</div>'
            has_sub = True
        else:
            card_subline = html.escape(str(sc.get("card_subline", "")))
            subline_block = f'<div class="bottom-subline">{card_subline}</div>' if card_subline else ""
            has_sub = bool(card_subline)

        src_path = Path(sc["image"])
        if src_path.exists():
            dest_name = src_path.name
            shutil.copy2(src_path, assets_dir / dest_name)
            rel_img = f"assets/{dest_name}"
        else:
            rel_img = str(sc["image"])

        bottom_card_html = ""
        if card_headline or has_sub:
            divider = '<div class="bottom-divider"></div>' if (card_headline and has_sub) else ""
            bottom_card_html = f"""          <div class="bottom-card-wrap">
            <div class="bottom-card">
              <div class="bottom-headline">{card_headline}</div>
              {divider}
              {subline_block}
            </div>
          </div>"""

        # Alterna dirección Ken Burns sin saltos bruscos
        s_from = 1.03 if idx % 2 == 0 else 1.10
        s_to = 1.10 if idx % 2 == 0 else 1.03
        x_from = -12 if idx % 2 == 0 else 12
        x_to = 12 if idx % 2 == 0 else -12
        blur_class = " scene-photo-cta" if sc.get("blur_bg") else ""

        clips_markup.append(
            f"""      <div id="{sid}" class="clip scene-slot" data-start="{start:.2f}" data-duration="{dur:.2f}" data-track-index="{idx}">
        <div id="{inner_id}" class="scene-inner">
          <img id="{img_id}" class="scene-photo{blur_class}" data-layout-allow-overflow data-layout-allow-occlusion src="{html.escape(rel_img)}" alt="" />
          <div class="vignette-top"></div>
          <div class="vignette-bottom"></div>
          <div id="{hdr_id}" class="top-header" data-layout-allow-safe-zone data-layout-allow-overlap>
            <div class="pill-brand">{pill}</div>
            <div class="title-main">{title}</div>
            <div class="subtitle-top">{subtitle}</div>
          </div>
{bottom_card_html}
        </div>
      </div>"""
        )
        js_calls.append(
            f'        animateScene("{inner_id}", "{img_id}", "{hdr_id}", {start:.2f}, {dur:.2f}, {s_from:.2f}, {s_to:.2f}, {x_from}, {x_to}, {is_first}, {is_last});'
        )

    return f"""<!doctype html>
<html lang="es">
  <head>
    <meta charset="UTF-8" />
    <style>
      * {{
        margin: 0;
        padding: 0;
        box-sizing: border-box;
      }}
      html,
      body {{
        width: 1080px;
        height: 1920px;
        overflow: hidden;
        background: transparent;
      }}
      #root {{
        position: relative;
        width: 1080px;
        height: 1920px;
        background: transparent;
      }}
      .scene-slot {{
        position: absolute;
        inset: 0;
      }}
      .scene-inner {{
        position: absolute;
        inset: 0;
        overflow: hidden;
        background: {BARU_PALETTE["bg_dark"]};
        opacity: 0;
        visibility: hidden;
      }}
      .scene-photo {{
        position: absolute;
        inset: 0;
        width: 1080px;
        height: 1920px;
        object-fit: cover;
      }}
      .scene-photo-cta {{
        filter: blur(6px) brightness(0.72);
      }}
      .vignette-top {{
        position: absolute;
        top: 0;
        left: 0;
        width: 100%;
        height: 540px;
        background: linear-gradient(
          to bottom,
          rgba(16, 8, 4, 0.88) 0%,
          rgba(16, 8, 4, 0.62) 44%,
          rgba(16, 8, 4, 0.0) 100%
        );
        pointer-events: none;
      }}
      .vignette-bottom {{
        position: absolute;
        bottom: 0;
        left: 0;
        width: 100%;
        height: 640px;
        background: linear-gradient(
          to top,
          rgba(16, 8, 4, 0.92) 0%,
          rgba(16, 8, 4, 0.64) 45%,
          rgba(16, 8, 4, 0.0) 100%
        );
        pointer-events: none;
      }}
      .top-header {{
        position: absolute;
        top: 184px;
        left: 120px;
        width: 760px;
        display: flex;
        flex-direction: column;
        align-items: flex-start;
        text-align: left;
      }}
      .pill-brand {{
        display: inline-flex;
        align-items: center;
        padding: 10px 26px;
        border-radius: 999px;
        background: {BARU_PALETTE["pill_cacao"]};
        border: 1.5px solid {BARU_PALETTE["pill_border"]};
        color: {BARU_PALETTE["warm_cream"]};
        font-family: "Montserrat", sans-serif;
        font-size: 30px;
        font-weight: 700;
        letter-spacing: 0.04em;
        text-transform: uppercase;
        margin-bottom: 12px;
      }}
      .title-main {{
        font-family: "Playfair Display", Georgia, serif;
        font-size: 59px;
        font-weight: 700;
        line-height: 1.06;
        color: {BARU_PALETTE["white"]};
        text-shadow: 0 4px 18px rgba(0, 0, 0, 0.85);
        margin-bottom: 8px;
      }}
      .subtitle-top {{
        font-family: "Montserrat", sans-serif;
        font-size: 30px;
        font-weight: 700;
        color: {BARU_PALETTE["warm_cream"]};
        text-shadow: 0 3px 14px rgba(0, 0, 0, 0.9);
      }}
      .bottom-card-wrap {{
        position: absolute;
        top: 520px;
        left: 120px;
        width: 700px;
      }}
      .bottom-card {{
        width: 100%;
        background: {BARU_PALETTE["cream_card"]};
        border-radius: 22px;
        padding: 20px 26px;
        box-shadow: 0 16px 40px rgba(0, 0, 0, 0.62);
      }}
      .bottom-headline {{
        font-family: "Playfair Display", Georgia, serif;
        font-size: 32px;
        font-weight: 700;
        color: {BARU_PALETTE["cacao_ink"]};
        text-transform: uppercase;
        line-height: 1.18;
      }}
      .bottom-divider {{
        width: 100%;
        height: 1.5px;
        background: rgba(61, 32, 22, 0.34);
        margin: 12px 0;
      }}
      .bottom-subline,
      .bottom-sublines {{
        font-family: "Montserrat", sans-serif;
        font-size: 28px;
        font-weight: 700;
        color: {BARU_PALETTE["cacao_ink"]};
        line-height: 1.28;
      }}
      .bottom-sublines {{
        display: flex;
        flex-direction: column;
        gap: 6px;
      }}
    </style>
  </head>
  <body>
    <div
      id="root"
      data-composition-id="{comp_id}"
      data-start="0"
      data-duration="{comp_duration:.2f}"
      data-width="1080"
      data-height="1920"
    >
{chr(10).join(clips_markup)}
    </div>

    <script src="https://cdn.jsdelivr.net/npm/gsap@3/dist/gsap.min.js"></script>
    <script>
      window.__timelines = window.__timelines || {{}};
      (function () {{
        var tl = gsap.timeline({{ paused: true }});

        function animateScene(innerId, imgId, hdrId, start, dur, sFrom, sTo, xFrom, xTo, isFirst, isLast) {{
          var inner = document.getElementById(innerId);
          var img = document.getElementById(imgId);
          var hdr = document.getElementById(hdrId);
          var fade = Math.min(0.28, dur * 0.25);

          if (isFirst) {{
            tl.set(inner, {{ visibility: "visible", opacity: 1 }}, 0);
          }} else {{
            tl.set(hdr, {{ autoAlpha: 1 }}, 0);
            tl.set(inner, {{ visibility: "visible", opacity: 0 }}, start);
            tl.fromTo(
              inner,
              {{ opacity: 0 }},
              {{ opacity: 1, duration: fade, ease: "power2.out", immediateRender: false }},
              start
            );
          }}
          tl.fromTo(
            img,
            {{ scale: sFrom, x: xFrom }},
            {{ scale: sTo, x: xTo, duration: dur, ease: "none", immediateRender: false }},
            start
          );
          if (!isLast) {{
            var hdrOut = start + dur - fade;
            tl.fromTo(
              hdr,
              {{ autoAlpha: 1 }},
              {{ autoAlpha: 0, duration: 0.12, ease: "power2.in", immediateRender: false }},
              Math.max(start + 0.1, hdrOut - 0.12)
            );
            tl.fromTo(
              inner,
              {{ opacity: 1 }},
              {{ opacity: 0, duration: fade, ease: "power2.in", immediateRender: false }},
              hdrOut
            );
            tl.set(inner, {{ opacity: 0, visibility: "hidden" }}, start + dur);
          }}
        }}

{chr(10).join(js_calls)}

        tl.seek(0);
        window.__timelines["{comp_id}"] = tl;
      }})();
    </script>
  </body>
</html>
"""


def generate_image_reel_project(spec: dict[str, Any]) -> Path:
    """Construye la carpeta completa en videos-hyperframes/<project_name>."""
    project_name = spec["project_name"]
    proj_dir = HYPERFRAMES_DIR / project_name
    assets_dir, comp_dir = prepare_project_dirs(proj_dir)

    audio_meta = None
    if spec.get("audio_meta_json"):
        audio_meta = json.loads(Path(spec["audio_meta_json"]).read_text(encoding="utf-8"))

    duration = float(spec.get("duration") or (audio_meta["totalDurationSec"] if audio_meta else 15.0))
    raw_words = spec.get("words") or (audio_meta.get("words", []) if audio_meta else [])

    js_words, js_raw_groups = normalize_and_group_words(raw_words, speed=1.0)
    (comp_dir / "captions.html").write_text(
        build_captions_html(js_words, js_raw_groups, duration), encoding="utf-8"
    )

    host_layers: list[str] = []
    layer_styles: list[str] = []
    z_cursor = 1

    scene_chunks = chunk_list(spec["scenes"], 3)
    for idx, chunk in enumerate(scene_chunks, start=1):
        comp_id = f"scenes-{idx}"
        (comp_dir / f"{comp_id}.html").write_text(
            build_image_scenes_html(comp_id, chunk, assets_dir, duration), encoding="utf-8"
        )
        layer_styles.append(
            f"      #{comp_id} {{ position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; z-index: {z_cursor}; }}"
        )
        host_layers.append(
            f"""      <div
        id="{comp_id}"
        class="clip"
        data-composition-id="{comp_id}"
        data-composition-src="compositions/{comp_id}.html"
        data-track-kind="graphics"
        data-start="0"
        data-duration="{duration:.2f}"
        data-track-index="0"
      ></div>"""
        )
        z_cursor += 1

    # Audio tags (voiceover + optional bgm)
    audio_tags: list[str] = []
    vo_src = spec.get("voiceover") or (
        str(Path(spec["audio_meta_json"]).parent / audio_meta["voiceoverFile"])
        if spec.get("audio_meta_json") and audio_meta and audio_meta.get("voiceoverFile")
        else None
    )
    if vo_src:
        vo_path = Path(vo_src)
        if vo_path.exists():
            dest_vo = assets_dir / vo_path.name
            if vo_path.resolve() != dest_vo.resolve():
                shutil.copy2(vo_path, dest_vo)
            rel_vo = f"assets/{vo_path.name}"
            vo_dur = min(duration, probe_duration(dest_vo))
        else:
            rel_vo = str(vo_src)
            vo_dur = duration
        audio_tags.append(
            f'      <audio id="voiceover" class="clip" src="{html.escape(rel_vo)}" data-start="0" data-duration="{vo_dur:.2f}" data-volume="1.0" data-track-index="1"></audio>'
        )

    bgm_src = spec.get("bgm") or (
        str(Path(spec["audio_meta_json"]).parent / audio_meta["bgmFile"])
        if spec.get("audio_meta_json") and audio_meta and audio_meta.get("bgmFile")
        else None
    )
    if bgm_src:
        bgm_path = Path(bgm_src)
        if bgm_path.exists():
            dest_bgm = assets_dir / bgm_path.name
            if bgm_path.resolve() != dest_bgm.resolve():
                shutil.copy2(bgm_path, dest_bgm)
            rel_bgm = f"assets/{bgm_path.name}"
            bgm_dur = min(duration, probe_duration(dest_bgm))
        else:
            rel_bgm = str(bgm_src)
            bgm_dur = duration
        audio_tags.append(
            f'      <audio id="bgm" class="clip" src="{html.escape(rel_bgm)}" data-start="0" data-duration="{bgm_dur:.2f}" data-volume="0.22" data-fade-in="0.4" data-fade-out="0.8" data-track-index="2"></audio>'
        )

    # Subtítulos siempre encima
    layer_styles.append(
        f"      #captions {{ position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; z-index: {max(4, z_cursor)}; }}"
    )
    host_layers.append(
        f"""      <div
        id="captions"
        class="clip"
        data-composition-id="captions"
        data-composition-src="compositions/captions.html"
        data-track-kind="captions"
        data-start="0"
        data-duration="{duration:.2f}"
        data-track-index="3"
      ></div>"""
    )

    title = html.escape(str(spec.get("title", f"BARU Reel — {project_name}")))
    index_html = f"""<!doctype html>
<html lang="es">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1.0" />
    <title>{title}</title>
    <style>
      * {{
        margin: 0;
        padding: 0;
        box-sizing: border-box;
      }}
      html,
      body {{
        width: 1080px;
        height: 1920px;
        overflow: hidden;
        background: {BARU_PALETTE["bg_dark"]};
      }}
      #root {{
        position: relative;
        width: 1080px;
        height: 1920px;
        overflow: hidden;
        background: {BARU_PALETTE["bg_dark"]};
      }}
{chr(10).join(layer_styles)}
    </style>
  </head>
  <body>
    <div
      id="root"
      data-composition-id="main"
      data-start="0"
      data-duration="{duration:.2f}"
      data-width="1080"
      data-height="1920"
    >
{chr(10).join(host_layers)}
{chr(10).join(audio_tags)}
    </div>

    <script src="https://cdn.jsdelivr.net/npm/gsap@3/dist/gsap.min.js"></script>
    <script>
      window.__timelines = window.__timelines || {{}};
      (function () {{
        var tl = gsap.timeline({{ paused: true }});
        tl.to({{}}, {{ duration: {duration:.2f} }}, 0);
        window.__timelines["main"] = tl;
        tl.seek(0);
      }})();
    </script>
  </body>
</html>
"""
    (proj_dir / "index.html").write_text(index_html, encoding="utf-8")
    return proj_dir


def main() -> None:
    parser = argparse.ArgumentParser(description="Genera un Reel Hyperframes BARU 100% con imágenes.")
    parser.add_argument("--spec", required=True, help="Archivo JSON con escenas, imágenes y audio")
    args = parser.parse_args()

    spec = json.loads(Path(args.spec).read_text(encoding="utf-8"))
    proj_dir = generate_image_reel_project(spec)
    print(f"Proyecto Hyperframes de imagenes creado en: {proj_dir}")


if __name__ == "__main__":
    main()
