# Medidas · Variante 1 «Taller dorado» · 7-12-2026

## Revisión «La plancha» (wow de entrada en la primera pantalla) · 7-12-2026, 15:10

Qué cambia: el calcetín del hero arranca «sin imprimir» (misma foto con filtro gris muy claro, nunca opacidad 0) y una línea de calor dorada baja estampando la foto a color (clip-path sobre una segunda capa con la misma imagen, 0 peticiones extra); destello dorado, aro de luz en la tarjeta y tres volutas de vapor al terminar; después la tarjeta se inclina ±4° siguiendo al dedo o al ratón. Se repite al tocar la foto. Solo CSS + 12 líneas de JS; sin librerías ni imágenes nuevas. Titular, precio y botón «Sube tu foto» ya no tienen fundido de opacidad (solo un desplazamiento de 0,26–0,28 s). Con «reducir movimiento» se ve el estado final quieto (comprobado: 0 animaciones, filtro y clip en `none`).

| Medida (móvil 390×844) | Antes | Después |
|---|---|---|
| `index.html` | 71,0 KB | 74,1 KB |
| Primera carga completa (hasta `load` + 1,5 s) | 555 KB · 15 archivos | 558 KB · 15 archivos |
| Primera pantalla (HTML + fuentes + hero + logo) | 283 KB | 286 KB |
| **LCP** con 4G lenta (150 ms, 1,6 Mbps / 750 kbps) y CPU ×4, dos tiradas | **2,62 s · 2,34 s** (la tarjeta entraba con fundido desde opacidad 0 y Chrome no contaba la imagen hasta verla) | **1,30 s · 1,21 s** (`img.lienzo`, 106 801 px²) |
| Duración de la animación de entrada (tiempo real, hasta `listo`) | — | 2,33–2,38 s (≤ 2,5 s) |
| Errores de consola / peticiones fallidas | 0 | 0 |
| Desbordamiento horizontal 390 / 1440 px | no | no |

Capturas de la entrada (móvil, animaciones congeladas en el instante exacto con la Web Animations API, contado desde que la foto está pintada): `entrada-1.png` 0,2 s (calcetín pálido, la línea aún arriba) · `entrada-2.png` 0,8 s (línea a un tercio, color encima, gris debajo) · `entrada-3.png` 1,5 s (línea al borde inferior) · `entrada-4.png` 2,6 s (estado final). `entrada.gif`: 15 fotogramas a 390 px, 1,0 MB. `captura-movil.png` y `captura-ordenador.png` rehechas con el estado final; en ordenador se comprobó que la inclinación responde al ratón (`rotateX(1.6deg) rotateY(2.4deg)`) y se recoloca al salir; en móvil, al dedo (`rotateX(2.4deg) rotateY(3.2deg)`) y al tocar la foto vuelve a estampar.

Medido con Chromium (Playwright 1.63) en móvil 390×844 (iPhone, DPR 2), servidor local, hasta el evento `load` + 1,5 s.

## Primera carga (móvil)

| Tipo | Archivo | Peso |
|---|---|---|
| image | `hero-calcetines.webp` | 83.9 KB |
| document | `index.html` | 71.0 KB (74.1 KB tras «La plancha») |
| image | `logo.webp` | 8.4 KB |
| stylesheet | `https://fonts.googleapis.com/css2?family=Fraunces:ital,opsz,wght@0,9..144,600;1,9..144,400` | 6.4 KB |
| image | `taza.webp` | 44.3 KB |
| image | `camiseta.webp` | 40.5 KB |
| image | `t-calcetines.webp` | 24.1 KB |
| image | `t-camisetas.webp` | 23.8 KB |
| image | `t-tazas.webp` | 12.8 KB |
| image | `t-hogar.webp` | 11.8 KB |
| font | `https://fonts.gstatic.com/s/nunito/v32/XRXV3I6Li01BKofINeaBTMnFcQ.woff2` | 38.2 KB |
| font | `https://fonts.gstatic.com/s/fraunces/v38/6NUu8FyLNQOQZAnv9bYEvDiIdE9Ea92uemAk_WBq8U_9v0c2W` | 34.4 KB |
| font | `https://fonts.gstatic.com/s/fraunces/v38/6NUs8FyLNQOQZAnv9ZwNjucMHVn85Ni7emAe9lKqZTnbB-gzT` | 41.2 KB |
| script | `https://cdn.jsdelivr.net/npm/gsap@3.13.0/dist/gsap.min.js` | 70.7 KB |
| script | `https://cdn.jsdelivr.net/npm/gsap@3.13.0/dist/ScrollTrigger.min.js` | 43.1 KB |

- **Total primera carga: 555 KB en 15 archivos** (objetivo del brief: < 900 KB y < 25 peticiones).
- **Primera pantalla** (HTML + CSS de Google Fonts + 3 fuentes + hero + logo): **283 KB** (< 1 MB pedido).
- GSAP + ScrollTrigger (CDN jsdelivr, versión fijada 3.13.0): 114 KB, se cargan **después de `load`** y solo cuando la sección «Así lo hacemos» está a una pantalla de distancia; con «reducir movimiento» no se cargan nunca.
- `index.html` autocontenido: 71 KB (CSS y JS dentro).
- Fuentes: 3 archivos woff2 (Fraunces 600, Fraunces cursiva 400, Nunito variable 400/700), subconjunto latin.

## Imágenes en `img/` (todas WebP, de `identidad/productos/` y `identidad/logo/`)

| Archivo | Origen | Tamaño |
|---|---|---|
| camiseta.webp | | 40 KB |
| hero-calcetines.webp | | 84 KB |
| logo.webp | | 8 KB |
| t-calcetines.webp | | 24 KB |
| t-camisetas.webp | | 24 KB |
| t-hogar.webp | | 12 KB |
| t-tazas.webp | | 13 KB |
| taza.webp | | 44 KB |

Ninguna supera 200 KB. Las de bajo el pliegue llevan `loading="lazy"`.

## Comprobaciones hechas en navegador real

- 0 errores de consola, 0 errores JS, 0 peticiones fallidas (móvil, móvil con «reducir movimiento» y escritorio 1440×900).
- Sin desbordamiento horizontal en 390 ni en 1440 px.
- Primera pantalla móvil sin scroll: barra de plazos, titular «Tu cara en unos calcetines», foto del producto, precio, botón «Sube tu foto» y línea de confianza (comprobado por posición de cada elemento). La barra de plazos cabe en una línea en sus dos variantes (antes y después de las 12:00).
- Probador de cara: al subir una foto se pintan las caras del chico en el calcetín (hero y máquina), la taza y la camiseta; la segunda ranura cambia las de la chica; una foto de 300 px dispara el aviso de «foto pequeña».
- Ficha exprés: talla, cantidad con descuento (3 pares → 33,02 €), fecha de entrega calculada, casilla de permiso obligatoria y aviso «Maqueta: aquí se abrirá el carrito de Shopify».
- Máquina de sublimar: GSAP se carga diferido, la sección se fija (pin) y se recorre con el scroll; capturas a 8/30/50/70/100 % revisadas a ojo. Con «reducir movimiento» se muestra la versión estática de tres tarjetas.
- Barra flotante «Sube tu foto · 12,95 €» y botón de WhatsApp aparecen tras el primer scroll.
- Formulario de empresas: valida contacto y privacidad y muestra el aviso de maqueta.
- Enlaces: todos son anclas internas existentes, `#` (maqueta, con `aria-disabled`), `wa.me/34672856915` o redes reales. Sin enlaces a claude.ai.

## Capturas

- `captura-movil.png` 390×844, primera pantalla.
- `captura-movil-larga.png` página entera en móvil, tomada con «reducir movimiento» activado (así se ve la versión estática de la máquina; con la animación fijada por scroll una captura entera no tiene sentido).
- `captura-movil-maquina.png` extra: final de la escena animada en móvil con una foto de prueba cargada.
- `captura-ordenador.png` 1440×900, primera pantalla.

## Pendiente de Juan (marcado en el HTML con comentarios PROVISIONAL / PENDIENTE / CONFIRMAR)

Precio del calcetín (12,95 € frente a los 10 € de la web actual), hora de corte 12:00 y «sale hoy», fecha límite de Reyes (29 dic), envío gratis desde 35 € y coste por debajo, precio y ahorro del pack, temperatura y tiempo de la plancha, tallas, plazo de borrado de fotos, ciudad/NIF/email del pie, métodos de pago activos. Medios: foto real de un calcetín impreso puesto en pies (la actual parece de banco/IA), vídeo de 4 s de la plancha, foto del embalaje.
