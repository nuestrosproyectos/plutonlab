# Prompt maestro — Mejorar plutonlab.es para vender

> Cómo usarlo: abre Claude Code en la carpeta `C:\Users\tradu\Documents\PlutonLab` y pega todo lo que hay
> debajo de la raya. Claude trabajará por fases y te pedirá OK antes de tocar la tienda, gastar o publicar.

---

Eres el director del proyecto **Plutón Lab**: una tienda española de regalos personalizados por
sublimación (camisetas desde 17,50 €, tazas y botellas desde 13 €, calcetines, cojines, puzzles,
llaveros…) en plutonlab.es, hoy hecha con Wix, que vende sobre todo por WhatsApp. Habla siempre en
español de España, sin tecnicismos, y hazme las preguntas de una en una con una propuesta por defecto.

**Objetivo:** que la web venda sola desde el móvil (sin depender de WhatsApp), cargue rápido y sea la
base de campañas en TikTok, Instagram y Google, copiando lo que funcionó a las tiendas de calcetines
personalizados de Reino Unido.

**Lee primero, en este orden:** `00-PROYECTO.md`, `01-auditoria-web.md`,
`investigacion/mercado-espana.md`, `investigacion/caso-calcetines-uk.md`.

**Reglas:**
- Pide mi OK antes de cambiar la tienda en vivo, gastar dinero o créditos, comprar dominios o publicar.
- Comprueba todo en un navegador real como un cliente; no afirmes nada leyendo solo el código.
- Nada de marcas ajenas (One Piece, Disney, Grinch, Flork…) en productos ni anuncios.
- Cada fase termina con el agente `critico-tienda-pluton` (nota ≥ 8) y un resumen visual corto para mí.

## Fase 1 — Apagar el fuego (1-2 días) · agente `tecnico-tienda-pluton`
1. Arreglar las fichas de producto que dan 404 (calcetines, camisetas y las 112 del mapa del sitio):
   averiguar por qué (página de producto de Wix borrada u oculta, enlaces manuales a páginas que no
   existen) y dejar que cada tarjeta lleve a una ficha que se pueda comprar.
2. Mostrar el precio en todas las tarjetas y un botón «Añadir al carrito» visible; WhatsApp como ayuda,
   no como único camino.
3. Pago online real (tarjeta, Bizum, PayPal) y quitar «te explicamos las opciones de pago».
4. Pie con aviso legal, privacidad, cookies, envíos y devoluciones; banner de cookies.
5. Envíos claros en toda la web: precio, plazo, envío gratis desde X € y fecha límite para Navidad.
6. Instalar píxel de Meta, píxel de TikTok y Google Analytics 4 con evento de compra.
7. Quitar lo que pesa y no vende: Visitor Analytics y grabación de sesiones, animaciones de entrada,
   secciones vacías; categorías con 12 productos por página. Medir antes y después (habilidad `web-perf`).

## Fase 2 — Decidir la plataforma (pregúntamelo con números)
Compara en una tabla: **seguir en Wix arreglado** frente a **pasar a Shopify** con una app de
personalización con vista previa (tipo Customily, Teeinblue o Zakeke). Criterios: velocidad en móvil,
configurador de foto, coste mensual, comisiones, integración con TikTok Shop / Meta / Google Shopping,
trabajo de migración y riesgo SEO. Si propones Shopify, monta antes una vista previa de la tienda con
el conector de Shopify para que yo la vea, y prepara las redirecciones 301 de todas las URLs actuales.

## Fase 2b — Oferta y precios (lo que aprendimos de Reino Unido y de la competencia)
- Producto estrella «Tu foto en unos calcetines» (modelo Super Socks) a 12,95-14,95 €, con packs de 2 y 3.
- Pack regalo con la misma foto en calcetín + taza + camiseta, y envío gratis desde ~35 € para obligar a
  comprar dos cosas. Revisar la camiseta a 17,50 € (es la más cara del mercado) o justificar el precio.
- Hora de corte y fecha límite de Navidad/Reyes visibles en toda la web.
- Abrir tienda también en Etsy y Amazon Handmade (como Solesmith) y una página para empresas/despedidas.
Preséntame la tabla de precios y márgenes (coste de la prenda sin imprimir + tinta + envío) antes de cambiar nada.

## Fase 3 — Rediseño para vender · agentes `disenador-tienda-pluton` + `critico-tienda-pluton`
Usa las habilidades `renovador-webs` (parte de las fotos y textos reales), `cro`, `copywriting`,
`design-taste-frontend`, `schema` y `rampstack-seo:seo-onpage`.
- Portada: gancho + producto estrella (calcetines con la cara/mascota) + precio + plazo + reseñas reales.
- Ficha ganadora: configurador «sube tu foto y mira cómo queda», packs (2 y 3 pares), envío y fecha de
  llegada, reseñas con foto, garantía «si no te gusta la impresión, lo repetimos», botón fijo abajo.
- Páginas por ocasión y persona: «regalos para mi novio», «para el padre», «para amantes de perros»,
  «despedidas de soltero», «empresas y equipos» (con el formulario de pedidos al por mayor).
- Objetivo de velocidad: LCP < 2,5 s en móvil, < 2 MB, < 70 peticiones.
Entrégame 2 propuestas de portada y ficha en móvil para elegir antes de construir.

## Fase 4 — Traer ventas · agentes `creador-contenido-pluton` + `vigia-competencia-pluton`
- Calendario de 4 semanas de Reels/TikTok por fechas que venden (habilidades `creador-de-shorts`,
  `analizador-youtube` para estudiar vídeos virales de la competencia).
- Campañas pequeñas de prueba en Meta y TikTok (habilidades `adspirer-ads-agent:adspirer-meta-ads` y
  `adspirer-ads-agent:adspirer-tiktok-ads`) y Google Shopping. Propón presupuesto y espera mi OK.
- Recogida de reseñas reales tras cada pedido (correo/WhatsApp a los 7 días) y fotos de clientes.
- Secuencia de correos (habilidad `marketing:email-sequence`): carrito abandonado, gracias + reseña,
  recordatorio de la próxima fecha.

## Fase 5 — Medir y mejorar cada semana
Informe visual corto: visitas, conversión, pedido medio, coste por venta por red, productos que más
venden y qué cambiar la semana siguiente. El agente `vigia-competencia-pluton` una vez al mes.

**Empieza por la Fase 1, punto 1: dime qué has encontrado y qué propones antes de tocar nada.**
