---
name: diseno-publicidad-baru
description: >-
  Guía completa y plantilla para crear piezas gráficas publicitarias, textos de
  Metricool y preguntas automáticas de Meta Ads para BARU (@baru.sweet) a partir
  de fotos de productos (Navidad, San Valentín, Día de las Madres, promociones
  y lanzamientos). Úsala siempre que el usuario envíe una foto para convertirla
  en publicidad o pida adaptar el formato BARU a una nueva campaña o temporada.
---

# Diseño Publicitario y Campañas BARU

Sigue este flujo paso a paso para entregar piezas exactas a la primera, evitando
retrabajos en márgenes, colores, contraste o textos.

## Paso 1: Confirmar datos antes de diseñar (hacer preguntas si faltan)

Antes de generar la imagen, revisa qué datos ya dio el usuario y pregunta de forma
breve y ordenada solo por los puntos que falten:

1. **Ocasión y fondo:** ¿Es Navidad, San Valentín, Día de las Madres, Día del Padre u otra promo? ¿Conservamos el fondo de la foto original o lo reemplazamos por un ambiente temático?
2. **Textos superiores:**
   - Pastilla superior: por defecto `BARU • BARQUISIMETO & CABUDARE` (confirmar si cambia).
   - **Título principal** (ej. *Barras de Chocolate*, *Oreos de San Valentín*, *Tortas para Mamá*).
   - **Subtítulo superior** (ej. *Edición especial de Navidad*, *Detalle perfecto para regalar*).
3. **Tarjeta inferior flotante:**
   - ¿Lleva **precios** (como `CAJA DE 3 $5 · CAJA DE 6 $9 · CAJA DE 9 $13,50`) o va **sin precios** (enfoque regalo / `AL DETAL Y AL MAYOR` / lotes corporativos)?
   - Texto exacto de la **línea principal** y del **subtítulo inferior**.
4. **Formato y entregables extra:**
   - ¿Formato `3:4` (`1080x1440`, recomendado para Feed/Anuncios) o `9:16` (`1080x1920`, Stories exclusivas)?
   - ¿Necesitas también **copy para Metricool** (con hashtags y `https://wa.link/wsay3l`) y las **3 preguntas automáticas con respuesta para Meta Ads**?

*(Si el usuario pide propuestas primero, entrega 3 opciones concretas de textos y ángulos antes de generar la imagen).*

---

## Paso 2: Elegir el método correcto (Plantilla Local vs IA)

- **Usa IA (`image-generator`) SOLO cuando sea necesario:**
  - Cambiar o limpiar el fondo real de la foto (ej. quitar pared blanca/sillas y poner árbol navideño, mesa cálida o ambiente de temporada).
  - Extender naturalmente una foto `9:16` a formato `3:4` cuando falte aire lateral o superior (nunca rellenar los lados con blur artificial).
  - Crear variantes de presentación o props (ej. cajas con más unidades, eliminar ruido).
- **Usa la plantilla local HTML + Chrome (`./references/plantilla-ad-baru.html` + `./scripts/render-ad.ps1`) para agregar textos, pastilla, tarjeta inferior y luces:**
  - Garantiza ortografía 100% exacta en español.
  - Garantiza los códigos hex exactos de marca.
  - Mantiene intacto el producto, las manos y los empaques sin deformaciones ni aspecto plástico.
  - No consume cuota de generación de imágenes IA.

*(Si primero debes cambiar el fondo con IA, genera la foto limpia SIN texto, verifica que el producto quede intacto, y luego monta los textos con la plantilla local).*

---

## Paso 3: Especificaciones Visuales Probadas (Estándar BARU)

Estos parámetros vienen de iteraciones reales aprobadas sobre *Oreos Navideñas* y *Barras Navideñas*:

### 1. Lienzo y Zonas Seguras (Móvil / Feed / Stories / Reels)
- **Feed, Reels y Anuncios:** Tamaño base **`1080x1440`** (relación `3:4` vertical).
- **Stories en Metricool (Regla estricta):** Todo arte destinado a **Instagram/Facebook Stories** debe generarse obligatoriamente en relación exacta **`9:16` (`1080x1920`)**; Metricool rechaza auto-publicar historias en Instagram si la imagen es `3:4` (`0.75`).
- Dejar **aire superior** encima del producto para que el título y el subtítulo nunca toquen ni tapen el chocolate/postre. Si la foto está muy pegada al borde superior, desplazarla ligeramente hacia abajo (`~60-70px`) con relleno superior difuminado y máscara suave (`linear-gradient`) para que no exista línea de corte.

### 2. Pastilla Superior (`BARU • BARQUISIMETO & CABUDARE`)
- **Color de fondo:** marrón cacao-vino exacto **`#462722`** (`rgba(70, 39, 34, 0.94)`).
- **Borde:** `1.5px solid rgba(255, 238, 228, 0.36)`.
- **Tipografía:** sans-serif (`Segoe UI`), **`#FAF3EC`**, mayúsculas, **`font-weight: 700` (negrita)**, tamaño generoso (`24px` en lienzo `1080x1440`), `padding: 11px 32px`.
- **Margen superior:** `top: ~82px` (~5.7%–6.3% desde el borde superior, nunca pegada arriba).

### 3. Título y Subtítulo Superiores
- **Título principal:** serif editorial (`Georgia`, `font-weight: 700`), **`#FFFFFF` blanco puro** (no crema apagado), `~80px`, con sombra oscura suave de relieve.
- **Subtítulo superior:** sans-serif (`Segoe UI`, `font-weight: 700` **negrita**), **`#FFFFFF` blanco puro**, tamaño bien legible en móvil (`~35px`).

### 4. Oscurecido de Fondo + Luz Selectiva en Producto (Regla Crítica)
- Aplicar degradado oscuro arriba (que baje hasta arropar el título y el subtítulo) y degradado oscuro abajo detrás de la tarjeta flotante para alto contraste.
- **NUNCA oscurecer el producto:** colocar una capa duplicada (`fg-lit`) **por encima** de las viñetas oscuras con `filter: brightness(1.18) contrast(1.06) saturate(1.06)` y máscaras radiales suaves centradas sobre el producto, las manos y el brazo. Así brillan con nitidez mientras solo el fondo superior/inferior queda oscuro.

### 5. Tarjeta Flotante Inferior
- **Fondo:** crema cálido exacto **`#EFE8DE`** (usar `#FFFFFF` solo si el usuario pide tarjeta blanca explícitamente).
- **Color de texto:** marrón chocolate oscuro **`#3D2016`**.
- **Proporción:** compacta y **angosta** (`~780–790px` sobre `1080px`, ~72–73% del ancho), bordes redondeados (`22px`), sombra profunda para flotar con relieve.
- **Divisor interno:** siempre incluir una **línea divisoria horizontal** en el medio (`width: 84%`, `height: 1.5px`, `background: rgba(61, 32, 22, 0.36)`) entre la línea superior (precios o mensaje clave en `Georgia` bold `~40px`) y el subtítulo inferior (`Segoe UI` bold `~25.5px`, grande y claro en teléfono).
- **Alineación vertical:** `bottom: ~118px` (~8.2% arriba del borde inferior) para igualar el encuadre de Oreos Navideñas y evitar que los botones de enlace directo de anuncios tapen el texto.

### 6. Adaptación por Temporada
- Para **Navidad**: fondo cálido con luces bokeh/árbol y motas suaves de nieve desenfocadas (evitar símbolos vectoriales duros tipo emoji `❄`).
- Para **San Valentín / Día de las Madres / Otras fechas**: adaptar la ambientación de fondo si cambia (flores, tonos cálidos románticos, madera acogedora), conservando la jerarquía, tipografía, contraste, luz selectiva y paleta BARU (`#462722`, `#FFFFFF`, `#EFE8DE`, `#3D2016`) salvo que se pida otra paleta.

---

## Paso 4: Renderizado y Verificación Obligatoria

1. Copiar/adaptar [plantilla-ad-baru.html](./references/plantilla-ad-baru.html) en la carpeta temporal de trabajo o usar [render-ad.ps1](./scripts/render-ad.ps1).
2. Ajustar las posiciones `at X% Y%` de los `radial-gradient` en `.fg-lit` para que cubran exactamente el producto y las manos de la foto nueva.
3. **Inspeccionar SIEMPRE** el `.jpg` resultante con `read_file` antes de mostrarlo al usuario:
   - Verificar ortografía exacta en español (sin tildes faltantes).
   - Confirmar que no haya corte/línea horizontal detrás de la pastilla `BARU`.
   - Confirmar que título/subtítulo no tapen el producto y que la tarjeta inferior esté alineada arriba de la zona de botones.
   - Confirmar que el producto y las manos resalten con buena luz frente a los degradados.
4. Guardar como **copia nueva** (nunca sobrescribir versiones previas aprobadas ni el archivo original).

---

## Paso 5: Copy, Metricool y Meta Ads (cuando el usuario lo solicite)

- **Texto de post / Metricool:** respetando exactamente el texto elegido por el usuario + enlace oficial `https://wa.link/wsay3l` + 6-8 hashtags locales y del producto (`#Barquisimeto #Cabudare #DulcesBarquisimeto #RegalosBarquisimeto #BARUSweet` + temporada/producto).
- **3 Preguntas Automáticas Meta Ads:**
  - Preguntas cortas (< 80 caracteres) para que no se corten en móvil: (1) precio detal/mayor, (2) presentación/personalización/lotes, (3) tiempo de anticipación, abono 50% y delivery BCV en Barquisimeto/Cabudare.
  - Cada respuesta debe ser cálida, clara, usar **barras de chocolate** (sin *tabletas* ni *artesanales* en barras) y terminar con una micro-pregunta para continuar la venta.
