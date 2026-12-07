# Medidas · Variante 3 «Órbita» · 7-dic-2026

Medido con Chromium (Playwright) sirviendo la carpeta en local, móvil 390×844 (2x) y ordenador 1440×900. Consola: 0 errores, 0 avisos. Desbordamiento horizontal: ninguno (scrollWidth = clientWidth en los dos tamaños).

## Primera pantalla (lo que hace falta para pintar el hero)
| Archivo | KB |
|---|---|
| index.html (CSS y JS dentro) | 65 |
| fonts/bricolage-800.woff2 | 38 |
| fonts/manrope-400-600.woff2 | 24 |
| img/hero-planeta.webp (LCP, preload) | 57 |
| img/luna-mascota.webp | 16 |
| img/taza.webp | 20 |
| img/luna-planeta.webp | 7 |
| img/logo.webp | 12 |
| **Total primera pantalla** | **8 archivos · 239 KB** |

## Primera carga completa en móvil (todo lo que el navegador pidió hasta 1,5 s después de `load`)
15 archivos · 486 KB. Incluye las imágenes de más abajo que Chrome precarga (perro, gato, botella, camiseta, calcetines: 134 KB) y GSAP + ScrollTrigger por CDN (114 KB), que se piden después de `load` y solo cuando la sección «Universo Plutón» está a una pantalla. Sin GSAP ni imágenes diferidas: 9 archivos · 239 KB. Objetivo del brief (< 800 KB y < 25 peticiones): cumplido.

Imágenes exportadas en `img/` (12 archivos, 341 KB en total; la mayor, mascota-grande.webp, 73 KB). Ninguna supera 200 KB. Todas salen de `identidad/productos/` e `identidad/logo/` reducidas con Pillow; calcetines-planetarios.png (9375 px) se recortó y redujo a 300 px.

## Primera pantalla móvil (390×844, sin scroll)
Barra de plazos 0–30 px · H1 127–202 · planeta calcetín 337–547 · precio 624–656 · botón «Sube tu foto» 665–721 · línea de confianza 758–778. Todo dentro de los 844 px.

## Comprobado en navegador
- «Sube tu foto» abre la ficha exprés; al elegir un archivo aparece «Foto lista. Ya tienes planeta.», la foto pasa al centro del universo y al medallón del pack; fecha «Recíbelo el viernes, 11 de diciembre» calculada (hoy + corte 12:00 + 1 día taller + 2 transporte, sin domingos).
- Constructor «Monta tu pack»: 1, 2 y 3 productos suman bien, el ahorro sube con contador, aviso de envío gratis con los tres, «Quiero este pack» abre la ficha con el pack.
- Buscador por destinatario y presupuesto filtra las 6 tarjetas (View Transitions si el navegador las tiene) y muestra el aviso de «no hay nada» cuando toca.
- Universo Plutón: GSAP se carga diferido, la escena de 320 vh se anima con el scroll; con «prefers-reduced-motion» no se carga GSAP y queda la versión estática (foto en el centro, tres productos con etiqueta y precio).
- 25 enlaces, 0 anclas rotas, 0 enlaces a claude.ai. WhatsApp real (+34 672 856 915) con mensaje precargado.
- La captura larga del móvil se hizo con «reducir movimiento» activado para que la sección fijada del universo salga completa y no como un hueco de 320 vh.
- La prueba se hizo después de las 12:00, por eso la barra muestra «Pide hoy y sale mañana».

## Entrada «llegada al planeta» (añadida el 7-dic-2026, solo primera pantalla)
Versión anterior guardada en `version-anterior.html`. Secuencia de 2,5 s solo con CSS (y 9 líneas de JS para repetirla al tocar el planeta y para el paralaje): 0–1,4 s salto a la velocidad de la luz (22 rayas que se estiran desde el planeta y frenan + las estrellas de fondo bajan de escala 2,8 a 1) · 0,15–1,5 s el planeta llega de lejos (escala 0,1 y desenfoque 10 px → tamaño real, nunca opacidad 0) · 1,15–2,0 s el anillo se dibuja (elipse SVG con `stroke-dashoffset`) · 1,3–2,4 s las tres lunas salen disparadas a su órbita con estela coral · 2,05–2,6 s destello. Después el planeta sigue al ratón (±16 px) o al dedo (vuelve al centro al soltar). Con «reducir movimiento»: estado final quieto, sin rayas ni destello, 0 animaciones.

| Medida | Antes | Después |
|---|---|---|
| index.html | 65 KB (66 560 B) | 71 KB (72 690 B): +6 KB de CSS/HTML, sin imágenes ni librerías nuevas |
| Archivos de la primera pantalla | 8 · 239 KB | 8 · 245 KB (los mismos) |
| LCP móvil, 4G lenta (150 ms, 1,6 Mbps / 750 kbps) + CPU ×4, 3 cargas | 1,65 · 1,66 · 1,68 s (imagen del planeta) | 0,70 · 0,94 · 0,98 s (subtítulo) |
| Titular, precio y botón a los 0 ms | letras del H1 a opacidad 0 hasta 0,1–0,94 s | todo a opacidad 1 desde el primer pintado; las letras solo se desplazan 0,3 em y se asientan antes de 0,3 s (0 letras en movimiento a los 300 ms) |
| Consola móvil + ordenador | 0 errores | 0 errores, 0 avisos |
| Desbordamiento horizontal | ninguno | ninguno (390 y 1440) |

Nota sobre el LCP: Chrome mide el tamaño del planeta en su primer pintado (escala 0,1), por eso el elemento LCP pasa a ser el subtítulo; la imagen está visible desde el primer fotograma. Capturas de la entrada a 0,2 · 0,8 · 1,5 · 2,6 s en `entrada-1.png`…`entrada-4.png` y `entrada.gif` (15 fotogramas, 390 px, 854 KB), obtenidas fijando el tiempo de todas las animaciones CSS con `document.getAnimations()` (fotogramas exactos, no capturas al vuelo). Comprobado además: la repetición al tocar el planeta reinicia la entrada; el paralaje mueve `--px/--py` con el dedo y vuelve a 0 al soltar.

## Provisional / pendiente de Juan (marcado con comentarios HTML en el código)
Precio 12,95 €, envío gratis desde 35 €, hora de corte 12:00, «29 dic» para Reyes, descuento del pack (−10 % con 2, −12 % con 3: cifras de ejemplo), descuentos por cantidad, tallas, plazo de borrado de fotos, métodos de pago activos, titular y NIF del pie. La foto de los calcetines con caras (`calcetines-pareja-animada.png`) parece de IA o de banco: sustituir por una foto real antes de publicar.
