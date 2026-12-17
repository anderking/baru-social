"""Genera un proyecto Hyperframes modular para un Reel grabado de BARU (@baru.sweet).

Incluye:
- Video limpio en `assets/` (`1080x1920`, `30 fps`, `-16 LUFS`).
- Subtítulos sincronizados palabra por palabra (`Montserrat 800`, 1 palabra resaltada a la vez).
- Tarjetas superiores compactas cuando sale persona en cámara (`<= 3` .clip por archivo).
- Slides B-roll opcionales de producto / ingredientes / precios / proceso con crossfade ~0.26s.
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
    SAFE_ZONE,
    build_captions_html,
    chunk_list,
    normalize_and_group_words,
    prepare_project_dirs,
    probe_duration,
)


def build_cam_overlays_html(comp_id: str, cards: list[dict[str, Any]], comp_duration: float) -> str:
    """Genera un archivo de overlays superiores (<= 3 .clip) sin cubrir rostro ni barra superior."""
    cam = SAFE_ZONE["cam_card"]
    clips_markup: list[str] = []
    js_calls: list[str] = []

    for idx, c in enumerate(cards):
        cid = f"{comp_id}-card-{idx + 1}"
        inner_id = f"{cid}-inner"
        start = float(c["start"])
        dur = float(c["duration"])
        badge = html.escape(str(c.get("badge", "BARU · REPOSTERÍA CREATIVA")))
        title = html.escape(str(c["title"]))
        clips_markup.append(
            f"""      <div id="{cid}" class="clip chapter-slot" data-start="{start:.2f}" data-duration="{dur:.2f}" data-track-index="{idx}" data-layout-allow-safe-zone>
        <div id="{inner_id}" class="chapter-card">
          <div class="card-badge">{badge}</div>
          <div class="card-title">{title}</div>
        </div>
      </div>"""
        )
        js_calls.append(f'        addCard("{inner_id}", {start:.2f}, {dur:.2f});')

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
        font-family: "Inter", sans-serif;
      }}
      #root {{
        position: relative;
        width: 1080px;
        height: 1920px;
        background: transparent;
      }}
      .chapter-slot {{
        position: absolute;
        left: {cam["left"]}px;
        top: {cam["top"]}px;
        width: {cam["width"]}px;
        pointer-events: none;
      }}
      .chapter-card {{
        width: 100%;
        padding: 12px 20px;
        border-radius: 18px;
        background: {BARU_PALETTE["pill_cacao"]};
        border: 1.5px solid {BARU_PALETTE["pill_border"]};
        box-shadow: 0 12px 28px rgba(0, 0, 0, 0.48);
        opacity: 0;
        visibility: hidden;
      }}
      .card-badge {{
        display: block;
        font-family: "Montserrat", sans-serif;
        font-size: 28px;
        font-weight: 700;
        letter-spacing: 0.06em;
        text-transform: uppercase;
        color: {BARU_PALETTE["caramel_soft"]};
        margin-bottom: 3px;
      }}
      .card-title {{
        font-family: "Playfair Display", Georgia, serif;
        font-size: 36px;
        font-weight: 700;
        line-height: 1.12;
        color: {BARU_PALETTE["white"]};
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

        function addCard(innerId, start, dur) {{
          var el = document.getElementById(innerId);
          tl.set(el, {{ visibility: "visible", opacity: 0, y: -12 }}, start);
          tl.fromTo(
            el,
            {{ opacity: 0, y: -12 }},
            {{ opacity: 1, y: 0, duration: 0.32, ease: "power2.out", immediateRender: false }},
            start
          );
          tl.fromTo(
            el,
            {{ opacity: 1, y: 0 }},
            {{ opacity: 0, y: -10, duration: 0.28, ease: "power2.in", immediateRender: false }},
            start + dur - 0.28
          );
          tl.set(el, {{ opacity: 0, visibility: "hidden" }}, start + dur);
        }}

{chr(10).join(js_calls)}

        tl.seek(0);
        window.__timelines["{comp_id}"] = tl;
      }})();
    </script>
  </body>
</html>
"""


def build_broll_slides_html(
    comp_id: str,
    slides: list[dict[str, Any]],
    assets_dir: Path,
    comp_duration: float,
) -> str:
    """Genera slides B-roll cálidos BARU (<= 3 .clip por archivo) para productos, ingredientes o precios."""
    hdr = SAFE_ZONE["broll_header"]
    box = SAFE_ZONE["broll_box"]
    clips_markup: list[str] = []
    js_calls: list[str] = []

    for idx, sl in enumerate(slides):
        sid = f"{comp_id}-slide-{idx + 1}"
        inner_id = f"{sid}-inner"
        start = float(sl["start"])
        dur = float(sl["duration"])
        kicker = html.escape(str(sl.get("kicker", "BARU · DETALLE DE PRODUCTO")))
        heading = html.escape(str(sl["heading"]))
        footer_title = html.escape(str(sl.get("footer_title", "@baru.sweet")))
        footer_tag = html.escape(str(sl.get("footer_tag", "TASA BCV")))

        body_html = ""
        img_src = sl.get("image")
        if img_src:
            src_path = Path(img_src)
            if src_path.exists():
                dest_name = src_path.name
                shutil.copy2(src_path, assets_dir / dest_name)
                rel_src = f"assets/{dest_name}"
            else:
                rel_src = str(img_src)
            body_html = f'<img class="slide-photo" src="{html.escape(rel_src)}" alt="" />'
        else:
            bullets = sl.get("bullets") or []
            rows = "".join(
                f'<div class="detail-row"><span class="detail-label">{html.escape(str(b.get("label", "")))}</span>'
                f'<span class="detail-pill">{html.escape(str(b.get("value", "")))}</span></div>'
                for b in bullets
            )
            body_html = f'<div class="detail-list">{rows}</div>'

        clips_markup.append(
            f"""      <div id="{sid}" class="clip slide-slot" data-start="{start:.2f}" data-duration="{dur:.2f}" data-track-index="{idx}">
        <div id="{inner_id}" class="slide-scene">
          <div class="warm-frame"></div>
          <div class="slide-header">
            <div class="accent-rule"></div>
            <div class="slide-kicker">{kicker}</div>
            <div class="slide-heading">{heading}</div>
          </div>
          <div class="showcase-box">
            <div class="showcase-body">{body_html}</div>
            <div class="showcase-footer">
              <span class="footer-title">{footer_title}</span>
              <span class="footer-tag">{footer_tag}</span>
            </div>
          </div>
        </div>
      </div>"""
        )
        js_calls.append(f'        showSlide("{inner_id}", {start:.2f}, {dur:.2f});')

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
        font-family: "Inter", sans-serif;
      }}
      #root {{
        position: relative;
        width: 1080px;
        height: 1920px;
        background: transparent;
      }}
      .slide-slot {{
        position: absolute;
        inset: 0;
      }}
      .slide-scene {{
        position: absolute;
        inset: 0;
        background-color: {BARU_PALETTE["bg_cacao"]};
        background-image:
          radial-gradient(circle at 50% 42%, rgba(229, 169, 82, 0.16) 0%, rgba(20, 11, 6, 0) 68%),
          linear-gradient(180deg, rgba(70, 39, 34, 0.35) 0%, rgba(20, 11, 6, 0.94) 100%);
        opacity: 0;
        visibility: hidden;
      }}
      .warm-frame {{
        position: absolute;
        left: 44px;
        right: 44px;
        top: 56px;
        bottom: 56px;
        border: 1.5px solid rgba(239, 232, 222, 0.18);
        border-radius: 26px;
        pointer-events: none;
      }}
      .slide-header {{
        position: absolute;
        left: {hdr["left"]}px;
        top: {hdr["top"]}px;
        width: {hdr["width"]}px;
      }}
      .accent-rule {{
        width: 64px;
        height: 6px;
        border-radius: 3px;
        background: {BARU_PALETTE["caramel_gold"]};
        margin-bottom: 14px;
      }}
      .slide-kicker {{
        font-family: "Montserrat", sans-serif;
        font-size: 28px;
        font-weight: 700;
        letter-spacing: 0.06em;
        color: {BARU_PALETTE["caramel_soft"]};
        margin-bottom: 4px;
      }}
      .slide-heading {{
        font-family: "Playfair Display", Georgia, serif;
        font-size: 48px;
        font-weight: 700;
        line-height: 1.08;
        color: {BARU_PALETTE["white"]};
      }}
      .showcase-box {{
        position: absolute;
        left: {box["left"]}px;
        top: {box["top"]}px;
        width: {box["width"]}px;
        height: {box["height"]}px;
        border-radius: 24px;
        background: {BARU_PALETTE["bg_card_dark"]};
        border: 1.5px solid rgba(239, 232, 222, 0.22);
        box-shadow: 0 24px 60px rgba(0, 0, 0, 0.68);
        overflow: hidden;
      }}
      .showcase-body {{
        position: relative;
        width: 100%;
        height: 468px;
        padding: 20px;
        display: flex;
        align-items: center;
        justify-content: center;
      }}
      .slide-photo {{
        width: 100%;
        height: 100%;
        object-fit: cover;
        border-radius: 16px;
      }}
      .detail-list {{
        width: 100%;
        display: flex;
        flex-direction: column;
        gap: 16px;
      }}
      .detail-row {{
        display: flex;
        align-items: center;
        justify-content: space-between;
        padding: 20px 22px;
        border-radius: 16px;
        background: rgba(70, 39, 34, 0.55);
        border: 1px solid rgba(239, 232, 222, 0.16);
      }}
      .detail-label {{
        font-family: "Montserrat", sans-serif;
        font-size: 28px;
        font-weight: 700;
        color: {BARU_PALETTE["warm_cream"]};
      }}
      .detail-pill {{
        font-family: "Montserrat", sans-serif;
        font-size: 28px;
        font-weight: 800;
        padding: 6px 16px;
        border-radius: 999px;
        background: {BARU_PALETTE["cream_card"]};
        color: {BARU_PALETTE["cacao_ink"]};
      }}
      .showcase-footer {{
        position: absolute;
        left: 0;
        right: 0;
        bottom: 0;
        height: 88px;
        padding: 0 26px;
        display: flex;
        align-items: center;
        justify-content: space-between;
        background: {BARU_PALETTE["cream_card"]};
        border-top: 3px solid {BARU_PALETTE["caramel_gold"]};
      }}
      .footer-title {{
        font-family: "Playfair Display", Georgia, serif;
        font-size: 30px;
        font-weight: 700;
        color: {BARU_PALETTE["cacao_ink"]};
      }}
      .footer-tag {{
        font-family: "Montserrat", sans-serif;
        font-size: 28px;
        font-weight: 800;
        padding: 6px 16px;
        border-radius: 999px;
        background: {BARU_PALETTE["pill_cacao_hex"]};
        color: {BARU_PALETTE["warm_cream"]};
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

        function showSlide(innerId, start, dur) {{
          var el = document.getElementById(innerId);
          tl.set(el, {{ visibility: "visible", opacity: 0 }}, start);
          tl.fromTo(
            el,
            {{ opacity: 0 }},
            {{ opacity: 1, duration: 0.26, ease: "power2.out", immediateRender: false }},
            start
          );
          tl.fromTo(
            el,
            {{ opacity: 1 }},
            {{ opacity: 0, duration: 0.26, ease: "power2.in", immediateRender: false }},
            start + dur - 0.26
          );
          tl.set(el, {{ opacity: 0, visibility: "hidden" }}, start + dur);
        }}

{chr(10).join(js_calls)}

        tl.seek(0);
        window.__timelines["{comp_id}"] = tl;
      }})();
    </script>
  </body>
</html>
"""


def generate_video_reel_project(spec: dict[str, Any]) -> Path:
    """Construye la carpeta completa en videos-hyperframes/<project_name>."""
    project_name = spec["project_name"]
    proj_dir = HYPERFRAMES_DIR / project_name
    assets_dir, comp_dir = prepare_project_dirs(proj_dir)

    video_src = Path(spec["video_src"])
    if video_src.exists():
        video_name = video_src.name
        dest_video = assets_dir / video_name
        if video_src.resolve() != dest_video.resolve():
            shutil.copy2(video_src, dest_video)
        rel_video = f"assets/{video_name}"
        duration = float(spec.get("duration") or probe_duration(dest_video))
    else:
        rel_video = str(spec["video_src"])
        duration = float(spec["duration"])

    speed = float(spec.get("speed", 1.0))
    raw_words = spec.get("words") or []
    if spec.get("words_json"):
        w_data = json.loads(Path(spec["words_json"]).read_text(encoding="utf-8"))
        raw_words = w_data.get("words", w_data)

    js_words, js_raw_groups = normalize_and_group_words(raw_words, speed=speed)
    (comp_dir / "captions.html").write_text(
        build_captions_html(js_words, js_raw_groups, duration), encoding="utf-8"
    )

    host_layers: list[str] = []
    layer_styles: list[str] = []
    z_cursor = 2

    # 1) B-roll slides (<= 3 .clip por archivo)
    broll_chunks = chunk_list(spec.get("broll_slides") or [], 3)
    for idx, chunk in enumerate(broll_chunks, start=1):
        comp_id = f"slides-broll-{idx}"
        (comp_dir / f"{comp_id}.html").write_text(
            build_broll_slides_html(comp_id, chunk, assets_dir, duration), encoding="utf-8"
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
        data-track-index="1"
      ></div>"""
        )
        z_cursor += 1

    # 2) Tarjetas superiores en cámara (<= 3 .clip por archivo)
    cam_chunks = chunk_list(spec.get("cam_cards") or [], 3)
    for idx, chunk in enumerate(cam_chunks, start=1):
        comp_id = f"overlays-cam-{idx}"
        (comp_dir / f"{comp_id}.html").write_text(
            build_cam_overlays_html(comp_id, chunk, duration), encoding="utf-8"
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
        data-track-index="2"
      ></div>"""
        )
        z_cursor += 1

    # 3) Subtítulos siempre encima (z-index máximo)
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
      #main-footage {{
        position: absolute;
        left: 0;
        top: 0;
        width: 1080px;
        height: 1920px;
        object-fit: cover;
        z-index: 0;
      }}
      .scrim-vignette {{
        position: absolute;
        inset: 0;
        pointer-events: none;
        z-index: 1;
        background: linear-gradient(
          180deg,
          rgba(16, 8, 4, 0.34) 0%,
          rgba(16, 8, 4, 0.0) 24%,
          rgba(16, 8, 4, 0.0) 52%,
          rgba(16, 8, 4, 0.58) 100%
        );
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
      <video
        id="main-footage"
        class="clip"
        src="{html.escape(rel_video)}"
        data-has-audio="true"
        data-start="0"
        data-duration="{duration:.2f}"
        data-track-index="0"
        playsinline
      ></video>

      <div class="scrim-vignette"></div>

{chr(10).join(host_layers)}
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
    parser = argparse.ArgumentParser(description="Genera un proyecto Hyperframes BARU para video grabado.")
    parser.add_argument("--spec", required=True, help="Archivo JSON con la configuración del Reel")
    args = parser.parse_args()

    spec = json.loads(Path(args.spec).read_text(encoding="utf-8"))
    proj_dir = generate_video_reel_project(spec)
    print(f"Proyecto Hyperframes creado en: {proj_dir}")


if __name__ == "__main__":
    main()
