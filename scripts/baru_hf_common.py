"""Utilidades compartidas para proyectos Hyperframes de BARU (@baru.sweet)."""

from __future__ import annotations

import json
import subprocess
from pathlib import Path
from typing import Any

BARU_ROOT = Path(__file__).resolve().parent.parent
HYPERFRAMES_DIR = BARU_ROOT / "videos-hyperframes"
EDITADOS_DIR = BARU_ROOT / "videos-editados"
MEDIA_VIDEOS_DIR = BARU_ROOT / "media-entrada" / "videos"
MEDIA_IMAGENES_DIR = BARU_ROOT / "media-entrada" / "imagenes"

# Paleta oficial y tokens visuales BARU (adaptados de diseno-publicidad-baru + AGENTS.md)
BARU_PALETTE = {
    "bg_dark": "#140b06",
    "bg_cacao": "#1c0e09",
    "bg_card_dark": "#26140d",
    "pill_cacao": "rgba(70, 39, 34, 0.94)",
    "pill_cacao_hex": "#462722",
    "pill_border": "rgba(255, 238, 228, 0.36)",
    "cream_card": "#EFE8DE",
    "cacao_ink": "#3D2016",
    "white": "#FFFFFF",
    "warm_cream": "#FAF3EC",
    "caramel_gold": "#E5A952",
    "caramel_soft": "#F3C77F",
    "caramel_ink": "#2A140C",
    "caption_capsule": "rgba(26, 14, 9, 0.84)",
    "caption_border": "rgba(239, 232, 222, 0.24)",
}

# Zonas seguras validadas para 1080x1920 (TikTok / Instagram Reels / YouTube Shorts)
SAFE_ZONE = {
    "width": 1080,
    "height": 1920,
    "cam_card": {"left": 96, "top": 168, "width": 688},
    "captions": {"left": 96, "top": 1065, "width": 688, "height": 175},
    "broll_header": {"left": 120, "top": 292, "width": 680},
    "broll_box": {"left": 120, "top": 436, "width": 680, "height": 556},
}


def chunk_list(items: list[Any], size: int = 3) -> list[list[Any]]:
    """Divide una lista en bloques de hasta `size` elementos (<= 3 .clip por HTML)."""
    if not items:
        return []
    return [items[i : i + size] for i in range(0, len(items), size)]


def probe_duration(media_path: str | Path) -> float:
    """Devuelve la duración en segundos usando ffprobe."""
    out = subprocess.check_output(
        [
            "ffprobe",
            "-v",
            "error",
            "-show_entries",
            "format=duration",
            "-of",
            "default=noprint_wrappers=1:nokey=1",
            str(media_path),
        ],
        text=True,
    ).strip()
    return round(float(out), 3)


def write_hyperframes_json(proj_dir: Path) -> None:
    """Escribe la configuración estándar hyperframes.json en la carpeta del proyecto."""
    cfg = {
        "$schema": "https://hyperframes.heygen.com/schema/hyperframes.json",
        "registry": "https://raw.githubusercontent.com/heygen-com/hyperframes/main/registry",
        "paths": {
            "blocks": "compositions",
            "components": "compositions/components",
            "assets": "assets",
        },
        "media": {"autoProxy": True},
        "authoringSkill": "hyperframes",
    }
    (proj_dir / "hyperframes.json").write_text(
        json.dumps(cfg, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
    )


def prepare_project_dirs(proj_dir: Path) -> tuple[Path, Path]:
    """Crea la estructura assets/ y compositions/ del proyecto Hyperframes."""
    assets_dir = proj_dir / "assets"
    comp_dir = proj_dir / "compositions"
    assets_dir.mkdir(parents=True, exist_ok=True)
    comp_dir.mkdir(parents=True, exist_ok=True)
    write_hyperframes_json(proj_dir)
    return assets_dir, comp_dir


def normalize_and_group_words(
    raw_words: list[dict[str, Any]],
    speed: float = 1.0,
    max_words: int = 4,
    pause_gap: float = 0.45,
) -> tuple[list[dict[str, Any]], list[list[int]]]:
    """Normaliza tiempos (ajustando por velocidad si aplica) y agrupa de 3 a 4 palabras."""
    clean_words: list[dict[str, Any]] = []
    for w in raw_words:
        text = str(w.get("word") or w.get("text") or "").strip()
        if not text:
            continue
        start = round(float(w["start"]) / speed, 3)
        end = round(max(start + 0.06, float(w["end"]) / speed), 3)
        clean_words.append({"text": text, "start": start, "end": end})

    groups: list[list[dict[str, Any]]] = []
    cur: list[dict[str, Any]] = []
    for w in clean_words:
        if not cur:
            cur.append(w)
            continue
        gap = w["start"] - cur[-1]["end"]
        prev_ended = cur[-1]["text"].endswith((".", ",", "!", "?", ";", ":"))
        if len(cur) >= max_words or gap > pause_gap or (prev_ended and len(cur) >= 2):
            groups.append(cur)
            cur = [w]
        else:
            cur.append(w)
    if cur:
        groups.append(cur)

    js_words: list[dict[str, Any]] = []
    js_raw_groups: list[list[int]] = []
    cursor = 0
    for grp in groups:
        g_start = cursor
        for w in grp:
            js_words.append(w)
            cursor += 1
        js_raw_groups.append([g_start, cursor - 1])

    return js_words, js_raw_groups


def build_captions_html(
    js_words: list[dict[str, Any]],
    js_raw_groups: list[list[int]],
    duration: float,
) -> str:
    """Genera compositions/captions.html con subtítulos word-highlight estilo BARU."""
    cap = SAFE_ZONE["captions"]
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
        font-family: "Montserrat", sans-serif;
      }}
      #root {{
        position: relative;
        width: 1080px;
        height: 1920px;
        background: transparent;
      }}
      #hl-container {{
        position: absolute;
        left: {cap["left"]}px;
        top: {cap["top"]}px;
        width: {cap["width"]}px;
        height: {cap["height"]}px;
        display: flex;
        align-items: center;
        justify-content: center;
        overflow: visible;
      }}
      .hl-group {{
        position: absolute;
        left: 0;
        right: 0;
        display: inline-flex;
        flex-wrap: wrap;
        justify-content: center;
        align-items: center;
        gap: 6px 10px;
        padding: 14px 24px;
        border-radius: 18px;
        background: {BARU_PALETTE["caption_capsule"]};
        border: 1.5px solid {BARU_PALETTE["caption_border"]};
        box-shadow: 0 12px 32px rgba(0, 0, 0, 0.50);
        opacity: 0;
        visibility: hidden;
      }}
      .hl-word {{
        position: relative;
        display: inline-block;
        font-family: "Montserrat", sans-serif;
        font-weight: 800;
        line-height: 1.18;
        letter-spacing: -0.01em;
        color: {BARU_PALETTE["warm_cream"]};
        padding: 3px 10px;
        border-radius: 9px;
      }}
      .hl-word-bg {{
        position: absolute;
        inset: 0;
        background: {BARU_PALETTE["caramel_gold"]};
        border-radius: 9px;
        opacity: 0;
        z-index: 0;
      }}
      .hl-word-text {{
        position: relative;
        z-index: 1;
      }}
    </style>
  </head>
  <body>
    <div
      id="root"
      data-composition-id="captions"
      data-start="0"
      data-duration="{duration:.2f}"
      data-width="1080"
      data-height="1920"
    >
      <div
        id="hl-container"
        class="clip"
        data-start="0"
        data-duration="{duration:.2f}"
        data-track-index="0"
      ></div>
    </div>

    <script src="https://cdn.jsdelivr.net/npm/gsap@3/dist/gsap.min.js"></script>
    <script>
      window.__timelines = window.__timelines || {{}};
      (function () {{
        var _fitCanvas = document.createElement("canvas");
        var _fitCtx = _fitCanvas.getContext("2d");
        function fitFontSize(text, baseFontSize, fontWeight, fontFamily, maxWidth) {{
          var size = baseFontSize;
          var minSize = 32;
          while (size > minSize) {{
            _fitCtx.font = fontWeight + " " + size + "px " + fontFamily;
            if (_fitCtx.measureText(text).width <= maxWidth) return size;
            size -= 2;
          }}
          return minSize;
        }}

        var WORDS = {json.dumps(js_words, ensure_ascii=False)};
        var RAW_GROUPS = {json.dumps(js_raw_groups)};

        var GROUPS = RAW_GROUPS.map(function (pair, gi) {{
          var ws = pair[0];
          var we = pair[1];
          var nextStart = gi + 1 < RAW_GROUPS.length ? WORDS[RAW_GROUPS[gi + 1][0]].start : {duration:.2f};
          var rawEnd = WORDS[we].end + 0.35;
          var gEnd = Math.min(rawEnd, nextStart - 0.04, {duration:.2f});
          if (gEnd <= WORDS[ws].start + 0.15) {{
            gEnd = Math.min(nextStart - 0.01, WORDS[ws].start + 0.25);
          }}
          return {{ wordStart: ws, wordEnd: we, start: WORDS[ws].start, end: gEnd }};
        }});

        var container = document.getElementById("hl-container");
        var tl = gsap.timeline({{ paused: true }});

        if (GROUPS.length === 0) {{
          tl.to({{}}, {{ duration: {duration:.2f} }}, 0);
        }}

        GROUPS.forEach(function (g, gi) {{
          var groupWords = WORDS.slice(g.wordStart, g.wordEnd + 1);
          var grp = document.createElement("div");
          grp.className = "hl-group";
          grp.id = "hl-grp-" + gi;

          var groupText = groupWords.map(function (w) {{ return w.text.toUpperCase(); }}).join(" ");
          var computedSize = fitFontSize(groupText, 40, "800", "Montserrat", 610);

          groupWords.forEach(function (w, i) {{
            var wi = g.wordStart + i;
            var wordEl = document.createElement("span");
            wordEl.className = "hl-word";
            wordEl.id = "hl-w-" + wi;
            wordEl.style.fontSize = computedSize + "px";

            var bgEl = document.createElement("span");
            bgEl.className = "hl-word-bg";
            bgEl.id = "hl-bg-" + wi;

            var textEl = document.createElement("span");
            textEl.className = "hl-word-text";
            textEl.id = "hl-txt-" + wi;
            textEl.textContent = w.text.toUpperCase();

            wordEl.appendChild(bgEl);
            wordEl.appendChild(textEl);
            grp.appendChild(wordEl);
          }});

          container.appendChild(grp);

          tl.set(grp, {{ visibility: "visible" }}, g.start);
          tl.fromTo(
            grp,
            {{ opacity: 0 }},
            {{ opacity: 1, duration: 0.1, ease: "power2.out" }},
            g.start
          );

          groupWords.forEach(function (w, i) {{
            var wi = g.wordStart + i;
            var bgEl = document.getElementById("hl-bg-" + wi);
            var txtEl = document.getElementById("hl-txt-" + wi);
            var wDur = Math.max(0.08, w.end - w.start);
            var wOut = Math.min(w.end, g.end - 0.04);

            tl.set(bgEl, {{ opacity: 0, scaleX: 0.2 }}, g.start);
            tl.set(txtEl, {{ color: "{BARU_PALETTE['warm_cream']}" }}, g.start);
            tl.set(bgEl, {{ opacity: 1, scaleX: 1 }}, w.start);
            tl.set(txtEl, {{ color: "{BARU_PALETTE['caramel_ink']}" }}, w.start);
            if (wOut > w.start + 0.04) {{
              tl.set(bgEl, {{ opacity: 0, scaleX: 0.2 }}, wOut);
              tl.set(txtEl, {{ color: "{BARU_PALETTE['warm_cream']}" }}, wOut);
            }}
          }});

          var hideAt = Math.max(g.start + 0.12, g.end - 0.1);
          tl.fromTo(
            grp,
            {{ opacity: 1 }},
            {{ opacity: 0, duration: 0.1, ease: "power2.in", immediateRender: false }},
            hideAt
          );
          tl.set(grp, {{ opacity: 0, visibility: "hidden" }}, g.end);
        }});

        tl.seek(0);
        window.__timelines["captions"] = tl;
      }})();
    </script>
  </body>
</html>
"""
