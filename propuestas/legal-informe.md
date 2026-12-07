# Páginas y textos legales · tienda de prueba de Shopify (7-dic-2026)

Tienda: `[tienda-de-prueba].myshopify.com` (tienda de prueba, no es la web en vivo). No se ha tocado el tema, los productos ni las colecciones.

## Resumen rápido

| Qué | Estado |
|---|---|
| 6 páginas informativas | **Creadas y publicadas** en la tienda de prueba (comprobado con consulta) |
| 5 políticas (aviso legal, privacidad, condiciones, devoluciones, envíos) | **Escritas pero NO subidas**: el conector de Shopify no tiene permiso para leer ni escribir políticas (le falta `write_legal_policies`). Están listas para pegar en `propuestas/legal/` |
| Huecos [PENDIENTE] para Juan | 30 datos (lista abajo), los más urgentes: titular, NIF, domicilio y correo |

## 1. Páginas creadas (publicadas)

| Página | Dirección en la tienda | Contenido |
|---|---|---|
| Cómo funciona | `/pages/como-funciona` | 3 pasos, revisión por una persona antes de imprimir, qué foto vale (así sí / así no), permiso de las personas de la foto, sin marcas ajenas, aviso de no devolución + garantía |
| Envíos y plazos | `/pages/envios-y-plazos` | 4,50 € península, gratis desde 35 €, «pide antes de las 12:00 (L-V) y sale hoy», 1 día de taller + 2 de transporte, Baleares/Canarias/Ceuta/Melilla pendientes, fechas de Navidad y Reyes. Lo provisional va marcado con `<!-- [PROVISIONAL] -->` (comentario, no se ve) |
| Preguntas frecuentes | `/pages/preguntas-frecuentes` | 11 preguntas: foto, permiso de otras personas, poliéster (~95 %) por la sublimación, lavado, plazos, envío, devoluciones, cambios de talla, pago, pedidos grandes, marcas ajenas |
| Contacto | `/pages/contacto` | WhatsApp con enlace `wa.me/34672856915`, Instagram/TikTok/Facebook @plutonlab.es, YouTube @plutonlab, correo y horario pendientes |
| Despedidas, equipos y empresas | `/pages/empresas` | Usos, precio por cantidad a consultar, qué datos mandar para el presupuesto por WhatsApp o correo, plazos, logotipos propios sí / ajenos no |
| Política de cookies | `/pages/cookies` | Necesarias de Shopify, análisis de Shopify con permiso, y Meta/TikTok/Google «cuando se añadan, nunca antes de tu permiso» |

Nota: Shopify ya tenía una página vacía «Contact» (`/pages/contact`). No la he tocado; conviene borrarla o dejarla fuera del menú para que no haya dos.

## 2. Políticas (listas para pegar, no subidas)

El conector devolvió «Access denied… Required access: `write_legal_policies`». Para subirlas hay dos caminos:
- **Rápido**: en el panel de Shopify → Configuración → Políticas, abrir cada una, pulsar el botón de código `<>` y pegar el archivo.
- O dar al conector el permiso de políticas y volver a lanzar la tarea.

| Política de Shopify | Archivo | Contenido |
|---|---|---|
| Aviso legal (LEGAL_NOTICE) | `propuestas/legal/1-aviso-legal.html` | Datos LSSI art. 10, uso de la web, propiedad intelectual, responsabilidad, ley aplicable |
| Privacidad (PRIVACY_POLICY) | `propuestas/legal/2-politica-privacidad.html` | RGPD: responsable, datos, finalidades y bases, **fotos solo para fabricar el pedido y borradas a los [PENDIENTE: 30] días del envío, nunca en redes sin permiso escrito** (LO 1/1982 art. 7.6), plazos, proveedores, derechos y AEPD |
| Términos del servicio (TERMS_OF_SERVICE) | `propuestas/legal/3-condiciones-venta.html` | Condiciones de venta: proceso de compra, revisión de foto, lo que no imprimimos, precios con IVA, colores, devoluciones y garantía, cancelación, reclamaciones |
| Reembolso (REFUND_POLICY) | `propuestas/legal/4-politica-devoluciones.html` | Personalizado sin desistimiento (art. 103.c, avisado antes de comprar según art. 97.1.m), garantía 3 años (art. 120): lo rehacemos o devolvemos el dinero; catálogo sin personalizar 14 días (art. 102) con modelo de formulario |
| Envíos (SHIPPING_POLICY) | `propuestas/legal/5-politica-envios.html` | Igual que la página Envíos y plazos |

**Mientras tanto, subidas como páginas normales y publicadas (comprobado 7-dic-2026):** `/pages/aviso-legal` · `/pages/privacidad` · `/pages/condiciones-de-venta` · `/pages/devoluciones` · `/pages/politica-de-envios`. Cuando se puedan escribir las políticas de verdad, conviene borrar estas 5 páginas para no tener el texto repetido.

Los enlaces internos de las 11 páginas (y de los HTML de `propuestas/legal/`) apuntan ahora a estas páginas (`/pages/aviso-legal`, `/pages/privacidad`, `/pages/condiciones-de-venta`, `/pages/devoluciones`, `/pages/politica-de-envios`), no a `/policies/…`. Comprobado: ninguna página contiene ya «/policies/». Si algún día se pasan a políticas de Shopify, habrá que volver a cambiar los enlaces.

## 3. Huecos que Juan tiene que rellenar

### Datos del negocio (obligatorios por ley, los más urgentes)
1. Nombre y apellidos o razón social del titular — aviso legal, privacidad, condiciones, devoluciones, contacto, cookies.
2. NIF — mismos sitios.
3. Domicilio completo — mismos sitios.
4. Correo de contacto — aviso legal, privacidad, condiciones, devoluciones, contacto, empresas, cookies.
5. Registro Mercantil: solo si es sociedad (si es autónomo, borrar la línea) — aviso legal.
6. Horario de atención — contacto.
7. Fecha de publicación de las políticas — privacidad, condiciones, cookies.

### Envíos y plazos (además de los [PROVISIONAL] de abajo)
8. Tarifa de envío a Baleares.
9. Tarifa de envío a Canarias, y cómo se gestionan aduana e impuestos y quién los paga.
10. Si se envía a Ceuta y Melilla, y tarifa.
11. Días de transporte a Baleares y Canarias.
12. Nombre del transportista — envíos y privacidad.
13. Último día para pedir y llegar antes de Nochebuena [FECHA A CONFIRMAR].
14. Último día para pedir y llegar antes de Reyes [FECHA A CONFIRMAR].
15. A qué países se vende (solo España u otros) — condiciones.

### Productos y pago
16. Composición exacta de calcetines y camisetas (se ha puesto «poliéster, en torno a un 95 %») — preguntas frecuentes.
17. Si las tazas son aptas para lavavajillas y microondas — preguntas frecuentes.
18. Formas de pago activas (tarjeta, Bizum, Apple Pay, Google Pay, PayPal) — preguntas frecuentes, condiciones, privacidad (pasarela).
19. Cómo se pide la factura — condiciones.
20. Tabla de descuentos por cantidad y pedido mínimo, si los hay — empresas.
21. Plazo orientativo para pedidos grandes — empresas.

### Devoluciones, reclamaciones y privacidad
22. Días de borrado de las fotos tras el envío (propuesto: 30) — privacidad.
23. Plazo de conservación de las consultas por WhatsApp o correo — privacidad.
24. Si hay gestoría o asesoría que vea datos — privacidad.
25. Días sin respuesta tras pedir otra foto antes de cancelar el pedido — condiciones.
26. Horas para avisar de un paquete roto (para reclamar al transportista) — devoluciones.
27. Dirección para devoluciones de productos sin personalizar — devoluciones.
28. Quién paga la vuelta en productos sin personalizar (propuesto: el cliente, como permite la ley) — devoluciones.
29. Hojas de reclamaciones y si Plutón Lab está adherido al arbitraje de consumo — condiciones.

### Cookies
30. Tabla y duración de cada cookie (se saca del panel de privacidad de Shopify), completar Meta/TikTok/Google cuando se instalen los píxeles, y comprobar que el pie del tema tiene el enlace «Preferencias de cookies».

### Marcados [PROVISIONAL] (en comentario oculto, para aprobar)
- Envío 4,50 € a península y gratis desde 35 €.
- «Pide antes de las 12:00 (L-V) y sale hoy», incluidos festivos.
- 1 día de taller + 2 de transporte.
- Que de verdad una persona revisa cada foto antes de imprimir (lo prometen «Cómo funciona», FAQ y condiciones).

## 4. Qué NO se ha hecho
- No se ha publicado nada fuera de la tienda de prueba ni gastado dinero.
- No se han añadido las páginas al menú del tema (otro proceso trabaja en el tema).
- No hay reseñas, cifras ni marcas ajenas en ningún texto, ni enlaces a claude.ai.
- Estos textos no sustituyen la revisión de un abogado o gestor antes de abrir la tienda real.
