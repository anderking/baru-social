# BARU (`@baru.sweet`) — Reglas del Proyecto

Reglas fijas de marca, vocabulario y archivos para todo trabajo dentro de este proyecto.

## 1. Identidad de Marca
- **Nombre comercial:** BARU (`@baru.sweet`)
- **Eslogan oficial:** `PASTELERÍA · CHOCOLATERÍA · REPOSTERÍA CREATIVA`
- **Ubicación y cobertura:** Barquisimeto y Cabudare (Estado Lara, Venezuela) · 100% fresco bajo pedido con delivery cotizado según zona.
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
  - Precios de referencia (tasa BCV): **Caja de 3: $5** · **Caja de 6: $9** · **Caja de 9: $13,50**.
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

## 6. Memoria Continua del Proyecto
- Para conocer la cronología completa de la marca, iteraciones pasadas, aprendizajes y pendientes actuales, lee [`HISTORIAL_BARU.md`](./HISTORIAL_BARU.md) al iniciar tareas de estrategia, nuevos productos o planificación.
- Al cerrar hitos relevantes (nuevas campañas, lanzamientos de productos o cambios de catálogo), actualiza `HISTORIAL_BARU.md` con una síntesis breve y súbelo al repositorio.
