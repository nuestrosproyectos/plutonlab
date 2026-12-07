# Medidas · Variante 2 «Abre la caja» · 7-dic-2026

Medido con Chromium (Playwright) sirviendo la carpeta en local, móvil 390×844 (modo táctil) y ordenador 1440×900. Consola sin errores ni avisos en móvil, móvil con «reducir movimiento» y ordenador. Sin peticiones fallidas. Sin desbordamiento horizontal (390/390 y 1440/1440).

## Primera carga (móvil, hasta el evento `load` + lo que dispara justo después)

| Archivo | KB |
|---|---|
| index.html (CSS y JS dentro) | 62,6 |
| img/hero-calcetines.webp (LCP, precargado) | 83,9 |
| img/medallon.webp (logo y favicon) | 16,1 |
| Google Fonts CSS | 3,4 |
| Instrument Serif regular (woff2) | 20,5 |
| Instrument Serif cursiva (woff2) | 21,6 |
| Figtree (woff2) | 19,7 |
| img/card-calcetines.webp (lazy; Chrome la pide por anticipado) | 35,7 |
| img/card-camisetas.webp (lazy; ídem) | 22,7 |
| gsap.min.js 3.13 (CDN, cargado tras `load` cuando la escena está a una pantalla) | 70,7 |
| ScrollTrigger.min.js 3.13 (ídem) | 43,1 |
| **Total** | **400 KB · 11 archivos** |

- Primera pantalla estricta (HTML + hero + medallón + 3 fuentes + CSS de fuentes): **228 KB · 7 archivos**.
- Objetivo del brief (< 700 KB y < 20 peticiones): cumplido. Objetivo del encargo (primera pantalla < 1 MB): cumplido.
- Imágenes en `img/`: 9 WebP, ninguna > 86 KB (la mayor es el hero, 83,9 KB a 900 px). Total carpeta img: 308 KB.
- Se cargan más tarde, solo si hacen falta: card-tazas (37 KB), card-botellas (27 KB), card-hogar (3 KB), pack-taza (28 KB), calcetines-mascota (50 KB, solo al pulsar «¿Y si es para mi perro?»).

## Qué se ve sin scroll en móvil (390×844)
Barra de plazos (0–33 px) · H1 «Tu cara en unos calcetines» (114–154) · foto del calcetín con el móvil dibujado (247–567) · precio 12,95 € (581–620) · botón «Sube tu foto» (628–682) · «Recíbelo el … · Si llega mal, lo rehacemos» (741–785). Todo dentro de la pantalla.

## Comprobado a mano con el navegador
- Escena «Del móvil a la caja» fijada con GSAP: móvil → la foto vuela con estela → cae en la caja → tapa y lazo → la caja se abre y salen los calcetines → precio + botón. Confeti una sola vez por visita (sessionStorage). Con «reducir movimiento»: tres viñetas estáticas y GSAP no se descarga.
- Calculadora «¿Llega?»: Reyes → «llegue el martes 5 de enero, pide antes del sábado 2 de enero a las 12:00»; fecha pasada → «ya no llegamos»; fecha a 3 días → «solo con urgente»; chip «Última hora» rellena hoy + 3 días y baja a la calculadora.
- Ficha exprés: subir foto (miniatura, «Ya está. Así quedaría.», aviso si la foto es pequeña), talla, cantidad con descuento (3 pares → 33,02 €), nota de 80 caracteres con contador, casilla de permiso obligatoria, «Añadir al carrito» → aviso de maqueta.
- Formulario de empresas: 5 campos + casilla de privacidad → aviso de maqueta.
- 48 enlaces: 0 rotos, 0 a claude.ai, 22 a `#` (maqueta), anclas internas todas existen, externos solo WhatsApp y redes reales.
- Barra flotante inferior aparece al perder de vista el botón del hero y se esconde mientras la escena está fijada.

## Entrada «el regalo se abre» (añadida el 7-dic-2026, segunda ronda)

Escena de 2,4 s en la primera pantalla, solo CSS (keyframes por porcentajes) y 14 líneas de JS: el móvil dibujado lanza una foto que cae en la caja, la tapa baja, el lazo se anuda, la caja tiembla, la tapa salta con rebote y se va, estallido de 22 trozos de confeti dorado/rojo y los calcetines suben desde dentro de la caja hasta su sitio. Arranca cuando la foto del hero está descargada (o a los 2,5 s como tope). Confeti solo una vez por visita (`sessionStorage`); tocar la caja repite toda la escena con confeti. Con «reducir movimiento» se ve el estado final quieto (ninguna animación en la figura). Capturas: `entrada-1.png` … `entrada-4.png` (0,2 · 0,8 · 1,5 · 2,6 s) y `entrada.gif` (16 fotogramas, 390 px, 445 KB).

Medido con Chromium, móvil 390×844, red 4G lenta por CDP (150 ms, 1,6 Mbps bajada, 750 kbps subida) y CPU ×4, 3 cargas cada una:

| | Antes | Después |
|---|---|---|
| index.html | 62,6 KB | 71,9 KB (+9,3 KB de CSS/SVG en línea; sin imágenes ni librerías nuevas) |
| Archivos de la primera carga | 11 | 11 (sin cambios) |
| Primera pantalla estricta | 228 KB · 7 archivos | 237 KB · 7 archivos |
| LCP (mediana / rango) | 1,21 s (1,15–1,45 s), elemento: la foto | 0,76 s (0,76–1,00 s), elemento: párrafo bajo el titular |
| FCP (mediana) | 1,13 s | 0,76 s |
| Errores de consola | 0 | 0 (móvil, móvil con reducir movimiento y ordenador) |

- El LCP cambia de elemento porque la foto nace dentro de la caja al 25 % de su tamaño (solo `transform`, nunca opacidad 0) y Chrome toma como mayor elemento el párrafo; la foto se descarga y pinta en el mismo instante que antes.
- Titular, precio y botón «Sube tu foto» están a opacidad 1 antes de que arranque la escena (comprobado con la foto retrasada 1,5 s); las palabras del titular solo se desplazan 0,3 em durante 0,25 s.
- Posiciones de la primera pantalla en móvil sin cambios (titular 114–154, foto 247–567, precio 581–620, botón 628–682). Sin desbordamiento horizontal (390/390 y 1440/1440).
- `captura-movil-larga.png` es de la ronda anterior (su hero no incluye la caja); `captura-movil.png` y `captura-ordenador.png` sí son del estado final nuevo.

## Nota sobre la captura larga
`captura-movil-larga.png` (390×13133) es una captura de página entera: el tramo en blanco bajo «Del móvil a la caja» es el recorrido de scroll de la escena fijada (en el navegador la escena se queda quieta mientras se anima). Para esa captura se desactivó solo la animación de entrada de las tarjetas (`animation-timeline: view()`), que el capturador no sabe reproducir; en el navegador funciona.
