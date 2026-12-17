# Plantilla Maestra de Reels con Imágenes BARU (`@baru.sweet`)

Estándar oficial validado y aprobado a partir de la versión final **`reels-barras-navidad-v01.mp4`** (evolución `v1 → v9` consolidada como versión original definitiva; `20.80 s`, `1080×1920`, `30 fps`, `h264 + aac`). Úsese como punto de partida en cualquier sesión futura para crear Reels publicitarios de productos BARU con fotos reales o imágenes IA (por ejemplo: **cajas de Oreos bañadas en chocolate de 3, 6 y 9 unidades**, brownies, tortas o nuevas temporadas).

- **Proyecto editable de referencia:** [`videos-hyperframes/reels-barras-navidad-v01/index.html`](./videos-hyperframes/reels-barras-navidad-v01/index.html)
- **Render final aprobado:** `videos-editados/reels-barras-navidad-v01.mp4` (`25.0 MB`, `20.80 s`)
- **Generadores automatizados:** [`scripts/generar_voz_baru.py`](./scripts/generar_voz_baru.py) y [`scripts/generar_reel_imagenes_baru.py`](./scripts/generar_reel_imagenes_baru.py)

---

## 1. Registro de Iteraciones (`v1 → v9`) — Qué Funciona y Qué Evitar

| Versión | Qué se cambió | Resultado / Aprendizaje clave |
| --- | --- | --- |
| **`v1`** | Voz `es-VE-PaolaNeural` (`+2%`, EQ `+2.2 dB` en `3200 Hz`), encabezados en `top: 292px` y tarjeta final en `top: 830px` sobre la 6.ª barra. | Voz sonaba aguda ("efecto helio"); textos centrales tapaban parte del chocolate; se corrigieron nombres de producto (*copo* sonaba a *coco*, y la 6.ª barra era *coco*, no naranja). |
| **`v2`** | Cambio de imagen a coco, frase explícita *"copo de nieve dorado"*, voz `es-CO-GonzaloNeural` (`-2%`) con EQ cálida (`220 Hz`), header subido a `top: 184px` y tarjeta final en escena propia con fondo difuminado. | Productos 100 % despejados, cero avisos en `check --json`, mejor calidez vocal. |
| **`v3`** | Adopción de estilo creador viral (`es-VE-SebastianNeural`, `rate="+6%"`, `pitch="+8Hz"`) y conector *"¡Lo mejor es que están listas para regalar!"*. | El ritmo y el conector gustaron mucho, pero el `pitch="+8Hz"` sintético dejó un matiz ligeramente robótico y faltaron pausas entre preguntas/sabores. |
| **`v4`** | `es-VE-SebastianNeural` en **`pitch="+0Hz"`, `rate="+0%"`** (voz neuronal pura), escritura fonética `"Baru"` en el TTS (mostrando `"BARU"` en subtítulos), pregunta real (`¿...?`), afirmación (`.`) y pausas por escena. | Se eliminó el tono robótico conservando el mismo registro natural. |
| **`v5`** | Pausa reducida a **`0.5 s`** tras la pregunta y entre cada barra; **`1.0 s`** tras la afirmación y tras *"¡Lo mejor es que están listas para regalar!"*; nuevas fotos (`ho-ho-ho-arbol-02`, `arbolito-zigzag-arbol`, `duo-arbolitos-arbol`, versiones `-02`); aumento uniforme de fuentes (`30 px / 59 px / 30 px`). | Ritmo visual mucho más dinámico (9 escenas de `1.95 s – 3.50 s`, sin quedarse estático en la primera foto). |
| **`v6`** | Pausa ampliada a **`1.0 s`** después de la barra de coco antes de pasar a *"¡Lo mejor es que están listas para regalar!"*. | Transición mucho más limpia y respirada hacia el cierre. |
| **`v7`** | Tarjeta crema final ajustada a **`AL DETAL Y AL MAYOR BAJO PEDIDO`**, **`Instagram → @baru.sweet`**, **`WhatsApp → 04245843331`** y **`Precios a tasa BCV`**. | Diseño final de cierre aprobado (`0` errores / `0` advertencias en `check --json`, `26/26` contraste). |
| **`v8`** | Cambio de nombre de la 6.ª barra a **`Coco Crocante`** en título de escena (`Sabor tropical`), voz (*"Y coco crocante."*) y subtítulos (`Y COCO CROCANTE`). | Aprobada en flujo (`29/29` contraste, `20.87 s`), luego ajustada para evitar repetir *"crocante"*. |
| **`v9` → `v01` *(Original definitiva)*** | Cambio de la 4.ª barra de *"Almendras crocantes"* a **`Almendras Enteras`** en título (`Almendras Enteras` / `Semillas y copos`), voz (*"Almendras enteras."*) y subtítulos (`ALMENDRAS ENTERAS`), evitando repetir *"crocante"* con **`Coco Crocante`**. Renombrada como **`reels-barras-navidad-v01`**. | **Versión original definitiva** (`0` errores / `0` advertencias en `check --json`, `29/29` contraste, `20.80 s`, `25.0 MB`). |

---

## 2. Especificaciones Visuales Exactas (`1080×1920`, `9:16`)

### 2.1 Paleta de Color Oficial en Video
- **Fondo base del lienzo (`#root`):** `#140b06` (cacao oscuro).
- **Pastilla superior (`.pill-brand`):** fondo `rgba(70, 39, 34, 0.94)` (`#462722`), borde `1.5px solid rgba(255, 238, 228, 0.36)`, texto `#FAF3EC`.
- **Título principal (`.title-main`):** `#FFFFFF` con sombra `0 4px 18px rgba(0, 0, 0, 0.85)`.
- **Subtítulo superior (`.subtitle-top`):** `#FAF3EC` con sombra `0 3px 14px rgba(0, 0, 0, 0.9)`.
- **Viñetas de contraste sobre foto:**
  - Superior (`height: 540px`): `linear-gradient(to bottom, rgba(16, 8, 4, 0.88) 0%, rgba(16, 8, 4, 0.62) 44%, rgba(16, 8, 4, 0.0) 100%)`.
  - Inferior (`height: 640px`): `linear-gradient(to top, rgba(16, 8, 4, 0.92) 0%, rgba(16, 8, 4, 0.64) 45%, rgba(16, 8, 4, 0.0) 100%)`.
- **Tarjeta flotante final (`.bottom-card`):** fondo `#EFE8DE`, texto `#3D2016`, divisor interno `1.5px` en `rgba(61, 32, 22, 0.34)`, `border-radius: 22px`, sombra `0 16px 40px rgba(0, 0, 0, 0.62)`.
- **Subtítulos (`compositions/captions.html`, `z-index: 4`):**
  - Cápsula: `rgba(26, 14, 9, 0.84)`, borde `1.5px solid rgba(239, 232, 222, 0.24)`, `border-radius: 18px`.
  - Palabras inactivas: `#FAF3EC`.
  - Palabra activa (una sola a la vez): fondo `#E5A952` (dorado caramelo) y texto `#2A140C`, cambio instantáneo con `tl.set` para mantener contraste WCAG AA al 100 % en todo momento.

### 2.2 Tipografía y Tamaños Exactos (Fuentes Integradas Hyperframes)
> Usar `"Playfair Display"` y `"Montserrat"` (incluidas en Hyperframes para evitar advertencias `font_family_without_font_face` y superar el piso mínimo de `28 px` en móvil).

| Elemento | Familia y Peso | Tamaño (`px`) | Alineación / Estilo |
| --- | --- | --- | --- |
| **Pastilla superior (`.pill-brand`)** | `"Montserrat"`, `700` | **`30 px`** | Mayúsculas, `letter-spacing: 0.04em`, `padding: 10px 26px` |
| **Título de diapositiva (`.title-main`)** | `"Playfair Display"`, `700` | **`59 px`** | `line-height: 1.06` |
| **Subtítulo superior (`.subtitle-top`)** | `"Montserrat"`, `700` | **`30 px`** | Normal, debajo del título (`margin-bottom: 8px` en título) |
| **Título tarjeta final (`.bottom-headline`)** | `"Playfair Display"`, `700` | **`32 px`** | Mayúsculas, `line-height: 1.18` |
| **Líneas tarjeta final (`.bottom-sublines`)** | `"Montserrat"`, `700` | **`28 px`** | `line-height: 1.28`, `gap: 6px` |
| **Subtítulos (`.hl-word`)** | `"Montserrat"`, `800` | **`40 px`** *(auto-fit min `32 px`)* | Mayúsculas, máximo 3–4 palabras por bloque |

### 2.3 Zonas Seguras y Posiciones (`1080×1920`)
- **Bloque encabezado superior (`.top-header`):** `top: 184px; left: 120px; width: 760px` (con `data-layout-allow-safe-zone` y `data-layout-allow-overlap`; desaparece con `autoAlpha` justo antes de entrar la siguiente escena).
- **Zona libre del producto:** entre `y ≈ 380 px` y `y ≈ 1050 px` queda despejada en todas las escenas de producto.
- **Tarjeta crema final (`.bottom-card-wrap`):** `top: 520px; left: 120px; width: 700px; padding: 20px 26px`.
- **Fondo de escena final (`.scene-photo-cta`):** `filter: blur(6px) brightness(0.72)` para que la tarjeta crema resalte manteniendo reconocible la foto de fondo.
- **Contenedor de subtítulos (`#hl-container`):** `left: 96px; top: 1065px; width: 688px; height: 175px` (respeta la columna derecha de botones de Instagram/TikTok/Shorts y el límite inferior `<= 1248 px`).

### 2.4 Dinámica de Animación y Modularidad
- **Máximo `<= 3` elementos `.clip` por archivo HTML:** las 9 escenas se dividen automáticamente en `scenes-1.html`, `scenes-2.html` y `scenes-3.html` (`index.html` tiene `z-index` `1, 2, 3` y `captions` en `z-index: 4`).
- **Cuadro 0 visible desde `t = 0`:** la primera escena arranca en `opacity: 1; visibility: "visible"` para que la miniatura en redes nunca salga oscura (`first_frame_empty`).
- **Movimiento Ken Burns suave:** se anima únicamente el hijo `<img>` (`scale` alternando `1.03 → 1.10` y `1.10 → 1.03`, `x` `-12 → 12` o `12 → -12`, `ease: "none"`, `data-layout-allow-overflow`).
- **Crossfade entre escenas:** solapamiento de **`0.25 s`** entre escenas consecutivas (`fade = Math.min(0.28, dur * 0.25)`), ocultando el `.top-header` saliente en `0.12 s` con `autoAlpha` para evitar texto superpuesto o `text_occluded`.

---

## 3. Voz, Pausas, EQ y Música (`generar_voz_baru.py`)

- **Motor TTS:** `edge-tts` con **`es-VE-SebastianNeural`** en **`rate: "+0%"`** y **`pitch: "+0Hz"`** *(sin alteración sintética de pitch para evitar sonido robótico)*.
  *(Nota: el valor por defecto en [`generar_voz_baru.py`](./scripts/generar_voz_baru.py) coincide con esta configuración.)*
- **Pronunciación de marca:** escribir `"Baru"` en `text` y `["...", "BARU."]` en `display_words` para que la locución suene natural y los subtítulos muestren **`BARU.`**.
- **Cadena de audio FFmpeg (`voiceover.mp3`):**
  - `highpass=f=80,lowpass=f=10500,equalizer=f=220:t=q:w=1.2:g=1.6,loudnorm=I=-16:TP=-1.5:LRA=8,aresample=48000,apad=whole_dur=<total>`
- **Música de fondo (`bgm.mp3`, `--with-bgm`):** instrumental cálida `92 BPM` (`Fmaj7 -> Dm9 -> Bbmaj7 -> C13`) montada en `index.html` con `data-volume="0.22"`, `data-fade-in="0.4"`, `data-fade-out="0.8"`.
- **Cadencia de pausas (`lead-in = 0.25 s`) validada en `v9`:**
  1. **Gancho (pregunta `¿...?`):** pausa posterior **`0.5 s`**.
  2. **Presentación de marca (afirmación `.`):** pausa posterior **`1.0 s`**.
  3. **Cada presentación / variedad / caja (frases cortas con `.`):** pausa posterior **`0.5 s`** entre ítems y **`1.0 s`** después del último ítem antes del beneficio.
  4. **Frase de beneficio (`¡Lo mejor es que...!`):** pausa posterior **`1.0 s`**.
  5. **Cierre comercial (`Pídelas al detal o al mayor.`):** `gap = 0.0` (cierra con `0.45 s` de cola musical).

---

## 4. Plantilla JSON Lista para Nuevas Campañas (Ejemplo: Cajas de Oreos)

Cuando envíes las fotos de **Oreos bañadas en chocolate (cajas de 3, 6, 9 y al mayor)** u otra línea, solo adaptamos estos dos JSON (respetando el vocabulario de `AGENTS.md`: *"Oreos bañadas en chocolate"*, precios referenciales BCV si el usuario confirma mostrarlos, o enfoque regalo/lotes):

### 4.1 Ejemplo de `guion_<campana>.json`
```json
{
  "voice": "es-VE-SebastianNeural",
  "rate": "+0%",
  "pitch": "+0Hz",
  "continuous": false,
  "scenes": [
    { "id": "sc1_pregunta", "text": "¿Buscas el detalle dulce perfecto?", "gap": 0.5 },
    {
      "id": "sc2_afirmacion",
      "text": "Prueba nuestras Oreos bañadas en chocolate Baru.",
      "display_words": ["Prueba", "nuestras", "Oreos", "bañadas", "en", "chocolate", "BARU."],
      "gap": 1.0
    },
    { "id": "sc3_item1", "text": "Caja de tres unidades.", "gap": 0.5 },
    { "id": "sc4_item2", "text": "Caja de seis unidades.", "gap": 0.5 },
    { "id": "sc5_item3", "text": "Y caja de nueve unidades.", "gap": 1.0 },
    { "id": "sc6_beneficio", "text": "¡Lo mejor es que están listas para regalar!", "gap": 1.0 },
    { "id": "sc7_cta", "text": "Pídelas al detal o al mayor.", "gap": 0.0 }
  ]
}
```

### 4.2 Estructura de escena final en `spec_<campana>.json`
```json
{
  "start": 0.0,
  "duration": 2.34,
  "image": "c:/Users/ander/OneDrive/Desktop/Baru/<carpeta>/<imagen-cierre>",
  "blur_bg": true,
  "pill": "BARU • BARQUISIMETO & CABUDARE",
  "title": "¡Reserva las tuyas!",
  "subtitle": "Entregas frescas bajo pedido",
  "card_headline": "AL DETAL Y AL MAYOR BAJO PEDIDO",
  "card_sublines": [
    "Instagram → @baru.sweet",
    "WhatsApp → 04245843331",
    "Precios a tasa BCV"
  ]
}
```

---

## 5. Flujo Rápido de Ejecución (Comandos)

1. **Generar voz, música y `audio_meta.json`:**
   ```powershell
   python scripts\generar_voz_baru.py --config "<ruta-guion.json>" --out-dir "videos-hyperframes\<proyecto>\assets" --lead-in 0.25 --with-bgm
   ```
2. **Alinear tiempos de cada escena con `audio_meta.json` (`0.25 s` de crossfade) y generar el proyecto:**
   ```powershell
   python scripts\generar_reel_imagenes_baru.py --spec "<ruta-spec.json>"
   ```
3. **Validar (`0` errores y `0` advertencias), revisar snapshots y renderizar:**
   ```powershell
   Set-Location "videos-hyperframes\<proyecto>"
   node "C:\Users\ander\.agents\skills\hyperframes\scripts\plugin-cli.mjs" lint --json
   node "C:\Users\ander\.agents\skills\hyperframes\scripts\plugin-cli.mjs" check --json
   node "C:\Users\ander\.agents\skills\hyperframes\scripts\plugin-cli.mjs" snapshot --at <tiempos> --json
   node "C:\Users\ander\.agents\skills\hyperframes\scripts\plugin-cli.mjs" render --quality delivery --low-memory-mode --skill=hyperframes -o "c:\Users\ander\OneDrive\Desktop\Baru\videos-editados\<nombre-final>.mp4"
   ```
