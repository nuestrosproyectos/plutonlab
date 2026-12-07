# Auditoría de plutonlab.es — 7 de diciembre de 2026

Revisada en Chrome (como un cliente) y midiendo lo que descarga. Hecha en Wix.

## Lo que vende
Regalos personalizados por sublimación: camisetas (desde 17,50 €), tazas y botellas (desde 13 €),
calcetines, hogar (cojines, puzzles, relojes, llaveros, cajas). Diseños propios o con la foto/frase del
cliente. 112 productos en el mapa del sitio. Atención por WhatsApp (+34 672 856 915).
Redes: Instagram, TikTok, YouTube y Facebook @plutonlab.es.

## 🔴 Fallos que impiden vender (arreglar YA, antes que nada)

| # | Fallo | Prueba | Efecto |
|---|---|---|---|
| 1 | **Las fichas de producto dan error 404** | Los 12 calcetines, las camisetas probadas (gato-lunar, modo-relax, love-gamer-neón, rock-neón) y 60 de 60 fichas del mapa del sitio (`/product-page/...`) devuelven «Página no encontrada» | Quien pulsa un producto no puede comprarlo. Google tiene 112 enlaces muertos |
| 2 | **No se ven los precios** en las tiendas por categoría | El precio está en el código (17,50 €, 13 €, 10 €) pero no aparece en pantalla | La gente no compra lo que no sabe cuánto cuesta |
| 3 | **«Consultar WhatsApp» tapa las fotos** de las camisetas | Captura de /camisetas | Convierte cada venta en una conversación manual; no escala |
| 4 | **«Pago seguro: te explicamos las opciones de pago antes de confirmar»** | Portada | Suena a que no se puede pagar online: resta confianza |
| 5 | **No hay enlaces legales** (aviso legal, privacidad, cookies, envíos, devoluciones) en el pie | Pie de la portada | Obligatorio por ley (LSSI) en una tienda; resta confianza |
| 6 | Graba sesiones de visitantes (Visitor Analytics) y no he visto aviso de cookies | Peticiones a visitor-analytics.io y session-replays.io | Riesgo con la protección de datos (RGPD) |

## 🟠 Velocidad de carga (portada, medida en Chrome)

| Dato | Plutonlab | Lo razonable para una tienda |
|---|---|---|
| Código de la página (HTML) | **2,3 MB** (camisetas 3,6 MB, tazas 3,7 MB) | < 150 KB |
| Peso total descargado | **≈ 8,2 MB** | < 2 MB |
| Peticiones | **207** (156 son programas) | < 70 |
| Programas (JavaScript) | **3,6 MB** | < 500 KB |
| Elemento principal visible (LCP) | 2,4 s en ordenador con fibra y caché | < 2,5 s **en móvil 4G** |
| Fotos | 175 KB (bien optimizadas, ya en WebP) | — |

En móvil con 4G será bastante peor (estimación: 5-8 s). La medición oficial de Google (PageSpeed) estaba
sin cupo hoy; queda pendiente repetirla.

**De dónde sale el peso:** no son las fotos. Es el propio Wix (≈150 archivos de su plataforma), más
añadidos que se pueden quitar:
- Librerías de animación de Wix (wix-motion, interact): ≈ 360 KB. Además dejan títulos en gris apagado
  («Tu idea, nuestra tinta», «Ideas para inspirarte») hasta que haces scroll.
- Visitor Analytics + grabación de sesiones + Sentry.
- Páginas de categoría enormes porque cargan todos los productos con todas sus variantes de golpe.

**Qué se puede hacer en Wix (techo bajo):** quitar Visitor Analytics, quitar animaciones de entrada,
paginar categorías a 12 productos, quitar secciones vacías. Ganancia estimada: 20-30 %.
**Techo real:** con Wix nunca bajará de ~1,5-2 MB de programas. Una tienda en Shopify con un tema rápido
o una web propia rápida carga 3-5 veces más rápido.

## 🟡 Google y anuncios

- Sin descripción para Google (meta description), sin imagen para compartir (og:image), sin datos de
  producto estructurados (precio, valoración, disponibilidad) → no sale bonita en Google ni en WhatsApp.
- **Sin píxel de Meta, sin píxel de TikTok, sin Google Analytics/Ads.** Imposible hacer anuncios que
  aprendan de las ventas ni medir qué red vende.
- Icono de pestaña: el genérico de Wix.
- 112 URLs rotas en el mapa del sitio.

## 🟡 Confianza y conversión

- Estrellas ★★★★★ grises en las tarjetas sin ninguna opinión detrás.
- Reseñas genéricas («Laura M.») sin enlace a Google ni Trustpilot: no se pueden comprobar.
- No dice plazo de entrega, precio de envío ni envío gratis desde X € (solo «confirmamos el plazo»).
- No hay configurador «sube tu foto y mira cómo queda» — es justo lo que más vende en este sector.
- Productos con marcas ajenas (One Piece, Mickey, Grinch, Flork): **riesgo legal de marca y derechos
  de autor**. Retirar o sustituir por diseños propios.

## ✅ Lo que está bien
- Gancho claro: «Crea regalos únicos con tus fotos y frases».
- Fotos de producto bonitas y ligeras; catálogo amplio y con colecciones de Navidad.
- Formulario de **pedidos al por mayor** en calcetines (buena puerta a empresas, despedidas, equipos).
- WhatsApp visible siempre. Presencia en 4 redes.
- Estética oscura y dorada con personalidad.
