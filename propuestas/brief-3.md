# Variante 3 — Órbita («Universo Plutón»)

Brief para el constructor: UNA portada de muestra, un solo `index.html` autocontenido (CSS y JS dentro, imágenes optimizadas en `propuestas/3/img/`), móvil 390 px primero y ordenador 1440 px. Salida: `C:\Users\tradu\Documents\PlutonLab\propuestas\3\index.html`.

## Negocio
Plutón Lab (plutonlab.es): regalos personalizados impresos a todo color en su propio taller (calcetines con foto como estrella, camisetas, tazas, botellas, hogar). Hoy en Wix sin compra online; se rehace en Shopify. Acción nº1: subir la foto y añadir al carrito el calcetín; nº2: pack con la misma foto. Datos reales: WhatsApp +34 672 856 915 (solo ayuda). Precios actuales: calcetines 10 € · tazas 10–13 € · botellas 13 € · camiseta 17,50 € · llavero 8 € · cojín 28 €. Envío gratis desde 35 € = provisional (`<!-- PROVISIONAL -->`).

## Del perfil de sector
- Sin scroll en móvil: calcetín con caras + «Tu foto en unos calcetines» + precio + «Sube tu foto» + barra fija de plazos. El universo es el fondo; nunca retrasa el texto ni el botón.
- Hueco: marca con personalidad y humor frente a imprentas sin alma; packs con la misma foto para subir el ticket de 10 € a más de 35 €.
- Sello de confianza: fecha concreta, foto revisada por una persona, garantía legal, no desistimiento explicado.
- Vocabulario: «regalo friki/divertido», «con la cara de tu perro», «pack regalo», «se va a partir de risa».
- NO puede ser IA: fotos de producto reales, caras, reseñas, taller. Esta fase: solo fotos existentes; el universo se dibuja con código, no se genera.

## Estética: «Órbita»
Atrevida y tecnológica pero cálida: azul noche profundo con estrellas dibujadas en CSS, planetas de colores sacados del calcetín «planetarios» real (coral, azul eléctrico, amarillo), titulares gordos y juguetones. El dorado de la marca evoluciona a amarillo estrella; el logo del gato se funde sobre el azul con `mix-blend-mode: screen` (su fondo negro desaparece). Es atrevida dentro de lo que tolera el sector: el centro del universo sigue siendo un calcetín con una cara y un precio, no un videojuego.

## Paleta
| Hex | Uso | Marca |
|---|---|---|
| `#0E1430` | fondo (azul noche del calcetín planetarios) | evolución del negro |
| `#2BA3F0` | azul eléctrico: enlaces, anillo del planeta, chips activos | del producto real |
| `#FF6B4A` | coral: botón principal, barra de plazos | del producto real |
| `#FFC844` | amarillo estrella: sobretítulos, estrellas, precios | evolución del dorado `#D4AF37` |
| `#FFF4E0` | crema: texto | del logo |
Dorado real `#D4AF37` solo en el logo y en el anillo exterior del medallón. Botón coral con texto `#0E1430`. Contraste ≥ 4,5:1 en todo texto.

## Tipografía
Display **Bricolage Grotesque** (800, `opsz` grande; 96 px en ordenador, `clamp(2.4rem, 9vw, 5.6rem)` fluido) / cuerpo **Manrope** (400, 600). El H1 con `letter-spacing: -0.02em` y una palabra en coral. Máximo 3 archivos de fuente.

## Hero (interactivo ligero: planeta + órbita en CSS)
- Archivo: `identidad/productos/calcetines/calcetines-pareja-animada.png` → `img/hero-planeta.webp`: recorte cuadrado centrado en el calcetín izquierdo (zona ≈ x 10–45 %, y 8–60 % del original), 800 px, ≤ 110 KB, mostrado en círculo (`border-radius: 50%`, ≈ 260 px en móvil) con un anillo elíptico CSS (`border: 3px solid #2BA3F0`, `transform: rotateX(72deg)`) que pasa por delante en la mitad inferior (dos medios anillos con `clip-path` y `z-index`). Resultado: «el planeta calcetín». Es el LCP; `preload` + `fetchpriority="high"`.
- Alrededor, 3 lunas pequeñas (72 px, círculos): `calcetines-mascota.png` (recorte del gato), `taza-3d-love.jpg` (recorte del LOVE) y `calcetines-planetarios.png` (recorte de un planeta). Giran despacio en CSS (`@keyframes orbita 40s linear infinite` en el contenedor y contra-rotación en cada luna para que no se ladeen). En `prefers-reduced-motion`, quietas.
- Fondo: dos capas de estrellas hechas con `box-shadow` múltiple en un `::before` de 1 px (≈ 120 y 60 estrellas), la capa lejana con `translateY` lento al hacer scroll (`animation-timeline: scroll()` dentro de `@supports`; sin soporte, estáticas). Cero imágenes, cero canvas.
- Orden móvil: barra de plazos → cabecera (logo con `screen` + «Plutón Lab» + «Sube tu foto» pequeño) → sobretítulo amarillo «TU IDEA, HECHA REALIDAD» → H1 → planeta con lunas (≈ 320 px) → precio + CTA → confianza. Todo cabe en 700 px de alto.
- Titular: **«Tu cara en unos calcetines»** («calcetines» en coral). Sub: «Sube una foto del móvil. La imprimimos en nuestro taller y le damos la vuelta a su día.»
- Precio: «10 €» en amarillo + «envío gratis desde 35 €» (provisional).
- CTA nº1: **«Sube tu foto»** coral, ancho completo en móvil → `<input type="file">` + hoja «Ficha exprés». Microcopia: «Del carrete vale. La revisa una persona antes de imprimir.»
- Dato de confianza junto al CTA: «Impreso en nuestro taller · Si llega mal, lo rehacemos».
- Barra fija superior: coral `#FF6B4A`, texto azul noche: «Pide antes de las 12:00 y sale hoy · Último día para Reyes: 29 dic».

## Medios reales asignados (exportar a `img/` como WebP)
| Sitio | Archivo original | Export |
|---|---|---|
| Logo cabecera/pie | `identidad/logo/logo-1-principal-oscuro-dorado-gato-luna.jpg` con `mix-blend-mode: screen` sobre el azul (el negro del JPG se funde) | 200 px |
| Planeta del hero | `identidad/productos/calcetines/calcetines-pareja-animada.png` (recorte circular) | 800 px |
| Luna 1 / planeta Mascotas | `identidad/productos/calcetines/calcetines-mascota.png` | 300 px (recorte) |
| Luna 2 / planeta Tazas | `identidad/productos/tazas-botellas/taza-3d-love.jpg` | 300 px |
| Luna 3 / decorativo | `identidad/productos/calcetines/calcetines-planetarios.png` (original de 9375 px: reducir SÍ o SÍ) | 300 px |
| Planeta Camisetas | `identidad/productos/camisetas/modo-relax-1.webp` | 420 px |
| Planeta Botellas | `identidad/productos/tazas-botellas/botella-acero-inox-musical.jpg` | 420 px |
| Planeta Hogar | `identidad/productos/hogar/reloj-pared-sublimable.jpg` (pareja de espaldas, no identificable) | 420 px |
| Planeta Calcetines (tarjeta) | `identidad/productos/calcetines/calcetines-pop-art-psicodelicos.png` | 420 px |
| Constructor de pack | planeta hero (caché) + `taza-3d-love.jpg` + `primer-plano-de-perro-1.webp` | 420 px |
Huecos para IA: **ninguno en esta fase**. Más adelante (productor de medios, con presupuesto): textura del planeta Plutón e ilustración del gato astronauta; nunca producto ni caras. Pendiente real: calcetín impreso puesto en pies.

## Elemento estrella: «Monta tu pack» en órbita (constructor misma foto, tres regalos)
Sección pinned donde el planeta central es la foto del usuario (si la subió; si no, el medallón del gato con «tu foto» punteado) y alrededor orbitan tres productos tocables: calcetín (10 €), taza (desde 10 €), camiseta (17,50 €). Al tocar uno, se «acopla» al centro (animación `translate` hacia el planeta + `scale`), se ilumina en coral y en la barra inferior se suma: «Calcetín + Taza = 20 € · Pack: [precio pack PROVISIONAL] · Ahorras X €». Con los tres: «Pack completo: la misma foto en tres regalos» + «Envío gratis» si supera los 35 € (provisional). Botón «Quiero este pack» → ficha exprés con los productos elegidos. Toda la lógica en 40 líneas de JS; precios en un objeto al principio del script con comentario `PROVISIONAL`. Esto es la acción nº2 del perfil hecha jugable, y enseña el ahorro sin discursos.

## Momento wow, paso a paso (sección «Universo Plutón», tras los 3 pasos)
Escena pinned de 320 vh en móvil con GSAP ScrollTrigger `scrub: 0.6` (gsap@3.13 + ScrollTrigger por CDN, `defer`, inicializados a una pantalla de distancia). Todo transform/opacity.
1. **0–15 %**: el cielo se oscurece un punto (`#0E1430 → #090D22` por `background-color` en un overlay con `opacity`) y las dos capas de estrellas se separan (parallax: lejana `translateY(-20px)`, cercana `translateY(-60px)`). Aparece Plutón en el centro: círculo de 140 px con degradado radial crema→coral→azul noche y un «corazón» claro (el real de Plutón) en `radial-gradient`. Titular por palabras: «En Plutón Lab todo gira alrededor de tu foto».
2. **15–35 %**: Plutón se convierte en la foto del usuario (crossfade; sin foto, el medallón del gato con el punteado «tu foto»). Los planetas-producto entran desde fuera de pantalla en espiral (cada uno con `rotate` del contenedor + `translateX` de radio decreciente).
3. **35–60 %**: el primer planeta (calcetín) se acerca: `scale 0.4→1.15`, pasa por delante con una sombra proyectada en Plutón, y a su lado aparece la etiqueta «Calcetines con tu cara · 10 €». Luego vuelve a su órbita.
4. **60–80 %**: lo mismo con la taza («Taza con tu foto · desde 10 €») y **80–95 %** con la camiseta («Camiseta · 17,50 €»).
5. **95–100 %**: los tres quedan en órbita estable y aparece el botón «Monta tu pack» que lleva (ancla) al constructor.
Fallback: `prefers-reduced-motion` o sin JS → Plutón fijo con los tres productos en círculo estático y sus etiquetas. En ordenador: escena a la derecha (60 %), texto fijo a la izquierda.

## Innovaciones/patrones del perfil
1. **Constructor de pack «misma foto, tres regalos»** con ahorro visible (elemento (c) del perfil; patrón Crown & Paw «buy 2 save 10 %, buy 3 save 15 %»).
2. **Buscador por destinatario y presupuesto** (elemento (e)): dos filas de chips «Para papá · mamá · pareja · abuelos · mascota · amigo invisible» × «menos de 15 € · 15–25 € · más de 25 €»; en la maqueta filtra las 6 tarjetas de producto con View Transitions (`document.startViewTransition` si existe; si no, cambio directo).

## Integraciones (simuladas en la maqueta)
- «Sube tu foto» → `<dialog>` «Ficha exprés»: miniatura, talla (chips), cantidad con «2 pares −10 %, 3 pares −15 %», línea «Recíbelo el [fecha: hoy + 1 día taller + 2 transporte, sin domingos]», casilla de permiso de imagen, aviso «Es tuyo y único: no admite devolución. Si llega con un error nuestro, lo rehacemos gratis (3 años de garantía)», botón «Añadir al carrito» → «Maqueta: aquí se abrirá el carrito de Shopify». En Shopify: campo de archivo nativo (fase 1) o Teeinblue/Customily (fase 2); descuentos automáticos por cantidad.
- WhatsApp: `https://wa.me/34672856915?text=` «Hola, Plutón Lab. Quiero montar un pack con la misma foto y tengo una duda.» Botón discreto tras el primer scroll.
- Pagos: iconos SVG propios en el pie (Bizum, tarjeta, Apple Pay, Google Pay, PayPal).

## Tono de los textos
Divertido y directo, con guiños espaciales sin pasarse (uno por sección, no en cada frase): «aterriza en 24–48 h» NO (plazo sin confirmar): «sale de nuestro taller, no de otro planeta». Humor para quien regala a un friki, a su perro o a su cuñado. Precio y fecha en cada bloque. Nada de «sublimación» sin explicar, nada de anglicismos tipo «face socks».

## Secciones (orden)
1. Barra fija de plazos (coral).
2. Cabecera: logo (screen) + «Plutón Lab» + «Sube tu foto». Menú en ordenador: Calcetines · Tazas · Camisetas · Hogar · Packs · Para regalar · Empresas.
3. Hero (planeta calcetín + lunas).
4. Cómo funciona en 3 pasos: «Sube la foto · La revisamos y la imprimimos · Te llega» con iconos SVG de trazo amarillo (cohete pequeño en el 3, único guiño).
5. **Universo Plutón** (wow).
6. **Monta tu pack** (constructor en órbita).
7. Elige planeta: buscador por destinatario y presupuesto + 6 tarjetas circulares (planetas) con precio «desde» y botón «Crear». Hover: la tarjeta «flota» (`translateY(-6px)`) y su anillo gira.
8. Mascotas: bloque corto con `calcetines-mascota.png` grande: «Con la cara de tu perro o tu gato. Sí, también vale una foto borrosa de perfil: te la pedimos mejor si hace falta.»
9. Qué foto necesito + preguntas frecuentes (`<details>`).
10. Opiniones: «Las primeras opiniones llegan en enero; se publican verificadas y con foto.» Sin estrellas.
11. Empresas y despedidas: tarjeta con formulario de 5 campos simulado (producto · cantidad en chips 10/25/50/+ · fecha · nombre · WhatsApp o email), botón «Pedir presupuesto» → aviso de maqueta.
12. Cierre: «¿Despegamos?» (el único chiste espacial permitido en un titular) + «Sube tu foto» + WhatsApp.
13. Pie: independencia de marcas, legales, pagos, redes, no desistimiento + garantía 3 años.
14. Barra flotante inferior en móvil («Sube tu foto · 10 €») solo cuando el CTA del hero sale de pantalla.

## Microinteracciones
- H1: letras que entran con `translateY` y un ligero `rotate` alterno (CSS puro, 40 ms de escalón), solo una vez.
- Estrellas: 6 de ellas «parpadean» con `@keyframes` de opacidad a distinto ritmo (no todas: sería ruido).
- Botón coral: al hover un halo amarillo (`box-shadow 0 0 0 6px rgba(255,200,68,.25)`); magnético ±6 px solo con `pointer: fine`.
- Lunas del hero: al pasar el ratón, se detienen (`animation-play-state: paused`) y muestran el nombre del producto.
- Chips de destinatario/presupuesto: anillo azul al activarse; filtrado con View Transitions.
- Constructor: al acoplar un producto, un «clic» visual (escala 1.06→1 en 180 ms) y la cifra de ahorro sube con contador de 600 ms.

## Rendimiento (obligatorio)
Primera carga objetivo < 800 KB y < 25 peticiones: HTML+CSS inline < 70 KB, planeta hero 110 KB, 3 lunas 3 × 25 KB, logo 20 KB, 3 fuentes, GSAP diferido tras `load`. Estrellas y planetas en CSS puro: 0 KB de imagen. Imágenes bajo el pliegue `loading="lazy"`, `width`/`height` fijados; `overflow-x: clip` (las órbitas que sobresalen deben ir dentro de un contenedor con `overflow: clip`, si no la página baila en horizontal). Verificar con `scripts/verificar-web.py` en 390 y 1440 px.

## Prohibido en esta variante
- Three.js, WebGL, canvas de partículas, tsParticles, Spline: el universo es CSS. Nada de planetas en 3D real.
- Negro puro + dorado como paleta (es de la 1), crema como fondo general, caja con lazo o confeti (son de la 2), plancha (es de la 1).
- Chistes espaciales en cada frase, tipografía «sci-fi» (Orbitron y similares), degradado morado genérico, neón.
- Carrusel en el hero, pop-ups, contador que se reinicia, estrellas de valoración sin número, «Consultar WhatsApp».
- Archivos de `_NO-USAR-marcas-ajenas`, `_REVISAR-posible-marca` y fotos con personas reconocibles de `portada/galeria/`.
- Reseñas, cifras de ventas, «+X vendidos», logos de prensa.
