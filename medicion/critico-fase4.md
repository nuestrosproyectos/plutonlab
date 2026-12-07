# Crítica de la tienda Shopify antes del estreno (fase 4) · 7-dic-2026

Revisión hecha como cliente que llega desde TikTok con el móvil, **sin abrir la tienda** (vista previa con token y límite de visitas de Shopify). Fuentes: capturas de página entera a 390 px en `medicion/fase4/`, capturas del tema en `propuestas/tema-capturas/`, resultado del robot `medicion/fase4/fase4.json` y los textos y el informe legal del proyecto. Lo que no he podido comprobar está marcado como **«comprobar»**.

## Nota: 6,5 / 10 — hoy NO se abre

El diseño y la ficha son de 8 o más: se entiende al momento, el probador de foto funciona y el aviso legal está junto al botón. Lo que baja la nota son **bloqueos de ley y de confianza que se arreglan en horas, no en días**: faltan los datos del titular, el aviso de cookies sale en inglés, la fecha límite de Reyes está mal según la propia regla de la web y aparecen textos que dicen «plazos provisionales». Con los arreglos 1 a 6 hechos, la nota sube a **8-8,5**.

## Semáforo de los 7 puntos

| # | Punto | Estado | Prueba |
|---|---|---|---|
| 1 | ¿Se entiende en 3-5 s qué vende, cuánto cuesta y cuándo llega? | ÁMBAR | Portada: «Tu *cara* en unos calcetines», «12,95 € IVA incluido · Envío gratis desde 35 €», «Recíbelo el viernes 11 de diciembre» y barra fija «Sube tu foto». Perfecto… pero en la primera visita el aviso de cookies **en inglés** tapa media pantalla, justo encima del precio (`movil-portada.png`, también en calcetines, camisetas y ficha). |
| 2 | ¿Puedo personalizar y ver una vista previa con mi foto? | VERDE | Ficha de calcetines: «Sube tu foto» (JPG, PNG o HEIC, hasta 20 MB), probador «Así quedaría tu cara» que pone la foto en las caras (`08-ficha-probador-con-foto.jpg`), «Tu frase» con contador y casilla de permiso obligatoria (aviso del navegador en español). Pega: en `10-carrito-con-foto.jpg` el cuadro de la miniatura sale vacío, aunque pone «Tu foto: subida ✓». |
| 3 | ¿Llego al pago en 3 toques o menos desde la ficha? ¿Hay 404? | ÁMBAR | Desde la ficha: subir foto → casilla → «Añadir al carrito» → «Tramitar pedido» = 4 toques (razonable en un producto personalizado). Robot: 264 páginas, **0 enlaces rotos** (los 429 de «.oembed» son el límite de Shopify). Las llamadas `/buy/…` llevan `context/language=en`, y con el aviso de cookies en inglés hay que **comprobar que el pago sale en español**. |
| 4 | Pruebas de confianza reales | ROJO | Bien: garantía clara («Si llega mal, lo rehacemos», art. 120), WhatsApp visible, aviso de no devolución junto al botón, en el carrito y en el pie, reseñas sin inventar («Las primeras opiniones llegan en enero»). Mal: **ni titular, ni NIF, ni domicilio, ni correo** en el pie, y las páginas legales publicadas salen de `propuestas/legal/*.html`, que tienen 40 huecos «[PENDIENTE: …]» (comprobar si se ven en la web). Las 5 políticas de Shopify están sin subir, así que los enlaces legales del pago salen vacíos. No se ven las formas de pago. |
| 5 | Velocidad (LCP < 2,5 s, < 2 MB, < 70 peticiones) | ROJO (provisional) | Medido a través de la vista previa, con 4G lenta y CPU ×4: portada LCP 5,4 s (lo que tarda es **un párrafo de texto**), 73 peticiones, 1,2 MB · calcetines 6,8 s, 83 peticiones, 1,6 MB · ficha 5,1 s, 77 peticiones, 1,2 MB · camisetas 4,0 s, 79 peticiones, 1,1 MB. El peso cumple; el tiempo y las peticiones no. No es la medida final (la vista previa añade carga), pero es un riesgo real. |
| 6 | ¿Parece hecho por IA o de plantilla? ¿Marcas ajenas? | ÁMBAR | No hay marcas evidentes y los vídeos llevan «Vídeo generado con IA». Pero la **misma foto de la pareja** sale en «Calcetines con tu foto», «Calcetines pareja animada», el pack, la cabecera y Despedidas, y la de la boda en «Taza con tu foto» y en «Taza recuerdo de nuestra boda»: se nota que son fotos de muestra hechas con IA y que se repiten. Hay 4 calcetines de dinosaurios con nombres de relleno («diseño cool», «dino», «diseño dinosaurios», «dinosaurio divertido»). Para revisar: taza «Taza con mi nombre y algo más» (estrella con ojos al estilo Mario y mando con botones de colores al estilo Xbox) y la etiqueta negra en el cuello de varias camisetas de muestra. |
| 7 | Español de España sin faltas, botones claros, € e IVA | ÁMBAR | Botones claros («Sube tu foto», «Añadir al carrito», «Tramitar pedido», «Elegir», «Personalizar») y «IVA incl.» en todas las tarjetas. Fallos: aviso de cookies en inglés; el carrito pone **«€12,95»** (formato inglés) y el resto «12,95 €»; nombres en inglés (Stay Wild Moon Child, Rock N Roll Cat, Read Lift Repeat, Freedom Rocks, Taza To School, Taza Brown Sugar, Funny Face Mug, Beach Hair, Calcetines Gym); «Plazos provisionales» a la vista; mayúsculas sin criterio («Botella Acero Inox Musical», «Calcetines Mascota», «Modo Relax»). |

## Lo que está bien (no tocar)

- **Portada clarísima:** producto, precio con IVA, envío gratis y fecha de entrega en la primera pantalla, y botón fijo abajo «Sube tu foto · 12,95 € · Recíbelo el viernes 11 de diciembre».
- **Fechas correctas para hoy:** lunes 7 y martes 8 de diciembre (festivo) → «sale el miércoles» → «Recíbelo el viernes 11». La calculadora «¿Llega?» y el Día de la Madre 2027 (domingo 2 de mayo) están bien.
- **Ficha muy completa:** pack de 1, 2 o 3 pares, tipo de calcetín, probador, frase, permiso, aviso del art. 103.c y del art. 120 **justo debajo del botón**, botón fijo «Añadir al carrito» con precio y fecha, y enlace a WhatsApp para dudas con la foto.
- **Carrito:** «Te faltan 22,05 € para el envío gratis» con barra (las cuentas cuadran) y aviso legal de personalizados. La foto, la frase y el permiso llegan como datos del pedido.
- **Teñido de camisetas** funcionando en la colección y en la ficha (azul cielo y lila en las capturas).
- **Honestidad:** no hay reseñas, cifras ni clientes inventados; el pie dice «Solo imprimimos tus fotos y nuestros diseños. Nada de personajes ni marcas»; cada vídeo lleva «Vídeo generado con IA».
- **Navegación:** menú móvil ordenado (líneas + «Para regalar» con ocasiones + ayuda), pie con Tienda / Ayuda / Legal / redes, 0 enlaces rotos.

## Arreglos, de más a menos importante

### Bloquean el estreno

1. **Datos legales del titular (es obligatorio por ley, LSSI art. 10 y TRLGDCU art. 97).**
   - Dónde: `/pages/aviso-legal`, `/pages/privacidad`, `/pages/condiciones-de-venta`, `/pages/devoluciones`, `/pages/politica-de-envios`, `/pages/contacto`, `/pages/cookies` y el pie («© 2026 Plutón Lab.» sin nada más).
   - Cómo: Juan da nombre o razón social, NIF, domicilio y correo; se rellenan los 40 «[PENDIENTE]» de `propuestas/legal/*.html` y de las páginas publicadas, y se añade al pie «Plutón Lab · [titular] · NIF … · correo». Además hay que **subir las 5 políticas** en Shopify → Configuración → Políticas (botón `<>` y pegar), porque son las que enlaza la página de pago. Comprobar que no queda ningún corchete visible.

2. **Tienda y aviso de cookies en español.**
   - Dónde: el aviso «Cookie consent · Accept · Manage preferences» sale en todas las páginas y tapa el precio en la primera visita. En el carrito los precios salen como «€12,95».
   - Cómo: en Configuración → Idiomas, poner el **español como idioma principal**. En Configuración → Privacidad del cliente → Aviso de cookies, textos en español con **«Aceptar», «Rechazar» y «Preferencias» al mismo nivel** (lo pide la AEPD); en móvil, mejor como barra baja y compacta que como ventana grande. En Configuración → Datos de la tienda → Moneda → formato, poner `{{amount_with_comma_separator}} €` (también en el formato «con moneda»). Hacer una compra de prueba y comprobar que **el pago y los correos** salen en español.

3. **«Último día para Reyes: 2 ene» está mal.**
   - Dónde: la barra de arriba de todas las páginas, la tarjeta «Navidad y Reyes» de la portada y la cabecera de Navidad.
   - Por qué: el 2 de enero de 2027 es **sábado**. Con la regla de la propia web (un día de taller, dos de transporte, sin domingos ni festivos), un pedido ese día sale el lunes 4 y llega como pronto el jueves 7, porque el miércoles 6 es festivo. La ficha le diría a ese cliente «Recíbelo el jueves 7 de enero» mientras la barra le promete Reyes. Con esta regla, el último día seguro es el **miércoles 30 o el jueves 31 de diciembre antes de las 12:00**.
   - Cómo: Juan confirma la fecha con su transportista; la barra debe sacarla de la misma función que calcula la fecha de la ficha (que no sea un texto fijo); dejar un día de margen.

4. **Quitar «plazos provisionales» de la vista del cliente y confirmar las promesas.**
   - Dónde: ficha («Fecha estimada, plazos provisionales.») y calculadora de la portada («Domingos y festivos no cuentan. Plazos provisionales.»).
   - Cómo: Juan aprueba la hora de corte de las 12:00, el día de taller más dos de transporte, los 4,50 € de envío y el envío gratis desde 35 € → se cambia por «Fecha estimada». Confirmar también las dos promesas que se repiten por toda la web y siguen pendientes en `propuestas/2/textos.md` (puntos 9 y 10): **«en una caja con lazo»** y **«una persona revisa la foto»**. Si no se cumplen siempre, quitarlas.
   - Además, igualar los textos: la barra dice «Pide hoy y sale el miércoles» y la ficha «Recíbelo el viernes 11 de diciembre **si pides antes de las 12:00**», que confunde a media tarde. Propuesta: «Pídelo hoy y lo recibes el viernes 11 de diciembre».

### Pierden ventas

5. **Precios y fotos que se contradicen.**
   - «Calcetines pareja animada» (10,95 €) usa la **misma foto** que «Calcetines con tu foto» (12,95 €). «Taza recuerdo de nuestra boda» (10,95 €) usa la misma foto que «Taza con tu foto» (12,95 €). «Taza San Valentín» lleva fotos y nombres a 10,95 €. El cliente pensará que tiene lo mismo 2 € más barato, o no entenderá la diferencia.
   - Cómo: foto propia para cada diseño de catálogo, o mismo precio si de verdad llevan la foto del cliente. De paso, unir o renombrar los 4 calcetines de dinosaurios («Calcetines diseño cool» → algo que describa el diseño, por ejemplo «Calcetines dino cool»).

6. **Velocidad (volver a medir en limpio antes de dar por bueno).**
   - Medir con PageSpeed Insights en móvil sobre la tienda publicada (sin la barra ni el aviso de la vista previa).
   - Si la portada sigue por encima de 2,5 s: lo que tarda es un **párrafo de texto**, así que es culpa de las fuentes o del CSS que bloquea. Precargar la fuente del titular en woff2 con `font-display: swap`, meter en línea el CSS de la primera pantalla y quitar lo que no se usa del tema Base.
   - En las colecciones (calcetines 6,8 s, lo que tarda es una imagen): las dos primeras fotos sin `loading="lazy"` y con `fetchpriority="high"`.
   - Bajar de 70 peticiones: quitar apps y scripts que no se usan y el inicio de sesión con Shop (de ahí viene el error de consola «Framing 'https://shop.app/'…»).

7. **Miniatura de la foto en el carrito.**
   - Dónde: `10-carrito-con-foto.jpg`: el cuadro sale vacío junto a «Tu foto: subida ✓». El registro dice que en el Chrome de Juan sí salía, así que hay que comprobarlo otra vez.
   - Cómo: pintar la miniatura con la dirección del archivo que guarda la propiedad `Tu foto` (o con la vista previa guardada en el navegador). Hacer **un pedido de prueba completo** (pasarela de pruebas «Bogus») y comprobar en el panel que **el archivo de la foto llega al pedido** y se puede descargar en buena calidad. Sin esto no se puede abrir.

8. **Falta «Camiseta con tu foto» y Navidad se queda corta.**
   - La colección Camisetas promete «Una foto, una frase o un diseño nuestro», pero solo hay diseños; el cliente que quiere su foto en una camiseta no encuentra dónde.
   - Cómo: crear «Camiseta con tu foto» (16,95 €, 8 colores, con «Sube tu foto»), ponerla la primera de Camisetas y meterla en Navidad. Navidad y Reyes tiene 3 productos en pleno diciembre: añadir «Calcetines con tu foto» y «Taza con tu foto». Despedidas y empresas tiene 1 producto: añadir taza, camiseta y pack.

9. **Fallos de colocación.**
   - En las tarjetas de camiseta, al tocar otro color la camiseta se tiñe pero el texto sigue diciendo «Color: Blanco» (`05-portada-movil-camiseta-tenida.jpg`, Teclado arcoíris en azul cielo). Hay que actualizar ese texto al cambiar de muestra.
   - El precio se parte en dos líneas: «Desde 12,95 / € IVA incl.» (Despedidas) y «Desde 12,95 € IVA / incl.» (portada). Arreglo: `white-space: nowrap` en precio + «IVA incl.».
   - En móviles estrechos, la barra de arriba deja «2 ene» solo en la segunda línea. Acortarla, por ejemplo «Reyes: pide antes del 30 dic».
   - En la ficha de ordenador queda un hueco vacío grande bajo la foto (`08-ficha-probador-con-foto.jpg`). Arreglo: galería fija al bajar o una segunda foto.

10. **Nombres y textos en inglés.**
    - Productos: Stay Wild Moon Child, Rock N Roll Cat, Read Lift Repeat, Freedom Rocks, LOVE gamer neón, Taza To School, Taza Brown Sugar, «Taza cara divertida (Funny Face Mug)», Botella acero inox Beach Hair, Taza 3D Love, Calcetines Gym.
    - Cómo: nombre en español que describa el dibujo (por ejemplo «Camiseta luna y mariposas», «Camiseta gato rockero», «Taza vuelta al cole», «Taza caras divertidas»). Además, «Rock neón» lleva escrito «Hey Girl You Rock»: el nombre no casa con el dibujo.
    - Para Navidad, San Valentín y abuelas, ofrecer versión en español de los diseños con frase en inglés («Best Grandma Ever» → «La mejor abuela del mundo»).
    - Unificar mayúsculas: «Botella acero inox musical», «Calcetines mascota», «Modo relax».

### Mejoras de conversión y de confianza

11. **Pack: decir cuánto se ahorra.** En «Una foto, tres cajas» y en su ficha, añadir «Por separado 42,85 € · **Ahorras 5,90 €**» (datos de `informe/precios.html`). Las tres miniaturas del pack de la portada salen vacías en la captura (puede ser la carga diferida): comprobarlo.
12. **Formas de pago visibles.** Iconos de tarjeta, Bizum, Apple Pay, Google Pay y PayPal (solo los que estén activos) en el pie y bajo «Añadir al carrito».
13. **Enlace «Preferencias de cookies» en el pie**, para poder retirar el consentimiento (está pendiente desde `legal-informe.md`, punto 30).
14. **Fotos de muestra marcadas.** Las caras de los calcetines y de las tazas no son de clientes. Poner una etiqueta pequeña «Foto de ejemplo» (o «Imagen de ejemplo generada con IA» si lo es, igual que en los vídeos) y, en cuanto haya, sustituirla por **una foto real del calcetín impreso en el taller** con la mano de Juan. Es la prueba de confianza que más vende y hoy no hay ninguna foto real del producto.
15. **Marcas: revisar** la taza «Taza con mi nombre y algo más» (estrella con ojos y mando de botones de colores, parecidos a Mario y Xbox), la camiseta «Mando arcoíris» y la etiqueta negra del cuello en las fotos de camisetas. Si recuerdan a una marca, se cambia el dibujo o se borra la etiqueta.
16. **Bloque «Diséñalo tú · MUY PRONTO» en la ficha:** está justo encima de «Añadir al carrito» y distrae. Bajarlo debajo de la descripción o quitarlo hasta que exista.
17. **Limpieza:** borrar la página vacía `/pages/contact` que crea Shopify. Cuando las políticas estén subidas, dejar una sola versión de cada texto legal (páginas o políticas).
18. **Después de publicar, comprobar** que han desaparecido las cosas de la vista previa: la barra «Create a Shopify account to save this store» y el error de consola de `shop.app`. El 400 de Facebook en el robot es un bloqueo a robots: abrirlo a mano una vez.

## Qué falta para poder decir «sí, abrimos»

- Arreglos 1 a 4 hechos (son datos de Juan y ajustes de Shopify, no hace falta programar).
- Un pedido de prueba completo, de principio a fin, desde el móvil: foto → carrito → pago en español → correo de confirmación en español → el archivo de la foto descargable en el pedido (arreglo 7).
- Una medida de velocidad en la tienda publicada (arreglo 6). Si da más de 2,5 s se puede abrir igualmente, pero sin poner anuncios hasta arreglarlo.
