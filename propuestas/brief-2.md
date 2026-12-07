# Variante 2 — Abre la caja («Del móvil al regalo»)

Brief para el constructor: UNA portada de muestra, un solo `index.html` autocontenido (CSS y JS dentro, imágenes optimizadas en `propuestas/2/img/`), móvil 390 px primero y ordenador 1440 px. Salida: `C:\Users\tradu\Documents\PlutonLab\propuestas\2\index.html`.

## Negocio
Plutón Lab (plutonlab.es): regalos personalizados impresos a todo color en su propio taller (calcetines con foto como estrella, camisetas, tazas, botellas, hogar). Hoy en Wix sin compra online; se rehace en Shopify. Acción nº1: subir la foto y añadir al carrito el calcetín. Datos reales: WhatsApp +34 672 856 915 (solo ayuda). Precios actuales: calcetines 10 € · tazas 10–13 € · botellas 13 € · camiseta 17,50 € · llavero 8 € · cojín 28 €. Envío gratis desde 35 € = provisional (comentario `<!-- PROVISIONAL -->`).

## Del perfil de sector
- Sin scroll en móvil: calcetín con caras + «Tu foto en unos calcetines» + precio + «Sube tu foto» + barra fija de plazos arriba.
- Hueco: el regalo con fecha. Quien llega de TikTok tiene una ocasión en la cabeza (Reyes, cumple el sábado, San Valentín); la web que le dice «sí, llega» gana.
- Sello de confianza: fecha exacta de entrega, foto revisada por una persona, «si llega mal, lo rehacemos», sin desistimiento explicado en humano.
- Vocabulario: «regalo para mi novio», «no se lo espera», «se va a partir de risa», «recíbelo el…», «regalo de última hora».
- NO puede ser IA: fotos de producto reales, caras, reseñas, taller. Esta fase: solo fotos existentes.

## Estética: «Abre la caja»
Luminosa y editorial, como una papelería bonita: crema cálido, tinta negra, lazo dorado y un solo toque de rojo. Mucho aire, titulares serif grandes con una cursiva, fotos de producto que «flotan» sin tarjeta porque su fondo crema se funde con el de la web. Dibujos lineales (móvil, caja, lazo, confeti) hechos en SVG/CSS, trazo fino negro, estilo ilustración de envoltorio. Fondo con un sutil patrón de puntitos dorados a 4 % de opacidad (CSS `radial-gradient`), sin imágenes.

## Paleta
| Hex | Uso | Marca |
|---|---|---|
| `#FAF6EF` | fondo | nuevo (crema derivado del logo `#F5EBD8`) |
| `#EFE4D2` | tarjetas, barra de plazos, franjas alternas | nuevo |
| `#1B1A17` | tinta: titulares, texto, botón principal | evolución del negro `#121212` |
| `#D4AF37` | lazo, cinta, subrayados, iconos de paso | sí (real) |
| `#D6453D` | rojo corazón: «Último día para Reyes», precio tachado si lo hubiera (no lo hay), confeti | nuevo (de los corazones del calcetín) |
Botón principal: tinta `#1B1A17` con texto crema; hover dorado. El dorado nunca como fondo de texto largo (contraste).

## Tipografía
Display **Instrument Serif** (400 regular + cursiva) / cuerpo **Figtree** (400, 600). Titular `clamp(2.4rem, 8.5vw, 5.4rem)`, interlineado 1.02, `text-wrap: balance`; la cursiva en la palabra emocional («no se lo *espera*»). Máximo 3 archivos de fuente.

## Hero (foto de producto «flotante» + móvil dibujado)
- Archivo: `identidad/productos/calcetines/calcetines-pareja-animada.png` → `img/hero-calcetines.webp` 900 px, ≤ 120 KB, `preload`, `fetchpriority="high"`. Su fondo crema casa con `#FAF6EF`: suavizar el borde con `mask-image: radial-gradient(ellipse at center, #000 60%, transparent 100%)` para que no se vea el corte. Es el LCP.
- Orden móvil: barra de plazos → cabecera (medallón del gato + «Plutón Lab» en Instrument Serif + botón «Sube tu foto» pequeño) → H1 «Tu cara en unos calcetines» → foto (≈ 320 px alto) con, abajo a la izquierda, un móvil dibujado en SVG (60 × 110 px) cuya pantalla dice «tu foto» en punteado → precio + CTA → confianza.
- Titular: **«Tu cara en unos calcetines»** con sub «Sube la foto desde el móvil, la imprimimos en nuestro taller y le llega en una caja que no se espera.»
- Precio: «10 €» + «envío gratis desde 35 €» (provisional).
- CTA nº1: **«Sube tu foto»** (tinta, ancho completo en móvil) → abre `<input type="file" accept="image/*">` y la hoja «Ficha exprés». Microcopia: «Del carrete del móvil vale. La revisa una persona antes de imprimir.»
- Dato de confianza junto al CTA: «Recíbelo el [fecha calculada] · Si llega mal, lo rehacemos».
- Barra fija superior: crema `#EFE4D2`, texto tinta: «Pide antes de las 12:00 y sale hoy · **Último día para Reyes: 29 dic**» (la parte de Reyes en rojo `#D6453D`).

## Medios reales asignados (exportar a `img/` como WebP)
| Sitio | Archivo original | Export |
|---|---|---|
| Medallón logo | `identidad/logo/logo-1-principal-oscuro-dorado-gato-luna.jpg` recortado en círculo (cara del gato + luna) con `border-radius: 50%` y anillo dorado 2 px: sobre crema queda como un sello/moneda | 120 px |
| Hero y caja (el producto que sale) | `identidad/productos/calcetines/calcetines-pareja-animada.png` | 900 px (reutilizar) |
| Segundo producto de la caja (si el usuario toca «¿y para mi perro?») | `identidad/productos/calcetines/calcetines-mascota.png` | 700 px |
| Tarjeta Calcetines | `identidad/productos/calcetines/calcetines-graciosos.png` | 480 px |
| Tarjeta Tazas | `identidad/productos/tazas-botellas/taza-de-perritos-y-corazones.jpg` | 480 px |
| Tarjeta Camisetas | `identidad/productos/camisetas/primer-plano-de-perro-1.webp` | 480 px |
| Tarjeta Botellas | `identidad/productos/tazas-botellas/botella-acero-inox-beach-hair.jpg` | 480 px |
| Tarjeta Hogar | `identidad/productos/hogar/cojin-decorativo-personalizado.jpg` (es un cojín en blanco: ponerle encima el texto «tu foto aquí» en cursiva dorada; es honesto, es un lienzo) | 480 px |
| Pack misma foto | hero + `taza-3d-love.jpg` + `primer-plano-de-perro-1.webp` | 480 px |
Huecos para IA: **ninguno en esta fase**. Huecos reales pendientes (comentario HTML): vídeo vertical de reacción al abrir la caja (cliente con permiso escrito), foto del embalaje real, calcetín puesto en pies.

## Elemento estrella: calculadora «¿Llega?»
Bloque justo debajo del wow. Chips de ocasión: «Reyes (6 ene) · San Valentín (14 feb) · Día del Padre (19 mar) · Día de la Madre (2 may) · Otra fecha» (+ `<input type="date">`). Al elegir, calcula con JS puro (sin librerías): 1 día de taller + 2 días de transporte estándar, saltando domingos y festivos nacionales (lista corta en el código: 8 dic, 25 dic, 1 ene, 6 ene); hora de corte 12:00. Resultado en una tarjeta crema con lazo: «Para que llegue el **sábado 6 de enero**, pide antes del **martes 29 de diciembre a las 12:00**. Envío estándar.» Si la fecha ya no llega en estándar: «Con envío urgente aún llegas si pides antes del 2 ene a las 12:00» (regla: 1 día de taller + 1 de transporte; marcar `<!-- PLAZOS PROVISIONALES: confirmar con Juan y el transportista -->`). Si no llega de ninguna manera: «Para esa fecha ya no llegamos. ¿Te vale una tarjeta regalo para imprimir y entregar en mano?» (sin botón funcional, solo texto). Esto convierte la objeción nº2 del sector («¿llega para el sábado?») en una respuesta inmediata.

## Momento wow, paso a paso (sección «Del móvil a la caja», tras los 3 pasos)
Escena pinned de 280 vh en móvil con GSAP ScrollTrigger `scrub: 0.5` (gsap@3.13 + ScrollTrigger por CDN, `defer`, inicializados cuando la sección está a una pantalla). Todo dibujado en SVG inline y CSS; una sola foto (el calcetín del hero, ya en caché).
1. **0–20 %**: un móvil dibujado (SVG, trazo tinta 2 px, pantalla crema) en el centro; en la pantalla aparece la foto subida por el usuario (si la hay) o un recuadro punteado «tu foto» con el medallón del gato guiñando (dos estados del SVG). Titular por palabras: «Sube la foto…».
2. **20–45 %**: la foto se despega de la pantalla (`scale 1→0.55`, `translate` hacia arriba a la derecha con una curva: dos keyframes intermedios, sin plugin de MotionPath) dejando una estela de 3 copias desvanecidas (opacity 0.3/0.15/0.05). Titular: «…nosotros la imprimimos…».
3. **45–65 %**: entra desde abajo una caja crema (SVG: cuerpo + tapa + lazo dorado con `stroke` que se «dibuja» con `stroke-dashoffset`). La foto cae dentro (`translateY` + `scale 0.3`), la tapa se cierra (`rotateX` con `transform-origin` en la bisagra) y el lazo se anuda (dibujo del trazo al 100 %).
4. **65–85 %**: la caja tiembla dos veces (keyframe `rotate ±2°`, 150 ms cada uno, disparado al cruzar el 65 %), la tapa se abre y salen los calcetines del hero (`translateY(40px)→-60px`, `scale 0.6→1`, `rotate -8°→0`) con 18 trozos de confeti CSS (divs de 6 × 10 px, dorado/rojo/tinta, `transform` y `opacity`; nada de canvas). Titular: «…y no se lo *espera*.»
5. **85–100 %**: debajo, precio «10 €» + botón «Sube tu foto» + «Recíbelo el [fecha]». Si el usuario pulsa «¿Y si es para mi perro?», el calcetín de la caja se cambia por `calcetines-mascota.png` (carga diferida al pulsar).
Fallback: `prefers-reduced-motion` o sin JS → tres viñetas estáticas en fila (móvil con foto · caja cerrada con lazo · caja abierta con calcetines) y el titular completo. En ordenador: texto fijo a la izquierda (40 %), escena a la derecha (60 %).

## Innovaciones/patrones del perfil
1. **Fecha de entrega concreta** («Recíbelo el…») en hero, wow, ficha exprés y calculadora, patrón de RegaloOriginal/Crown & Paw.
2. **Categoría «Regalo de última hora»** ligada a la hora de corte (patrón Papier): chip rojo en la fila de destinatarios que abre la calculadora con la fecha de hoy + 3 días.

## Integraciones (simuladas en la maqueta)
- «Sube tu foto» → hoja inferior `<dialog>` «Ficha exprés»: miniatura de la foto, talla (chips), cantidad con «2 pares −10 %, 3 pares −15 %», nota de regalo (campo opcional de 80 caracteres: «Para que lo lea al abrir»), casilla «Tengo permiso de las personas que salen en la foto», línea «Recíbelo el [fecha]», aviso «Es tuyo y único: no admite devolución. Si llega con un error nuestro, lo rehacemos gratis (3 años de garantía)» y botón «Añadir al carrito» → aviso «Maqueta: aquí se abrirá el carrito de Shopify». En Shopify: campo de archivo nativo (fase 1) o Teeinblue/Customily (fase 2); fecha con app Delm o cálculo en el tema.
- WhatsApp: `https://wa.me/34672856915?text=` «Hola, Plutón Lab. Quiero regalar unos calcetines con foto y tengo una duda.» Botón discreto tras el primer scroll.
- Pagos en el pie como iconos SVG propios (Bizum, tarjeta, Apple Pay, Google Pay, PayPal).

## Tono de los textos
Cercano, emocional con humor ligero, en segunda persona y pensando en quien regala: «la cara que va a poner», «el regalo que se guarda en el cajón de los buenos». Fechas y precios en cada bloque. Nada de «sublimación» sin explicar, nada de «premium».

## Secciones (orden)
1. Barra fija de plazos (crema, con «Reyes» en rojo).
2. Cabecera: medallón + «Plutón Lab» + «Sube tu foto». Menú solo en ordenador: Calcetines · Tazas · Camisetas · Hogar · Para regalar · Última hora · Empresas.
3. Hero.
4. Cómo funciona en 3 pasos: «Sube la foto · La revisamos y la imprimimos · Te llega en caja» con iconos SVG de trazo (móvil, lupa+plancha, caja con lazo) en dorado.
5. **Del móvil a la caja** (wow).
6. **¿Llega?** (calculadora).
7. Qué quieres regalar: 5 tarjetas sin borde, foto flotante, precio «desde», botón «Crear». Al hover la foto sube 4 px y aparece la sombra.
8. Pack «misma foto, tres regalos»: tarjeta ancha color arena con lazo dorado dibujado en la esquina y el ahorro (cifra PROVISIONAL).
9. Para quién: fila de chips con scroll horizontal («Para él · Para ella · Papá · Mamá · Abuelos · Parejas · Mascotas · Amigo invisible · Despedidas y empresas · Última hora»). Anclas `#`.
10. Qué foto necesito: dos columnas «Así sí / Así no» en texto con iconos (sin fotos de personas).
11. Preguntas frecuentes (`<details>`): plazos, devoluciones, foto, tallas, permiso de imagen.
12. Opiniones: «Las primeras opiniones llegan en enero. Las pedimos a cada cliente a los 7 días, con foto, y se publican verificadas.» Sin estrellas.
13. Cierre: «¿A quién vas a sorprender?» + «Sube tu foto» + WhatsApp.
14. Pie: independencia de marcas, legales, pagos, redes, no desistimiento + garantía 3 años.
15. Barra flotante inferior en móvil («Sube tu foto · 10 € · Recíbelo el [fecha]») solo cuando el CTA del hero sale de pantalla.

## Microinteracciones
- Titular hero: palabras que suben desde `translateY(110%)` con `overflow: clip`, CSS puro, 60 ms de escalón.
- Lazo dorado bajo los sobretítulos: subrayado que se dibuja (`background-size` 0→100 %) al entrar en pantalla.
- Botón tinta: al hover se vuelve dorado con texto tinta; al pulsar `scale(0.97)`.
- Chips de ocasión: al seleccionarse, un lacito SVG de 12 px aparece en la esquina.
- Tarjetas: reveal con `animation-timeline: view()` dentro de `@supports`.
- Confeti: solo una vez por visita (bandera en sessionStorage) para que no canse al volver a subir.

## Rendimiento (obligatorio)
Primera carga objetivo < 700 KB y < 20 peticiones: HTML+CSS inline < 70 KB (los SVG inline pesan poco, pero optimizar con paths simples), hero 120 KB, medallón 12 KB, 3 fuentes, GSAP diferido tras `load`. Resto `loading="lazy"`, `width`/`height` fijados, `overflow-x: clip`. Verificar con `scripts/verificar-web.py` en 390 y 1440 px.

## Prohibido en esta variante
- Fondo oscuro o negro en secciones enteras (solo el pie puede ser tinta), dorado como fondo grande, plancha/máquina (es de la 1), estrellas/planetas/órbitas (son de la 3).
- Pastel infantil (rosa bebé, celeste), más de un color de acento, sombras blandas en todas las tarjetas, emojis como iconos.
- Carrusel en el hero, pop-ups, contador que se reinicia, estrellas sin número, «Consultar WhatsApp».
- Librerías 3D, canvas de partículas, Lottie pesado, vídeo sin poster.
- Archivos de `_NO-USAR-marcas-ajenas`, `_REVISAR-posible-marca` y fotos con personas de `portada/galeria/`.
- Reseñas, cifras de ventas, logos de prensa, «+X clientes».
