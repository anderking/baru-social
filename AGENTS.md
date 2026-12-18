# BARU (`@baru.sweet`) — Reglas del Proyecto

Reglas fijas de marca, vocabulario y archivos para todo trabajo dentro de este proyecto.

## 1. Identidad de Marca
- **Nombre comercial:** BARU (`@baru.sweet`)
- **Eslogan oficial:** `PASTELERÍA · CHOCOLATERÍA · REPOSTERÍA CREATIVA`
- **Ubicación y cobertura:** Barquisimeto y Cabudare (Estado Lara, Venezuela) · Delivery cotizado según zona (no mencionar *"no tenemos tienda física"* de entrada; solo aclararlo si el cliente pregunta por ubicación). Barras de chocolate al detal listas para entrega inmediata; tortas y lotes grandes bajo pedido.
- **WhatsApp oficial (enlace para Metricool / Facebook / bio):** `https://wa.link/wsay3l`
- **Teléfono comercial (stickers / etiquetas):** `04245843331`
- **Moneda y pagos:** Precios referenciados a **tasa BCV**. Pedidos agendados con anticipación requieren **50% de abono** para iniciar producción.

## 2. Reglas Estrictas de Vocabulario
- **Barras de chocolate:** Llamarlas siempre **"barras de chocolate"**.
  - **Prohibido** llamarlas *"tabletas"* o *"barras artesanales"*.
  - Usar **"al detal"** y **"al mayor"** / **"por lotes"** (no *"en bulk"* en textos al cliente).
  - Precios de referencia (confirmar antes de publicar si no se pidieron explícitamente): detal **$3 c/u** o promo **2 x $5**; mayor desde 10 unidades según lote, todo a **tasa BCV**.
- **Eslogan / servicios:** **No usar** la palabra *"bombonería"* (BARU no ofrece bombones actualmente).
- **Oreos cubiertas / navideñas:** Referirse a ellas simplemente como **"Oreos bañadas en chocolate"** (no separar *"chocolate blanco y oscuro"* salvo que el usuario lo pida).
  - Precios de referencia (tasa BCV): **Individual en bolsita de celofán: $1,50** · **Caja de 3: $5** · **Caja de 6: $9** · **Caja de 9: $13,50**.
- **Cajas de regalo / pedidos corporativos (larga duración):** Recomendar productos secos que duren varios días sin refrigeración: **barras de chocolate** (con diseño de temporada si aplica), **Oreos bañadas en chocolate**, **galleticas** (porciones de 20 o adaptadas a la caja) y **galletas craqueladas de chocolate**. **No ofrecer tortas húmedas ni bombones** para este formato.
- **Enlace de WhatsApp en redes:**
  - En **Facebook** y **Metricool**, incluir `https://wa.link/wsay3l`.
  - Recordar que en captions de **Instagram** las URLs no son clicables (el enlace activo está en la bio de `@baru.sweet`).

## 3. Reglas de Imágenes y Manejo de Archivos
- **Nunca sobrescribir ni borrar** fotos originales ni versiones anteriores aprobadas cuando se pida un ajuste o *"una copia"*.
- Guardar nuevas ediciones en su carpeta temática dentro de este proyecto (`c:\Users\ander\OneDrive\Desktop\Baru`) con nombres descriptivos en minúsculas/guiones y agrupados por serie (`-02`, `-03`, `-04`, etc.):
  - `barras de chocolate/` · `oreos de chocolate/` · `tortas/` · `tortas & brownies/`
  - `publicidad/` · `stories/` · `destacadas/` · `facebook/` · `logos/`
- Para **piezas publicitarias o promocionales** (Navidad, San Valentín, Día de las Madres, promociones o Metricool), activar y seguir la skill `diseno-publicidad-baru` en `.agents/skills/diseno-publicidad-baru/SKILL.md`.

## 4. Productos Estándar y Consistencia Visual
- **Porciones triangulares** (Brownie de pistacho, Torta de chocolate con arequipe, Torta de chocolate con Samba, Torta de chocolate con café):
  1. `01-plato-casa`: plato blanco real, fondo limpio estilo hogar.
  2. `02-mesa-madera`: porción triangular alargada y natural sobre plato en mesa de madera cálida con servilleta, cubierto y fondo difuminado.
  3. `03-banner-baru`: toma superior con espacio holgado entre plato y punta, banner inferior BARU y pie `PASTELERÍA · CHOCOLATERÍA · REPOSTERÍA CREATIVA`.
  - El relleno y la cobertura deben coincidir en textura y tonalidad real (sin patrones artificiales tipo malla).
- **Cajas de Oreos navideñas:** Mantener consistencia entre serie **con tapa y visor/lazo** (3, 6, 9) y serie **abierta sin tapa** (3, 4, 6, 9) con marshmallows y fondo navideño cálido.

## 5. Git y Respaldo en GitHub
- **Remoto:** `https://github.com/anderking/baru-social.git` (rama `main`).
- **Autenticación aislada:** Este repositorio usa configuración **local** (`credential.useHttpPath = true`, `credential.username = anderking`). No modificar la configuración global de Git para no afectar otros proyectos (`anderson1794` o Azure DevOps).
- **Límite de archivos:** Evitar subir videos pesados (`> 50 MB`) o archivos temporales al repositorio.
- **Migración a otra PC:** Para clonar, restaurar archivos ignorados e instalar dependencias en una PC nueva, consulta [`SETUP_PC.md`](./SETUP_PC.md).

## 6. Memoria Continua y Plantillas del Proyecto
- Para conocer la cronología completa de la marca, iteraciones pasadas, aprendizajes y pendientes actuales, lee [`HISTORIAL_BARU.md`](./HISTORIAL_BARU.md) al iniciar tareas de estrategia, nuevos productos o planificación.
- Para redactar respuestas a clientes en WhatsApp, comentarios/DM de Instagram o Meta Ads, consulta [`MENSAJES_Y_RESPUESTAS.md`](./MENSAJES_Y_RESPUESTAS.md) y mantén los guiones actualizados cuando cambien precios, promos o políticas.
- Para consultar o registrar clientes con ventas cerradas e histórico de pedidos/pagos, revisa y actualiza [`CLIENTES_Y_VENTAS.md`](./CLIENTES_Y_VENTAS.md).
- Al cerrar hitos relevantes (nuevas campañas, lanzamientos de productos o cambios de catálogo), actualiza `HISTORIAL_BARU.md` con una síntesis breve y súbelo al repositorio.

---

## 7. Producción Automatizada de Reels y Videos Verticales (`1080×1920`, `9:16`)

### 7.1 Stack Verificado y Skills
- **Motor principal:** **Hyperframes** (`0.10.46`, `chrome-headless-shell` en caché local), invocado siempre con:
  `node "C:\Users\ander\.agents\skills\hyperframes\scripts\plugin-cli.mjs" <comando>`
- **Runtime del equipo:** `Node.js v24.22.1`, `Python 3.12.10`, `FFmpeg / FFprobe 9.1-full_build`.
- **Transcripción / alineación:** `faster-whisper 1.2.1` (modelo `small`, CPU `int8`).
- **Locución IA (cuando no haya audio propio):** `edge-tts 7.4.2` (voz natural en español latino, por defecto `es-VE-SebastianNeural` en `rate="+0%"` y `pitch="+0Hz"` con EQ cálida `220 Hz`, o `es-CO-GonzaloNeural` / `es-CO-SalomeNeural` / `es-MX-DaliaNeural`).
- **Plantilla maestra aprobada para Reels de imágenes (`v9`):** [`TEMPLATE_REEL_BARU.md`](./TEMPLATE_REEL_BARU.md) — contiene todas las definiciones exactas de paleta, tamaños (`30 px / 59 px / 30 px`), pausas (`0.5 s / 1.0 s`), tarjeta de cierre (`AL DETAL Y AL MAYOR BAJO PEDIDO`, `Instagram → @baru.sweet`, `WhatsApp → 04245843331`, `Precios a tasa BCV`) e historial de iteraciones (`v1 → v9`).
- **Skills de video disponibles (`C:\Users\ander\.agents\skills\`):** `hyperframes`, `hyperframes-cli`, `hyperframes-registry`, `media-use`, `style-sampling`, `slideshow`.

### 7.2 Carpetas del Flujo de Video
- `media-entrada/videos/` *(ignorada por Git)*: clips crudos grabados (cámara, proceso de horneado/armado, CapCut).
- `media-entrada/imagenes/` *(ignorada por Git)*: imágenes generadas por IA o fotos crudas seleccionadas para animar.
- `videos-hyperframes/<nombre-reel>/`: proyecto Hyperframes editable (`index.html`, `hyperframes.json`, `compositions/`, y `assets/` cuyos `.mp4`/`.mp3`/`.wav` y `.hyperframes/` quedan ignorados por Git).
- `videos-editados/` *(ignorada por Git)*: renders finales `.mp4` listos para publicar (`<nombre>.mp4`, iterando en `<nombre>_v2.mp4` sin sobrescribir aprobados).
- `scripts/`: utilidades reutilizables BARU:
  - [`scripts/baru_hf_common.py`](./scripts/baru_hf_common.py) — paleta BARU, zonas seguras `9:16` y generador de `captions.html`.
  - [`scripts/auditar_clip_baru.py`](./scripts/auditar_clip_baru.py) — audita clips crudos (`silencedetect > 0.45 s` + `faster-whisper small/int8` con `word_timestamps=True`).
  - [`scripts/preparar_clip_baru.py`](./scripts/preparar_clip_baru.py) — recorte limpio FFmpeg, aire inicial (`0.25–0.50 s` `tpad`), `delogo` CapCut opcional, velocidad opcional (`1.1x–1.2x`), normalización `-16 LUFS / 48 kHz`, export `30 fps`, `-g 30`, `-crf 18`, `yuv420p`.
  - [`scripts/generar_voz_baru.py`](./scripts/generar_voz_baru.py) — locución `edge-tts` + BGM cálida opcional y `audio_meta.json`.
  - [`scripts/generar_reel_video_baru.py`](./scripts/generar_reel_video_baru.py) — arma proyectos Hyperframes para videos grabados con tarjetas en cámara y slides B-roll de producto/precios/proceso.
  - [`scripts/generar_reel_imagenes_baru.py`](./scripts/generar_reel_imagenes_baru.py) — arma proyectos Hyperframes 100% animados con fotos/imágenes IA, voz en off, música suave y subtítulos.

### 7.3 Estándar Visual BARU en Video (`1080×1920`)
- **Paleta y tipografía (compatibles con Hyperframes):** fondo cacao oscuro `#140b06` / `#1c0e09`, pastilla cacao-vino `#462722` (`rgba(70, 39, 34, 0.94)` + borde `rgba(255, 238, 228, 0.36)`), tarjeta crema `#EFE8DE` con tinta `#3D2016`, resaltado dorado caramelo `#E5A952` (texto `#2A140C`) sobre cápsula oscura `rgba(26, 14, 9, 0.84)`. Fuentes integradas: `Playfair Display` (títulos editoriales) y `Montserrat 800` (subtítulos).
- **Subtítulos (`z-index: 4`):** `Montserrat 800`, 3–4 palabras por bloque, `immediateRender: false` en GSAP para iluminar **una sola palabra a la vez**, en `top: 1065px`, `left: 96px`, `width: 688px` (deja libre la columna derecha de botones en IG/TikTok/Shorts).
- **Tarjeta superior en cámara:** cuando salga una persona hablando, usar tarjeta compacta de 2 líneas en `top: 168px`, `left: 96px`, `width: 688px` (`data-layout-allow-safe-zone`), sin tapar rostro ni barra superior.
- **Slides B-roll de producto/proceso:** *crossfades* rápidos (`~0.26 s`) en `left: 120px`, `top: 292px` (encabezado) + `top: 436px` (`680×556 px` para foto, ingredientes, precio tasa BCV o pasos), manteniendo siempre voz y subtítulos visibles encima (`z-index: 4`).
- **Modularidad Hyperframes:** máximo **`<= 3` elementos `.clip`** por archivo HTML y subcomposiciones en `compositions/` enlazadas con `data-composition-src`.

### 7.4 Validación y Render Obligatorios
1. Auditar y preprocesar el crudo (`auditar_clip_baru.py` -> `preparar_clip_baru.py`), o generar voz (`generar_voz_baru.py`).
2. Generar el proyecto en `videos-hyperframes/<nombre>/` y validar dentro de esa carpeta:
   ```powershell
   node "C:\Users\ander\.agents\skills\hyperframes\scripts\plugin-cli.mjs" lint --json
   node "C:\Users\ander\.agents\skills\hyperframes\scripts\plugin-cli.mjs" check --json
   node "C:\Users\ander\.agents\skills\hyperframes\scripts\plugin-cli.mjs" snapshot --at <tiempos> --json
   ```
3. Confirmar **0 errores y 0 advertencias** en `check --json` e inspeccionar visualmente los PNG de `.hyperframes/artifacts/snapshots/`.
4. Renderizar con bajo consumo de memoria y sin sobrescribir entregas previas:
   ```powershell
   node "C:\Users\ander\.agents\skills\hyperframes\scripts\plugin-cli.mjs" render --quality delivery --low-memory-mode --skill=hyperframes -o "c:\Users\ander\OneDrive\Desktop\Baru\videos-editados\<nombre>.mp4"
   ```
