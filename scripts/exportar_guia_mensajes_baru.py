"""Exporta MENSAJES_Y_RESPUESTAS.md a una guía autocontenida HTML (para iPhone/Safari) y PDF."""

from __future__ import annotations

import html
import re
import shutil
import subprocess
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC_MD = ROOT / "MENSAJES_Y_RESPUESTAS.md"
OUT_HTML = ROOT / "GUIA_MENSAJES_BARU.html"
OUT_PDF = ROOT / "GUIA_MENSAJES_BARU.pdf"


def format_inline(text: str) -> str:
    """Convierte markdown inline (**negrita**, *cursiva*, `código`) a HTML seguro."""
    escaped = html.escape(text, quote=False)
    # Inline code
    escaped = re.sub(
        r"`([^`]+)`",
        r'<code class="inline-code">\1</code>',
        escaped,
    )
    # Bold + italic (***...***)
    escaped = re.sub(r"\*\*\*(.+?)\*\*\*", r"<strong><em>\1</em></strong>", escaped)
    # Bold (**...**, permite *cursiva* anidada)
    escaped = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", escaped)
    # Italic (*...*)
    escaped = re.sub(r"(?<!\*)\*([^*]+?)\*(?!\*)", r"<em>\1</em>", escaped)
    return escaped


def render_copy_block(content: str, block_id: int) -> str:
    """Renderiza un recuadro oscuro estilo código con botón Copiar para iPhone."""
    safe_text = html.escape(content.strip("\n"), quote=False)
    return (
        f'<div class="msg-box">\n'
        f'  <div class="msg-bar">\n'
        f'    <span class="msg-label">Mensaje listo</span>\n'
        f'    <button type="button" class="copy-btn" data-target="msg-{block_id}" onclick="copyMsg(\'msg-{block_id}\', this)">Copiar</button>\n'
        f'  </div>\n'
        f'  <pre class="msg-text" id="msg-{block_id}">{safe_text}</pre>\n'
        f'</div>'
    )


def markdown_to_html_sections(md_text: str) -> tuple[str, str, list[tuple[str, str]]]:
    """Convierte MENSAJES_Y_RESPUESTAS.md en título, intro y secciones HTML."""
    lines = md_text.splitlines()
    title_html = "BARU — Plantillas de Mensajes"
    intro_parts: list[str] = []
    sections: list[tuple[str, str, list[str]]] = []  # (id, label, html_chunks)

    current_sec_id: str | None = None
    current_chunks: list[str] = []

    i = 0
    block_id = 0
    in_quote = False
    quote_lines: list[str] = []
    in_list = False
    list_items: list[str] = []

    def push_chunk(chunk: str) -> None:
        if current_sec_id is None:
            intro_parts.append(chunk)
        else:
            current_chunks.append(chunk)

    def flush_quote() -> None:
        nonlocal in_quote, quote_lines
        if not in_quote:
            return
        q_html: list[str] = []
        q_bullets: list[str] = []
        for q in quote_lines:
            clean = q.lstrip(">").strip()
            if clean.startswith("- "):
                q_bullets.append(f"<li>{format_inline(clean[2:])}</li>")
            elif clean:
                if q_bullets:
                    q_html.append(f"<ul>{''.join(q_bullets)}</ul>")
                    q_bullets = []
                q_html.append(f"<p>{format_inline(clean)}</p>")
        if q_bullets:
            q_html.append(f"<ul>{''.join(q_bullets)}</ul>")
        push_chunk(f'<div class="callout">{"".join(q_html)}</div>')
        in_quote = False
        quote_lines = []

    def flush_list() -> None:
        nonlocal in_list, list_items
        if not in_list:
            return
        push_chunk(f'<ul class="bullets">{"".join(list_items)}</ul>')
        in_list = False
        list_items = []

    while i < len(lines):
        line = lines[i]
        stripped = line.strip()

        # Code block ```...```
        if stripped.startswith("```"):
            flush_quote()
            flush_list()
            i += 1
            code_lines: list[str] = []
            while i < len(lines) and not lines[i].strip().startswith("```"):
                code_lines.append(lines[i])
                i += 1
            block_id += 1
            push_chunk(render_copy_block("\n".join(code_lines), block_id))
            i += 1
            continue

        # Blockquote
        if stripped.startswith(">"):
            flush_list()
            in_quote = True
            quote_lines.append(line)
            i += 1
            continue
        flush_quote()

        # Horizontal rule
        if stripped == "---":
            flush_list()
            i += 1
            continue

        # H1
        if stripped.startswith("# "):
            flush_list()
            title_html = format_inline(stripped[2:].strip())
            i += 1
            continue

        # H2 -> start new section card
        if stripped.startswith("## "):
            flush_list()
            if current_sec_id is not None:
                sections[-1] = (sections[-1][0], sections[-1][1], current_chunks)
                current_chunks = []
            heading = stripped[3:].strip()
            sec_num = len(sections) + 1
            sec_id = f"sec-{sec_num}"
            clean_head = re.sub(r"^\d+\.\s*", "", heading)
            short_label = f"{sec_num}. " + clean_head.split("—")[0].strip()
            if len(short_label) > 22:
                short_label = short_label[:21].rstrip() + "…"
            sections.append((sec_id, short_label, []))
            current_sec_id = sec_id
            current_chunks.append(f'<h2 class="sec-title">{format_inline(heading)}</h2>')
            i += 1
            continue

        # H3
        if stripped.startswith("### "):
            flush_list()
            push_chunk(f'<h3 class="sub-title">{format_inline(stripped[4:].strip())}</h3>')
            i += 1
            continue

        # Bullet list
        if stripped.startswith("- "):
            in_list = True
            item_text = stripped[2:].strip()
            # If bullet wraps a single inline code reply (e.g. Section 5.E), render mini copy box
            m = re.match(r"^\*\*([^*]+):\*\*\s*`([^`]+)`$", item_text)
            if m:
                flush_list()
                block_id += 1
                push_chunk(f'<p class="mini-label"><strong>{html.escape(m.group(1))}:</strong></p>')
                push_chunk(render_copy_block(m.group(2), block_id))
            else:
                list_items.append(f"<li>{format_inline(item_text)}</li>")
            i += 1
            continue
        flush_list()

        # Empty line
        if not stripped:
            i += 1
            continue

        # Paragraph
        push_chunk(f'<p class="prose">{format_inline(stripped)}</p>')
        i += 1

    flush_quote()
    flush_list()
    if current_sec_id is not None:
        sections[-1] = (sections[-1][0], sections[-1][1], current_chunks)

    nav_links = [(sid, label) for sid, label, _ in sections]
    sec_html = "\n".join(
        f'<section class="card" id="{sid}">\n{chr(10).join(chunks)}\n</section>'
        for sid, _, chunks in sections
    )
    return title_html, "\n".join(intro_parts), nav_links, sec_html


def build_html(md_text: str) -> str:
    """Construye el documento HTML autocontenido optimizado para iPhone 12 y PDF."""
    title_html, intro_html, nav_links, sec_html = markdown_to_html_sections(md_text)
    nav_pills = "\n".join(
        f'<a class="nav-pill" href="#{sid}">{html.escape(label)}</a>'
        for sid, label in nav_links
    )

    return f"""<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0, viewport-fit=cover">
<title>BARU — Guía de Mensajes y Respuestas</title>
<style>
  :root {{
    --bg: #F6EFE6;
    --card: #FFFFFF;
    --ink: #2C1810;
    --muted: #6A4637;
    --cocoa: #462722;
    --cream: #EFE8DE;
    --dark-box: #1B1715;
    --dark-bar: #2B221E;
    --dark-text: #FAF5EE;
    --gold: #E5A952;
  }}

  * {{
    box-sizing: border-box;
    -webkit-text-size-adjust: 100%;
  }}

  html {{
    scroll-behavior: smooth;
  }}

  body {{
    margin: 0;
    padding: 0;
    background: var(--bg);
    color: var(--ink);
    font-family: -apple-system, BlinkMacSystemFont, "SF Pro Text", "Segoe UI", Roboto, Helvetica, Arial, sans-serif;
    font-size: 16px;
    line-height: 1.5;
  }}

  .wrap {{
    max-width: 720px;
    margin: 0 auto;
    padding: 18px 14px 48px 14px;
    overflow-wrap: anywhere;
  }}

  .hero {{
    background: linear-gradient(145deg, #462722 0%, #2D1814 100%);
    color: #FAF3EC;
    border-radius: 20px;
    padding: 20px 18px;
    box-shadow: 0 10px 26px rgba(45, 24, 20, 0.18);
    margin-bottom: 14px;
  }}

  .hero-badge {{
    display: inline-block;
    font-size: 11px;
    font-weight: 700;
    letter-spacing: 1.6px;
    text-transform: uppercase;
    padding: 5px 12px;
    border-radius: 999px;
    background: rgba(255, 255, 255, 0.12);
    border: 1px solid rgba(255, 238, 228, 0.28);
    margin-bottom: 10px;
  }}

  .hero h1 {{
    font-family: Georgia, "Times New Roman", serif;
    font-size: 24px;
    line-height: 1.2;
    margin: 0 0 8px 0;
    color: #FFFFFF;
  }}

  .hero p {{
    margin: 0;
    font-size: 14.5px;
    color: #EFE5DA;
  }}

  .hero .inline-code {{
    background: rgba(255, 255, 255, 0.16);
    color: #FFE4B8;
    font-size: 19px;
  }}

  .nav-strip {{
    display: flex;
    flex-wrap: wrap;
    gap: 8px;
    margin: 0 0 16px 0;
  }}

  .nav-pill {{
    display: inline-block;
    text-decoration: none;
    background: var(--card);
    color: var(--cocoa);
    border: 1.5px solid rgba(70, 39, 34, 0.22);
    border-radius: 999px;
    padding: 7px 13px;
    font-size: 13px;
    font-weight: 700;
    box-shadow: 0 2px 6px rgba(44, 24, 16, 0.06);
  }}

  .callout {{
    background: #EFE4D6;
    border-left: 4px solid var(--cocoa);
    border-radius: 14px;
    padding: 14px 16px;
    margin: 0 0 16px 0;
    font-size: 14.5px;
  }}

  .callout p {{
    margin: 0 0 8px 0;
  }}

  .callout ul {{
    margin: 0;
    padding-left: 20px;
  }}

  .callout li {{
    margin-bottom: 5px;
  }}

  .card {{
    background: var(--card);
    border: 1px solid rgba(70, 39, 34, 0.14);
    border-radius: 20px;
    padding: 18px 16px;
    margin-bottom: 16px;
    box-shadow: 0 6px 18px rgba(44, 24, 16, 0.06);
  }}

  .sec-title {{
    font-family: Georgia, "Times New Roman", serif;
    font-size: 20px;
    line-height: 1.25;
    color: var(--cocoa);
    margin: 0 0 12px 0;
    padding-bottom: 8px;
    border-bottom: 1.5px solid rgba(70, 39, 34, 0.16);
  }}

  .sub-title {{
    font-size: 16.5px;
    font-weight: 700;
    color: var(--cocoa);
    margin: 18px 0 8px 0;
  }}

  .prose, .mini-label {{
    margin: 8px 0;
    font-size: 15px;
    color: var(--ink);
  }}

  .bullets {{
    margin: 8px 0 10px 0;
    padding-left: 20px;
    font-size: 14.5px;
  }}

  .bullets li {{
    margin-bottom: 6px;
  }}

  .inline-code {{
    background: #EFE8DE;
    color: #3D2016;
    padding: 1px 6px;
    border-radius: 6px;
    font-family: ui-monospace, "SF Mono", Menlo, Consolas, monospace;
    font-size: 13.5px;
    font-weight: 600;
    word-break: break-word;
  }}

  /* Recuadro oscuro estilo código con alto contraste y fácil copia */
  .msg-box {{
    background: var(--dark-box);
    border-radius: 14px;
    overflow: hidden;
    margin: 10px 0 14px 0;
    border: 1px solid rgba(255, 255, 255, 0.08);
    box-shadow: 0 6px 16px rgba(20, 12, 8, 0.18);
    break-inside: avoid;
    page-break-inside: avoid;
  }}

  .msg-bar {{
    display: flex;
    align-items: center;
    justify-content: space-between;
    padding: 8px 12px;
    background: var(--dark-bar);
    border-bottom: 1px solid rgba(255, 255, 255, 0.08);
  }}

  .msg-label {{
    font-size: 12px;
    font-weight: 700;
    letter-spacing: 0.6px;
    text-transform: uppercase;
    color: var(--gold);
  }}

  .copy-btn {{
    appearance: none;
    -webkit-appearance: none;
    border: 1px solid rgba(229, 169, 82, 0.45);
    background: rgba(229, 169, 82, 0.16);
    color: #FFF6E8;
    font-size: 13px;
    font-weight: 700;
    padding: 6px 14px;
    border-radius: 999px;
    cursor: pointer;
  }}

  .copy-btn.copied {{
    background: #2E7D32;
    border-color: #66BB6A;
    color: #FFFFFF;
  }}

  .msg-text {{
    margin: 0;
    padding: 14px;
    color: var(--dark-text);
    font-family: -apple-system, BlinkMacSystemFont, "SF Pro Text", "Segoe UI", Roboto, Helvetica, Arial, sans-serif;
    font-size: 15.5px;
    line-height: 1.48;
    white-space: pre-wrap;
    word-wrap: break-word;
    -webkit-user-select: text;
    user-select: text;
  }}

  @media print {{
    @page {{
      size: A4 portrait;
      margin: 12mm;
    }}
    body {{
      background: #FFFFFF;
      font-size: 13.5px;
    }}
    .wrap {{
      max-width: 100%;
      padding: 0;
    }}
    .nav-strip, .copy-btn {{
      display: none !important;
    }}
    .card, .callout, .hero {{
      box-shadow: none;
    }}
    .hero, .msg-box, .callout, .inline-code {{
      -webkit-print-color-adjust: exact;
      print-color-adjust: exact;
    }}
    .msg-text {{
      font-size: 13.5px;
      padding: 11px 13px;
    }}
  }}
</style>
</head>
<body>
  <div class="wrap">
    <header class="hero">
      <div class="hero-badge">BARU (@baru.sweet) &bull; Guía Rápida</div>
      <h1>{title_html}</h1>
      <p>Toca <strong>Copiar</strong> (o mantén presionado dentro del recuadro oscuro) y pega directo en WhatsApp o Instagram.</p>
    </header>

    <nav class="nav-strip" aria-label="Secciones">
      {nav_pills}
    </nav>

    {intro_html}

    {sec_html}
  </div>

<script>
function copyMsg(id, btn) {{
  var el = document.getElementById(id);
  if (!el) return;
  var text = el.innerText || el.textContent || "";

  function markCopied() {{
    var orig = btn.getAttribute("data-orig") || btn.textContent;
    btn.setAttribute("data-orig", orig);
    btn.textContent = "Copiado ✓";
    btn.classList.add("copied");
    setTimeout(function() {{
      btn.textContent = orig;
      btn.classList.remove("copied");
    }}, 1800);
  }}

  if (navigator.clipboard && navigator.clipboard.writeText) {{
    navigator.clipboard.writeText(text).then(markCopied).catch(function() {{
      fallbackCopy(text, markCopied);
    }});
  }} else {{
    fallbackCopy(text, markCopied);
  }}
}}

function fallbackCopy(text, done) {{
  var ta = document.createElement("textarea");
  ta.value = text;
  ta.setAttribute("readonly", "");
  ta.style.position = "fixed";
  ta.style.top = "-9999px";
  document.body.appendChild(ta);
  ta.focus();
  ta.select();
  ta.setSelectionRange(0, text.length);
  try {{
    document.execCommand("copy");
    done();
  }} catch (e) {{}}
  document.body.removeChild(ta);
}}
</script>
</body>
</html>
"""


def build_pdf(html_path: Path, pdf_path: Path) -> None:
    """Genera PDF preservando fondos oscuros, fuentes, emojis y negritas vía Chrome."""
    chrome = next(
        (
            p
            for p in [
                r"C:\Program Files\Google\Chrome\Application\chrome.exe",
                r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",
                r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
                r"C:\Program Files\Microsoft\Edge\Application\msedge.exe",
            ]
            if Path(p).exists()
        ),
        None,
    )
    if not chrome:
        raise RuntimeError("No se encontró Chrome ni Edge para generar el PDF.")

    temp_dir = Path(tempfile.mkdtemp(prefix="baru_pdf_"))
    try:
        uri = html_path.resolve().as_uri()
        subprocess.run(
            [
                chrome,
                "--headless=new",
                f"--user-data-dir={temp_dir}",
                "--disable-gpu",
                "--no-pdf-header-footer",
                f"--print-to-pdf={pdf_path}",
                uri,
            ],
            check=True,
            capture_output=True,
        )
    finally:
        shutil.rmtree(temp_dir, ignore_errors=True)


def main() -> None:
    md_text = SRC_MD.read_text(encoding="utf-8")
    OUT_HTML.write_text(build_html(md_text), encoding="utf-8")
    build_pdf(OUT_HTML, OUT_PDF)
    print(f"HTML: {OUT_HTML} ({OUT_HTML.stat().st_size} bytes)")
    print(f"PDF:  {OUT_PDF} ({OUT_PDF.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
