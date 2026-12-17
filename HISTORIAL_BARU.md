# BARU (`@baru.sweet`) — Historia, Decisiones y Hoja de Ruta

Documento vivo con la síntesis cronológica de la marca, aprendizajes clave de diseño/ventas y próximos pasos. Mantener actualizado al cerrar cada campaña, nuevo producto o hito importante.

---

## 1. Cronología de Evolución (Resumen)

### Etapa 1: Auditoría de Instagram y Base Visual *(07–12 dic 2026)*
- **Inicio:** Análisis del perfil `@baru.sweet` para definir pilares visuales, estructura del feed y orden de catálogo.
- **Activos base creados:**
  - Portadas de historias destacadas (`destacadas/`).
  - Plantillas informativas para historias (`stories/`).
  - Limpieza y ambientación realista de fotos de tortas personalizadas (`tortas/`) y bandeja de brookies (`tortas & brownies/bandeja-brookies-empaque.jpg`).
  - Portadas de Facebook (`facebook/`).
- **Integración:** Conexión de **Metricool** (`brandId: 8816132`, zona horaria `America/Caracas`) para programar y editar publicaciones directamente.

### Etapa 2: Campaña Navidad — Oreos Bañadas en Chocolate *(12–13 dic 2026)*
- **Publicidad gráfica (`publicidad/oreo-suelta-03-publicidad.png`):** Se definió el formato publicitario BARU sobre la foto de la Oreo mordida:
  - Pastilla superior `BARU • BARQUISIMETO & CABUDARE` (`#462722`), título grande editorial en blanco, barra inferior crema angosta (`#EFE8DE`) con línea divisoria y subtítulo grande legible en móvil, dejando zonas seguras para Feed/Stories/Reels.
  - Se simplificó el texto a *"bañadas en chocolate"* (sin dividir blanco y oscuro salvo pedido expreso).
- **Catálogo de cajas navideñas (`oreos de chocolate/`):** Se completaron las series faltantes de **3, 4, 6 y 9 unidades** tanto en caja **con tapa/visor/lazo** como en caja **abierta sin tapa** con marshmallows.
- **Ventas y Meta Ads:** Se estructuraron mensajes cortos para WhatsApp, respuestas para redireccionar contactos desde estados de familiares y 3 preguntas automáticas de Meta Ads.

### Etapa 3: Evolución de Marca, Logo y Porciones Triangulares *(14–15 dic 2026)*
- **Identidad y eslogan:** Tras consultas de clientes pidiendo bombones (producto que no ofrecemos), se eliminó *"bombonería"* y se adoptó el eslogan oficial **`PASTELERÍA · CHOCOLATERÍA · REPOSTERÍA CREATIVA`**.
  - Se produjeron dos versiones finales de logo/sticker (`logos/logo-baru-06-sticker-final.jpg` con teléfono `04245843331` y `logos/logo-baru-07-sin-telefono-final.jpg` sin teléfono).
- **Estandarización de porciones (`tortas & brownies/`):**
  - Se consolidaron 4 sabores en 3 vistas cada uno (`01-plato-casa`, `02-mesa-madera`, `03-banner-baru`): **Brownie de pistacho**, **Torta de chocolate con arequipe** (v1 y v2 fiel al montaje real sin patrón malla), **Torta de chocolate con Samba** y **Torta de chocolate con café**.
  - Se editaron 2 videos verticales para Stories mostrando el armado de la torta con arequipe (`story-arequipe-proceso-01.mp4` y `story-arequipe-proceso-02-lento-sin-audio.mp4`).
- **Aprendizaje técnico en Metricool:** Se confirmó que las Stories auto-publicadas en Instagram exigen relación exacta **`9:16` (`1080x1920`)**.

### Etapa 4: Campaña Navidad — Barras de Chocolate y Pedidos por Lotes *(14–16 dic 2026)*
- **Validación comercial (B2B / Negocios):** Se cerró un primer pedido importante de **lote navideño de 50 barras de chocolate** para un comercio que las regaló a sus clientes.
  - Se definieron reglas de cotización al detal (**$3 c/u** o **2 x $5**) y al mayor (desde 10 unidades, a **tasa BCV** con **50% de abono** para agendar), y se definió recomendar solo productos secos para cajas de regalo corporativas (*barras, Oreos, galleticas y galletas craqueladas*).
- **Vocabulario fijo:** Llamarlas siempre **"barras de chocolate"** (nunca *"tabletas"* ni *"artesanales"*).
- **Pieza publicitaria (`publicidad/barras-feliz-navidad-publicidad-04.jpg`):**
  - Reemplazo de fondo blanco por árbol navideño (`barras-feliz-navidad-arbol.jpg`).
  - Creación de la plantilla local HTML/Chrome (`render-ad.ps1`) con luz selectiva sobre el producto/manos para que el degradado oscuro arriba/abajo no apague el chocolate, enfocada en ventas **AL DETAL Y AL MAYOR** (sin precios en imagen).
  - Programación en Metricool y 3 FAQs automáticas en Meta Ads.

### Etapa 5: Sistematización y Repositorio del Proyecto *(16 dic 2026)*
- Consolidación de carpetas en `c:\Users\ander\OneDrive\Desktop\Baru` y renombrado descriptivo por producto/temporada.
- Creación de `AGENTS.md`, la skill reutilizable `diseno-publicidad-baru` (con plantilla HTML y script de render), y respaldo versionado en GitHub (`https://github.com/anderking/baru-social.git`, rama `main`).

### Etapa 6: Flujo Automatizado de Reels con Hyperframes y Plantilla Maestra *(16–17 dic 2026)*
- **Infraestructura de video:** Se habilitó el stack `Hyperframes 0.10.46` + `FFmpeg 9.1` + `faster-whisper 1.2.1` + `edge-tts 7.4.2`, carpetas (`scripts/`, `videos-hyperframes/`, `media-entrada/`, `videos-editados/`) y `.gitignore` actualizado.
- **Primer Reel publicitario aprobado (`reels-barras-navidad-v01.mp4`, `20.80 s`):**
  - Se renombró `barras-navidad-regalos-coco-arbol-02.jpeg` (como **Coco Crocante**) y `barras-navidad-blanco-marmoleado-corona-arbol-02.jpeg`, incorporando además las barras navideñas `ho-ho-ho`, `arbolito-zigzag` y `duo-arbolitos`, y ajustando la 4.ª barra a **Almendras Enteras** para evitar repetir *"crocante"*.
  - Tras 9 iteraciones (`v1 → v9`) se consolidó el estándar de locución natural (`es-VE-SebastianNeural`, `rate="+0%"`, `pitch="+0Hz"`), pausas exactas (`0.5 s` / `1.0 s`), tipografía (`30 px / 59 px / 30 px`) y tarjeta de cierre oficial (`AL DETAL Y AL MAYOR BAJO PEDIDO`, `Instagram → @baru.sweet`, `WhatsApp → 04245843331`, `Precios a tasa BCV`).
- **Documentación reutilizable:** Se creó [`TEMPLATE_REEL_BARU.md`](./TEMPLATE_REEL_BARU.md) como plantilla maestra para próximas campañas (como cajas de Oreos de 3, 6 y 9 unidades).
- **Nuevas piezas de barra marmoleada y guía de mensajes (16–17 dic 2026):**
  - Se generaron las piezas `3:4` (`publicidad/barras-blanco-marmoleado-publi-con-precio.jpg` y `sin-precio.jpg`, extendiendo el fondo `9:16` a `3:4` con IA sin blur lateral) y `9:16` (`stories/story-barras-blanco-marmoleado-con-precio.jpg` y `sin-precio.jpg`), corrigiendo `render-ad.ps1` para `ffmpeg` en PowerShell.
  - Se creó [`MENSAJES_Y_RESPUESTAS.md`](./MENSAJES_Y_RESPUESTAS.md) con guiones para WhatsApp, comentarios/DM de Instagram y Meta Ads, más [`GEMINI.md`](./GEMINI.md) para compatibilidad directa entre cuentas y agentes.

---

## 2. Aprendizajes Clave (Para No Repetir Errores)
1. **Imágenes promocionales:** No usar IA para colocar textos o tarjetas si la foto ya tiene buen fondo; usar `diseno-publicidad-baru` (`plantilla-ad-baru.html` + `render-ad.ps1`) para ortografía exacta, colores corporativos (`#462722`, `#EFE8DE`, `#3D2016`, `#FFFFFF`) y luz selectiva en el producto.
2. **Márgenes en anuncios y Stories:** Mantener la tarjeta inferior despegada del borde (`bottom ~8%`) para que los botones de WhatsApp en Meta Ads no la tapen, y generar Stories exclusivas siempre en `9:16` (`1080x1920`).
3. **Respeto de archivos:** Nunca sobrescribir originales ni copias aprobadas; numerar nuevas versiones (`-02`, `-03`, `-04`).

---

## 3. Hoja de Ruta (Pendientes y Siguientes Pasos)
- [x] **Brownie de Samba (`tortas & brownies/`):** Serie estándar completada a partir de `WhatsApp Image 2026-12-15 at 9.54.42 PM.jpeg` (`porcion-brownie-samba-01-plato-casa.jpg`, `02-mesa-madera.jpg`, `03-banner-baru.jpg`) y Story promocional del día (`stories/story-brownies-pistacho-samba-01-9x16.jpg`) junto con **Brownie de Pistacho**.
- [ ] **Brownie de Chocolate pendiente (`tortas & brownies/`):** Editar la serie estándar (`01-plato-casa`, `02-mesa-madera`, `03-banner-baru`) para `WhatsApp Image 2026-12-15 at 9.54.43 PM.jpeg` *(Brownie de Chocolate)*.
- [ ] **Pauta de video ASMR:** Evaluar relanzar o mejorar descripción del Reel ASMR empaquetando barras de chocolate (`https://www.instagram.com/p/DYHzM8vCIhu/`) para futura publicidad.
- [ ] **Nuevas temporadas 2027:** Adaptar la skill `diseno-publicidad-baru` a futuras campañas (**San Valentín**, **Día de las Madres**, lanzamientos y lotes corporativos).
- [ ] **Mantenimiento continuo:** Al cerrar nuevos productos o campañas importantes, resumir lo logrado aquí y respaldar con `git commit` + `git push`.
