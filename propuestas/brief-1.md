# Variante 1 — Taller dorado («La máquina de sublimar»)

Brief para el constructor: UNA portada de muestra, un solo `index.html` autocontenido (CSS y JS dentro, imágenes optimizadas en `propuestas/1/img/`), móvil 390 px primero y ordenador 1440 px. Salida: `C:\Users\tradu\Documents\PlutonLab\propuestas\1\index.html`.

## Negocio
Plutón Lab (plutonlab.es): regalos personalizados impresos a todo color en su propio taller (calcetines con foto como estrella, camisetas, tazas, botellas, hogar). Hoy en Wix sin compra online; se rehace en Shopify. Acción nº1: subir la foto y añadir al carrito el calcetín. Datos reales: WhatsApp +34 672 856 915 (`https://wa.me/34672856915`, solo como ayuda). Precios actuales: calcetines 10 € · tazas 10–13 € · botellas 13 € · camiseta 17,50 € · llavero 8 € · cojín 28 €. Plazo visto en la web: 3–5 días bajo pedido. Envío gratis desde 35 € = dato del plan, **provisional**: ponerlo en el HTML con comentario `<!-- PROVISIONAL: confirmar con Juan -->`.

## Del perfil de sector
- Sin scroll en móvil: calcetín con caras + «Tu foto en unos calcetines» + precio + botón único «Sube tu foto» + línea de confianza real («Hecho en nuestro taller · Sale en 24–48 h» NO: aún no está confirmado el plazo; usar «Impreso en nuestro taller · Revisamos tu foto antes de imprimir») + barra fija de plazos arriba.
- Hueco a ocupar: «la tienda con cara y taller». Nadie en España enseña el taller ni tiene humor propio.
- Sello de confianza clave: fecha concreta, foto revisada por una persona, garantía legal («si llega mal, lo rehacemos»), aviso de no devolución en lenguaje humano.
- Vocabulario: «calcetines con tu cara», «sube tu foto», «mira cómo queda», «no se lo espera». Prohibido: sublimación (sin explicar), mockup, print on demand, «consultar precio», «premium», «líderes».
- NO puede ser IA: ninguna foto presentada como producto real, caras de clientes, reseñas, taller. En esta fase no se genera nada: solo fotos existentes.

## Estética: «Taller dorado»
Oscura cinematográfica y de oficio: negro profundo, dorado de marca como única luz, crema para leer. Es la web actual «pero increíble»: mismo logo, mismos colores, cero estructura heredada. Grano de película muy sutil (SVG turbulence, opacidad 0,05, estático en móvil) para que las fotos de producto no parezcan render limpio. Asimetría deliberada: titular a la izquierda, producto sangrando al borde derecho en ordenador.

## Paleta
| Hex | Uso | Marca |
|---|---|---|
| `#121212` | fondo | sí (real) |
| `#1E1E1E` | tarjetas, barra de plazos, pie | sí (real) |
| `#D4AF37` | botón principal, sobretítulos, líneas finas, números de paso | sí (real) |
| `#F5EBD8` | titulares y texto | sí (crema del logo) |
| `#E8622A` | SOLO el brillo de calor de la plancha durante la animación | nuevo |
Texto secundario `#ACACAC` (real). Botón dorado con texto `#121212`. Contraste mínimo 4,5:1 en todo texto.

## Tipografía
Display **Fraunces** (Google Fonts, pesos 600 y 400 cursiva; `opsz` alto en titulares) / cuerpo **Nunito** (400, 700). Titular `clamp(2.1rem, 7.5vw, 4.6rem)`, `text-wrap: balance`. Cursiva de Fraunces solo en 2–3 palabras («*tu* cara»). Cargar con `preconnect` + `display=swap`, máximo 4 archivos de fuente.

## Hero (interactivo ligero, sin retrasar nada)
- Tipo: foto de producto grande dentro de una tarjeta redondeada con hairline dorado, sobre negro (la foto tiene fondo crema; se asume el aspecto «tarjeta/polaroid», no se recorta).
- Archivo: `identidad/productos/calcetines/calcetines-pareja-animada.png` → exportar a `img/hero-calcetines.webp` 900 px ancho, ≤ 120 KB, `fetchpriority="high"`, `<link rel="preload">`. Es el LCP.
- Orden en móvil (390 px, todo visible en ~700 px de alto): barra de plazos (36 px) → cabecera (logo + «Sube tu foto» pequeño) → sobretítulo dorado «TU IDEA, HECHA REALIDAD» → H1 «Tu cara en unos calcetines» → tarjeta con la foto (≈ 300 px alto) → fila precio + CTA → línea de confianza.
- Titular: **«Tu cara en unos calcetines»**. Subtítulo: «Sube una foto del móvil. La imprimimos en nuestro taller y no se lo espera nadie.»
- Precio: «10 €» grande + «envío gratis desde 35 €» pequeño (provisional).
- CTA nº1: botón dorado **«Sube tu foto»** → abre `<input type="file" accept="image/*" capture>` (en móvil abre el carrete). Debajo microcopia: «Solo tú la ves. La revisa una persona antes de imprimir.»
- Dato de confianza junto al CTA: «Impreso en nuestro taller · Si llega mal, lo rehacemos».
- Barra fija superior: «Pide antes de las 12:00 y sale hoy · Último día para Reyes: 29 dic» (fondo `#1E1E1E`, texto crema, «12:00» y «29 dic» en dorado). Opcional: cuenta atrás hasta las 12:00 de hoy con JS de 10 líneas; si ya pasaron, «Pide hoy y sale mañana».
- Botón WhatsApp: discreto, abajo a la derecha, aparece tras el primer scroll, texto «¿Dudas con la foto?».

## Medios reales asignados (exportar todos a `img/` como WebP; nunca enlazar los originales de 9375 px)
| Sitio | Archivo original | Tamaño export |
|---|---|---|
| Logo cabecera y pie | `identidad/logo/logo-1-principal-oscuro-dorado-gato-luna.jpg` (recorte cuadrado de la zona gato+luna; sobre negro no hace falta transparencia) | 160 px, ≤ 15 KB |
| Hero | `identidad/productos/calcetines/calcetines-pareja-animada.png` | 900 px |
| Máquina, paso calcetín | la misma (reutilizar el archivo del hero: 0 peticiones extra) | — |
| Máquina, paso taza | `identidad/productos/tazas-botellas/taza-3d-love.jpg` | 700 px |
| Máquina, paso camiseta | `identidad/productos/camisetas/primer-plano-de-perro-1.webp` | 700 px |
| Tarjeta Calcetines | `identidad/productos/calcetines/calcetines-mascota.png` | 480 px |
| Tarjeta Tazas | `identidad/productos/tazas-botellas/funny-face-mug.jpg` | 480 px |
| Tarjeta Camisetas | `identidad/productos/camisetas/modo-relax-1.webp` | 480 px |
| Tarjeta Botellas | `identidad/productos/tazas-botellas/botella-acero-inox-tu-nombre.png` | 480 px |
| Tarjeta Hogar | `identidad/productos/hogar/llavero-personalizado-sublimacion.jpg` | 480 px |
| Pack «misma foto» | reutilizar hero + taza + camiseta | — |
Huecos para IA: **ninguno en esta fase**. Huecos reales pendientes (anotar en comentario HTML): foto real del calcetín impreso puesto en pies, vídeo de 4 s de la plancha, foto del embalaje. Aviso: `gato-lunar-1.webp` en realidad muestra la camiseta «Stay Wild Moon Child» (fotos cambiadas en Wix); no usar esa pareja nombre/archivo.

## Elemento estrella: Probador de cara + máquina de sublimar (una sola cosa)
El botón «Sube tu foto» del hero no es decorativo: carga la imagen con `FileReader` (todo en el navegador, no se sube a ningún sitio) y la pinta sobre las caras del calcetín del hero y sobre la taza y la camiseta de la máquina. Si no sube nada, la máquina usa una polaroid con texto «tu foto» y un marco dorado punteado.
- Capa de caras: `div.cara` absolutos sobre la imagen del hero, `border-radius: 50%`, `background-size: cover`, `background-position: center 30%`. Posiciones aproximadas (en % del ancho/alto de la imagen; afinar a ojo): calcetín izquierdo, caras del chico: (21.7, 21.7) (20.7, 40.9) (20.7, 58.5) (21.7, 77.6); caras de la chica: (31.8, 26.9) (30.5, 45.5) (29, 65.7). Calcetín derecho, chico: (59.5, 22.3) (61.6, 40.9) (62.6, 58.5) (53.3, 76.6); chica: (68.8, 25.9) (73.5, 45) (72, 64.7) (62, 80.7). Diámetro ≈ 11 % del ancho. Rotación ±6° alterna para que no parezcan pegatinas.
- Dos ranuras: «Tu foto» (sustituye las caras del chico) y «La suya» (opcional, sustituye las de la chica). Con una sola foto, solo cambian las del chico; queda bien.
- Taza (`taza-3d-love`): zona de impresión ≈ x 6–60 %, y 25–87 %; la foto del usuario en un rectángulo con `transform: perspective(600px) rotateY(-8deg)` y `mix-blend-mode: multiply` para conservar brillos. Camiseta (`primer-plano-de-perro`): zona ≈ x 22–78 %, y 14–85 %, `mix-blend-mode: multiply`, borde suavizado con `mask-image: radial-gradient`.
- Recorte: no hace falta recortar la cara de verdad; `object-position` centrado arriba funciona para selfies. Texto bajo el botón: «Vale una foto del móvil de frente y con luz».

## Momento wow, paso a paso (sección «Así lo hacemos», justo después del hero y los 3 pasos)
Sección pinned de 300 vh en móvil con GSAP ScrollTrigger `scrub: 0.6` (GSAP core + ScrollTrigger por CDN con versión fijada `gsap@3.13`, cargados con `defer` al final del body y solo inicializados cuando la sección está a 1 pantalla de distancia). Toda la escena se dibuja con CSS: nada de 3D ni canvas.
1. **0–15 %**: entra desde la izquierda la polaroid «tu foto» (o la foto subida), ligeramente girada −4°. Titular que se escribe por palabras: «Tu foto entra en la plancha».
2. **15–35 %**: la plancha (dos rectángulos `#1E1E1E` con hairline dorado, plato superior con `transform-origin` arriba) se cierra sobre la polaroid: `scaleY` del hueco a 0. Al cerrar, un `box-shadow` naranja `#E8622A` que pulsa dos veces (`@keyframes calor`, disparado al pasar el 30 %) y una fila de texto pequeño «180 °C · 45 s» en dorado (dato real del proceso de sublimación; si Juan usa otros valores, cambiar).
3. **35–55 %**: la plancha se abre; por debajo sale el calcetín (imagen del hero con las caras del usuario si las hay) con `translateY(60px)→0` y una rotación `rotateY(-18deg)→(12deg)` con `perspective(900px)` (da sensación de giro sin 3D real). Titular: «…y sale en el calcetín».
4. **55–75 %**: el calcetín se desplaza a la izquierda y entra la taza con la misma foto; **75–95 %**: la camiseta. Titular: «La misma foto, en taza y camiseta» + chip dorado «Pack con la misma foto → ahorra». 
5. **95–100 %**: los tres productos quedan en fila con sus precios (10 € · desde 10 € · 17,50 €) y un botón «Quiero el pack» (ancla a la sección packs).
Fallback: con `prefers-reduced-motion` o sin JS, la misma sección se muestra como tres tarjetas estáticas en columna (polaroid → plancha → calcetín/taza/camiseta) con el titular fijo. En ordenador la escena ocupa el 60 % derecho y el texto se queda fijo a la izquierda.

## Innovaciones/patrones del perfil
1. **Barra fija de plazos** (hora de corte + fecha límite de campaña), patrón de Super Socks/DivvyUp/Crown & Paw.
2. **Pasos 1-2-3 ilustrados** («Sube · Revisamos · Te llega») con iconos SVG de trazo propio, dorados, numerados en Fraunces grande.

## Integraciones (en la maqueta, simuladas; anotar cómo irá en Shopify)
- «Sube tu foto» → en Shopify será el campo de archivo nativo de la ficha (fase 1) o Teeinblue/Customily (fase 2). En la maqueta: hoja inferior (`<dialog>`) «Ficha exprés»: foto cargada en miniatura, talla (chips 35-38 / 39-42 / 43-46), cantidad con «2 pares −10 %, 3 pares −15 %», línea «Recíbelo el [fecha calculada: hoy + 1 día de taller + 2 de transporte, saltando domingos]» y botón «Añadir al carrito» que muestra un aviso «Maqueta: aquí se abrirá el carrito de Shopify». Encima del botón, el aviso legal en humano: «Es tuyo y único: no admite devolución. Si llega con un error nuestro, lo rehacemos gratis (3 años de garantía).»
- WhatsApp: `https://wa.me/34672856915?text=` con «Hola, Plutón Lab. Tengo una duda sobre la foto para unos calcetines.»
- Pagos: fila de iconos en el pie (Bizum, Visa, Mastercard, Apple Pay, Google Pay, PayPal) como SVG de línea propios, no logos descargados pesados.

## Tono de los textos
Cercano, con humor contenido y de taller: «lo imprimimos nosotros, aquí», «si tu cuñado se ríe, es que ha salido bien». Frases cortas, tuteo, verbos de acción. Nada de «sublimación» sin la coletilla «impreso a todo color, no se despega ni se agrieta».

## Secciones (orden)
1. Barra fija de plazos.
2. Cabecera: logo (gato+luna) + nombre «Plutón Lab» en Fraunces + botón pequeño «Sube tu foto». Menú solo en ordenador: Calcetines · Tazas · Camisetas · Hogar · Para regalar · Empresas.
3. Hero (arriba).
4. Cómo funciona en 3 pasos (una fila horizontal en móvil, con scroll-snap).
5. **Así lo hacemos** (máquina + probador).
6. Qué quieres personalizar: 5 tarjetas con foto, precio «desde» y botón «Crear» (Calcetines 10 € · Tazas desde 10 € · Camisetas 17,50 € · Botellas 13 € · Hogar desde 8 €). Hover: zoom 1.04 en 500 ms.
7. Pack «misma foto, tres regalos»: calcetín + taza + camiseta con una tarjeta grande y el ahorro en dorado (cifra pendiente: usar «ahorra X €» con comentario PROVISIONAL).
8. Para quién: chips «Para él · Para ella · Papá · Mamá · Abuelos · Parejas · Mascotas · Despedidas y empresas · Última hora». Sin páginas detrás en la maqueta: anclas muertas con `href="#"` y `aria-disabled`.
9. El taller: bloque de texto + hueco marcado para el vídeo de 4 s (poster negro con el logo, `preload="none"`); comentario `<!-- VÍDEO REAL PENDIENTE: productor de medios -->`. Nada inventado.
10. Qué foto necesito (bien/mal en dos columnas, texto) + 4 preguntas frecuentes en `<details>` (foto, plazos, devoluciones, tallas).
11. Opiniones: una sola línea honesta «Las primeras opiniones de clientes llegan en enero» con el logo de Judge.me en texto. Sin estrellas.
12. Cierre: «¿Lo hacemos?» + botón «Sube tu foto» grande + WhatsApp como ayuda.
13. Pie: aviso de independencia de marcas («Solo imprimimos tus fotos y nuestros diseños; nada de personajes ni marcas»), legales (enlaces `#`), pagos, redes, «Productos personalizados sin derecho de desistimiento (art. 103.c); garantía legal de 3 años».
14. Barra flotante inferior en móvil con «Sube tu foto · 10 €» que aparece SOLO cuando el botón del hero sale de pantalla (IntersectionObserver).

## Microinteracciones
- Titular del hero: revelado por palabras con `transition-delay` escalonado en CSS (sin GSAP, para no esperar).
- Botón dorado: `transform: translateY(-2px)` + brillo que recorre (`background-position` animado) al hover; magnético ±6 px solo con `pointer: fine`.
- Barra de plazos: el «29 dic» parpadea UNA vez al cargar (no en bucle).
- Tarjetas: reveal con `animation-timeline: view()` dentro de `@supports`, estado final visible como fallback.
- Chips de talla: `scale(0.96)` al pulsar, 120 ms.
- Scroll suave Lenis NO: en móvil no aporta y pesa; nativo.

## Rendimiento (obligatorio)
Presupuesto primera carga: HTML+CSS inline < 60 KB, hero 120 KB, logo 15 KB, fuentes ≤ 4 archivos (~120 KB), GSAP+ScrollTrigger diferidos (~70 KB) tras `load`. Total objetivo < 900 KB y < 25 peticiones. Imágenes bajo el pliegue con `loading="lazy"` y `decoding="async"`, `width`/`height` fijados. `html, body { overflow-x: clip }`. Verificar con `scripts/verificar-web.py` en 390 px y 1440 px antes de entregar.

## Prohibido en esta variante
- Fondo claro, paletas pastel, estrellas/planetas/órbitas (son de la 3), caja con lazo y confeti (son de la 2).
- Carrusel en el hero, pop-ups, contador que se reinicia, estrellas sin número, «Consultar WhatsApp», «premium», «sublimación» sin explicar.
- Librerías 3D, Three.js, canvas de partículas, vídeo de fondo sin poster.
- Cualquier archivo de `_NO-USAR-marcas-ajenas` o `_REVISAR-posible-marca`, cualquier foto con personas de `portada/galeria/`.
- Reseñas, cifras de ventas, «+500 clientes», logos de prensa.
