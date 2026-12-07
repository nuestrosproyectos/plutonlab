# Tema de Shopify de Plutón Lab: informe (7-dic-2026)

Tienda de prueba (sin dueño todavía), no plutonlab.es. Todo está guardado en el tema y se ve ya en la vista previa.
Capturas en `propuestas/tema-capturas/` (14 imágenes, de 01 a 14).

## En una línea
La tienda ya tiene la cara de la dirección 2 «Abre la caja» en todas las páginas importantes, y **la foto del cliente llega al pedido**: lo he probado en un navegador de verdad y el carrito enseña la miniatura de la foto subida, la frase y el permiso.

## Qué se ha construido

| Pieza | Qué hace | Comprobado en navegador |
|---|---|---|
| Marca | Crema, tinta, dorado y rojo; letras Instrument Serif y Figtree servidas por Shopify (más rápidas que Google). Medallón del gato en la cabecera y como icono de la pestaña. | Sí |
| Barra de plazos | «Pide antes de las 12:00 y sale hoy» (o «sale mañana / el miércoles»), con hora de Madrid, y «Último día para Reyes» que pasa sola a San Valentín, Padre y Madre. | Sí |
| Cabecera y menú | Calcetines, Camisetas, Tazas y botellas, Hogar, Para regalar, Empresas. En móvil, panel lateral con ocasiones y ayuda. | Sí |
| Pie | Tienda, ayuda y legal. Enlaza a las páginas que creó el otro proceso (aviso legal, privacidad, cookies, condiciones, devoluciones, envíos, cómo funciona, envíos y plazos, preguntas, contacto, empresas). Un enlace solo sale si la página existe. La página «Contact» vacía no sale. | Sí |
| WhatsApp | Botón blanco discreto abajo a la derecha. | Sí |
| Portada | Hero con la caja que se abre y después el vídeo con plutonlab.es pintado en un lienzo (aviso «Vídeo generado con IA»), tres pasos, escena «del móvil a la caja» al bajar, calculadora «¿Llega?», «Elige la caja» con precio «desde» real de cada colección, catálogo con pestañas leyendo las colecciones reales, pack, «¿A quién vas a sorprender?» con enlaces a cada ocasión, garantía, qué foto vale, preguntas, empresas (formulario de contacto de Shopify), cierre y barra flotante en móvil. Precio del calcetín con foto leído del producto (12,95 €). | Sí (vídeo, caja, escena, pestañas, teñido) |
| Ficha de producto | Foto grande, precio con IVA, opciones (talla, color con muestras que tiñen la foto, diseño, pack, tipo), «Sube tu foto» (JPG, PNG o HEIC, hasta 20 MB), «Tu frase», casilla de permiso (obligatoria si hay foto), probador en «Calcetines con tu foto» (tu cara aparece en los calcetines), fecha estimada de entrega, envío gratis desde 35 €, aviso legal junto al botón, botón fijo abajo en móvil y hueco «Diséñalo tú · muy pronto» que lleva al campo de la foto. En los productos sin etiqueta «personalizado», la foto y la frase son opcionales (desplegable). | Sí |
| La foto llega al pedido | Si hay foto, el formulario se envía entero a Shopify (así sí viaja el archivo); si no, se añade sin recargar. La foto no se pierde al cambiar de talla o color. | Sí: el carrito muestra «Tu foto: subida ✓» con miniatura |
| Colección | Cabecera de marca, filtros y orden en español, tarjetas con precio, camisetas con 8 colores que tiñen la foto, cruce a otras ocasiones y aviso «¿Y con su cara?». | Sí |
| Carrito | «Te faltan X € para el envío gratis» con barra, aviso legal si hay algo personalizado, miniatura de la foto, frase y permiso. También en el carrito lateral. | Sí |
| Español | Todos los textos del tema base (carrito vacío, búsqueda, filtros, orden, títulos de pestaña) en español de España. | Sí |

## Cabeceras con efecto en cada colección (añadido el 7-dic, tarde)
Solo cambia la parte de arriba; la rejilla de productos, la ficha y el carrito siguen igual de limpios. Los estilos y el script de estas cabeceras solo se cargan en las páginas de colección.

| Colección | Cabecera |
|---|---|
| Calcetines | Vídeo «De tu foto al regalo» en bucle, sin sonido. Primero se ve la foto de «Calcetines con tu foto» y el vídeo se baja después de cargar la página. No se baja con ahorro de datos ni con «reducir movimiento». Aviso «Vídeo generado con IA». Botón «Sube tu foto». |
| Camisetas | Una camiseta real del catálogo cambia sola por los 8 colores (mismo teñido que las fichas), con el nombre del color y «Elige tu color». Al tocar un color se para y el enlace lleva a esa camiseta en ese color. |
| Tazas y botellas, Hogar, Packs | Si hay enlace en los ajustes nuevos (Tema > Ajustes > Plutón Lab: «Tazas y botellas», «Hogar», «Packs»), vídeo con la misma técnica. Mientras estén vacíos: foto del primer producto flotando despacio dentro de un aro dorado que gira. |
| Navidad y Reyes | Fondo tinta con nieve dorada y roja cayendo (solo con CSS, se quita con «reducir movimiento»), los diseños navideños pasando en una tira y «Último día para Reyes» en dorado. |
| Ocasiones | Color propio de la paleta: Para él ciruela, Para ella rosa, Papá cartón, Mamá rojo, Parejas dorado claro, Mascotas dorado, Niños arena, Despedidas tinta. Título grande, frase de los textos aprobados y tres polaroids con productos de esa ocasión. Despedidas y empresas lleva «Pedir presupuesto» (página de empresas) y WhatsApp. |

Todas llevan título, número de productos, envío gratis, fecha de entrega y chips para saltar a otras familias y ocasiones.

Comprobado en navegador real (móvil): el vídeo de calcetines se pinta y se mueve; la camiseta pasa sola de Blanco a Verde menta, Amarillo pastel… Peticiones en la primera carga: 68 en calcetines y entre 65 y 69 en camisetas. En todas hay 3 que solo existen en la vista previa, así que en la tienda real quedan unas 65-66 (objetivo: menos de 70). Unas 19 son scripts propios de Shopify (Shop Pay), que el tema no controla. Para dejar margen, las fotos de la rejilla ahora se cargan solo al acercarse, porque la cabecera ocupa la primera pantalla.
Capturas 15 a 24 en `tema-capturas/` (la 20 es la de Navidad en ordenador antes de corregir un desbordamiento de la tira de diseños; ya está arreglado, pero no la he vuelto a capturar).
Pendiente: rellenar los enlaces de vídeo de Tazas, Hogar y Packs. La nieve de Navidad y las polaroids de las ocasiones solo las he visto en capturas, no en movimiento en el navegador.

## Rendimiento (portada en móvil, navegador real, sin limitar la red)
- Primera carga: **66 peticiones** (4 son solo de la vista previa de Shopify) y **unos 460 KB**. Objetivo: menos de 70 y menos de 2 MB.
- Después, sin bloquear nada: vídeo (unos 710 KB) a los 2,5 s y la animación de la escena (GSAP) solo al acercarse a ella. Con todo, unos 1,2 MB.
- La foto principal se precarga y ya no se baja dos veces. El vídeo va en un lienzo para no contar como elemento principal y no se descarga con «ahorro de datos» ni con «reducir movimiento».
- He quitado el componente de cuenta de Shopify (cargaba unos 25 archivos de inicio de sesión) y lo he dejado como enlace normal a «Tu cuenta».

## Lo que falta o hay que decidir
1. **Vídeo del hero: el enlace actual caduca el 15 de diciembre.** La tienda de prueba no deja subir vídeos (solo imágenes). Cuando Juan reclame la tienda: subir el vídeo en Contenido > Archivos y elegirlo en Tema > Ajustes > «Plutón Lab». Ya está preparado.
2. **Precios en el carrito y en el pago salen como «€12,95».** Es el formato de moneda de la tienda, no del tema. Al reclamarla: Ajustes > Datos de la tienda > formato «{{amount_with_comma_separator}} €». En mis piezas ya sale «12,95 €».
3. **Aviso de cookies y pago en inglés.** Son de Shopify y dependen del idioma de la tienda (inglés). Al reclamarla, poner español como idioma principal.
4. Plazos (corte 12:00, 1 día de taller + 2 de transporte, sin domingos ni festivos nacionales) marcados como **provisionales** en la web.
5. El pack enseña precio (36,95 €) pero no «ahorras X €»: falta que Juan apruebe la cifra.
6. Quitadas de «¿para quién?» las fichas «Abuelos» y «Amigo invisible»: no tienen colección.
7. Los textos de mis piezas están escritos en el código; para que Juan los cambie desde el editor visual habría que pasarlos a bloques editables.
8. Formas de pago del pie (Bizum, PayPal…) no puestas hasta confirmar cuáles se activan.

## Lo que no he podido comprobar
- **Velocidad con 4G lento simulado**: la herramienta de medición con red limitada no arrancó (el navegador de pruebas estaba ocupado). Las cifras de arriba son con red normal; la carga es ligera y debería caber, pero hay que medirla con PageSpeed cuando la tienda tenga dominio.
- **El pago** (no se debe hacer en una tienda sin reclamar) ni que la foto aparezca en el pedido ya pagado: sí llega al carrito como propiedad de la línea, que es lo que Shopify pasa al pedido.
- **Fotos HEIC reales de iPhone**: el código las acepta y avisa de que no puede enseñar la vista previa, pero no he subido una de verdad.
- **El formulario de empresas**: no lo he enviado para no mandar correos de prueba.

## Archivos del tema que he tocado
Nuevos: `assets/pluton.css`, `pluton-home.css`, `pluton-comun.js`, `pluton-home.js`, `pluton-producto.js`; `snippets/pluton-*.liquid` (marca, menú, plazos, pie, tarjeta, enlace a página, propiedades del carrito, avisos del carrito).
Cambiados: `layout/theme.liquid`, `templates/index`, `product`, `collection`, `cart`, `snippets/cart-line-item`, `filters`, `lcp-preload`, `meta-tags`, `theme-scripts`, `config/settings_data.json`, `settings_schema.json` y `locales/en.default.json` (textos en español).
Subidos a Archivos: medallón, logo, foto de los calcetines con caras y foto de los calcetines con perro.
