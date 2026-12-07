# Brief: tema Shopify de Plutón Lab (dirección 2 «Abre la caja»)

Tienda de prueba (PreviewStore): `[tienda-de-prueba].myshopify.com` · tema `gid://shopify/OnlineStoreTheme/214702555467` (Base de Shopify, rol MAIN).
En una PreviewStore, `theme_commit` cambia el tema en vivo al momento: commitea solo cambios completos y comprobados.

## Referencia visual (manda)
- `propuestas/2/index.html` — la portada aprobada por Juan (crema #FAF6EF, tinta #1B1A17, dorado #D4AF37, rojo #D6453D,
  Instrument Serif + Figtree). Incluye: barra de plazos, cabecera, hero «el regalo se abre» con la caja animada y, al terminar,
  el vídeo con la marca impresa en la caja pintado en `<canvas>` (para no contar como LCP), aviso «Vídeo generado con IA»,
  tres pasos, escena wow al bajar, calculadora «¿Llega?», catálogo, pack, «¿para quién?», garantía, qué foto vale, FAQ, empresas, cierre, pie.
- `propuestas/1/index.html` — de aquí sale el **probador de foto** (subir foto y verla sobre el calcetín) para la ficha de «Calcetines con tu foto».
- `propuestas/comun/catalogo.js` + `construir.py` — de aquí sale el **teñido de camisetas** por color (máscara de silueta + `mix-blend-mode: multiply`).
  En Shopify no hay máscaras pre-hechas: genera la máscara en el navegador con `<canvas>` a partir de la foto del producto
  (mismo algoritmo: fondo crema = calidez (R+G)/2−B > 5, brillo > 140, saturación < 45, conectado con el borde; lo demás es camiseta),
  cargando la imagen con `crossOrigin="anonymous"` desde el CDN de Shopify. Solo se calcula al pulsar un color distinto de Blanco.
- Textos: `propuestas/2/textos.md`. Nada de reseñas, cifras ni marcas ajenas inventadas. Nunca enlaces a claude.ai.

## Lo que hay en la tienda (lo está cargando otro proceso; no lo toques)
- 71 productos publicados. Camisetas: opciones Talla × Color (8 colores: Blanco, Rosa pastel, Azul cielo, Verde menta,
  Amarillo pastel, Lila, Melocotón, Gris claro). Navidad: Diseño × Talla. «calcetines-con-tu-foto»: Pack (1/2/3 pares) × Tipo.
  «taza-con-tu-foto», «pack-regalo-misma-foto» (Talla). Etiquetas `linea:*`, `ocasion:*`, `personalizado`, `estrella`, `ninos`.
- Colecciones (handles): calcetines, camisetas, tazas-y-botellas, hogar, packs, navidad-y-reyes, para-el, para-ella,
  para-papa, para-mama, parejas, mascotas, despedidas-y-empresas, ninos.
- Precios aprobados: calcetín diseño 10,95 · con foto 12,95 / 22,95 / 31,95 · taza 10,95 / con foto 12,95 / 3D y cuchara 14,95 ·
  botella 14,95 · camiseta 16,95 · niño 14,95 · Navidad 17,95 · pack regalo 36,95 · hogar igual que hoy.

## Qué construir
1. **Portada (`templates/index.liquid`)**: la dirección 2 completa, pero con datos reales de Shopify: precios del producto
   «calcetines-con-tu-foto», tarjetas de línea enlazando a sus colecciones, el catálogo leyendo colecciones reales
   (pestañas Calcetines / Camisetas / Tazas y botellas / Hogar / Navidad y Reyes; camisetas con sus 8 colores teñibles y
   botón que lleva a la ficha), «¿para quién?» enlazando a las colecciones por ocasión, botones «Sube tu foto» → ficha de
   calcetines-con-tu-foto. Vídeo del hero: sube con `fileCreate` el vídeo original desde
   `https://d3u0tzju9qaucj.cloudfront.net/8e10465e-d5ca-451e-a67b-fb096330251a/01a25112-cda4-7580-b874-4794b92b2e2f/a4a50bc0-c03d-4b0b-9838-07dc96d93818.mp4`
   y úsalo con la misma técnica de `<canvas>` (descarga diferida, se omite con ahorro de datos y con reducir movimiento).
   Logo: búscalo en `identidad/identidad.md` (URL de Wix) y súbelo con `fileCreate`; ponlo en cabecera y como favicon.
2. **Ficha de producto (`templates/product.liquid`)**: foto grande, precio con IVA, opciones (talla, color con muestras que
   tiñen la foto, diseño, pack), campo **«Sube tu foto»** (input file, JPG/PNG/HEIC, máx. 20 MB) y/o **«Tu frase»** en los
   productos con etiqueta `personalizado` (y opcional en el resto), casilla obligatoria «Tengo permiso de las personas que
   salen en la foto», **probador** en calcetines-con-tu-foto, fecha estimada de entrega (corte 12:00 hora de Madrid,
   1 día de taller + 2 de transporte, sin domingos — marcado como provisional), envío gratis desde 35 €, aviso legal junto al
   botón: «Producto personalizado: no admite devolución por desistimiento (art. 103.c TRLGDCU). Si llega defectuoso, lo
   rehacemos o te devolvemos el dinero (art. 120).», botón fijo abajo en móvil «Añadir al carrito», hueco «Diséñalo tú — muy
   pronto» (Panel Creador futuro) que hoy lleva al campo de subir foto. **Las fotos deben llegar al pedido**: usa propiedades
   de línea (`properties[Tu foto]`, `properties[Tu frase]`, `properties[Permiso imagen]`) con envío por formulario
   `multipart/form-data` a `routes.cart_add_url` cuando haya archivo (el envío AJAX en JSON no sube archivos).
   Comprueba de verdad en el navegador que la foto aparece en el carrito.
3. **Colección (`templates/collection.liquid`)**: cabecera con el estilo de la marca, rejilla de productos con precio,
   camisetas con muestras de color, enlaces cruzados a otras ocasiones.
4. **Carrito**: barra «te faltan X € para el envío gratis» (35 €), aviso legal de personalizados, miniatura de la foto subida si existe.
5. **Cabecera y pie** (layout): barra de plazos, menú (Calcetines, Camisetas, Tazas y botellas, Hogar, Para regalar,
   Empresas), WhatsApp como ayuda (+34 672 856 915, botón discreto), pie con enlaces a las páginas: como-funciona,
   envios-y-plazos, preguntas-frecuentes, contacto, empresas, y a las políticas de Shopify (`/policies/legal-notice`,
   `privacy-policy`, `terms-of-service`, `refund-policy`, `shipping-policy`) y a una página `cookies`. Las crea otro proceso.
6. **Español de España** en todo lo visible (también textos del tema base que aparezcan: carrito vacío, búsqueda, etc.).

## Rendimiento (obligatorio, mídelo)
Móvil 4G: LCP < 2,5 s, < 2 MB y < 70 peticiones en la primera carga. Fuentes con `font-display: swap` (si puedes, desde el
CDN de fuentes de Shopify en lugar de Google). Imágenes con `image_url` + `srcset` y `loading="lazy"` salvo la principal.
JS propio diferido y por componente. Sin librerías de animación pesadas (si usas GSAP, solo tras `load` y solo en la portada).

## Cómo trabajar
- Lee primero `AGENTS.md` y `DESIGN.md` del tema. Su compilador de Tailwind (Canvas/Sidekick) NO se ejecuta desde `theme_bash`:
  las clases de utilidad nuevas no existen. Usa CSS propio: bloques a medida (`blocks/pluton-*.liquid`) con su `{% style %}`
  o un CSS de marca en `assets/` si lo necesitas en varias páginas. Respeta del tema lo que no cambies (carrito, búsqueda, cuentas).
- `theme_bash` tiene límite de llamadas: agrupa lecturas y escrituras. `theme_screenshot` (mobile y desktop) para comprobar antes
  de `theme_commit`. Commits por piezas completas: portada, ficha, colección, carrito, cabecera/pie.
- Comprueba también en el navegador de verdad: pide a la sesión principal un enlace de vista previa si lo necesitas (no puedes
  abrir el dominio directamente; la vista previa necesita el enlace con token de `store_info`).
- No publiques nada fuera de la tienda de prueba, no gastes dinero ni créditos, no toques el dominio plutonlab.es.
