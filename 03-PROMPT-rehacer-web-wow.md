# Prompt para rehacer plutonlab.es desde cero con efecto wow

## Léelo antes de lanzarlo: lo que hará y lo que decides tú

**Qué hará:** una tienda nueva de Plutón Lab que deje a quien entra con la boca abierta, que cargue rápido en el
móvil y en la que **cada producto se pueda comprar y pagar online**. Además, quedará preparada para añadir
más adelante el **Panel Creador**, donde el cliente diseñará su camiseta, taza, calcetines, cojín, ropa interior,
toalla… Ese panel no se construye ahora: solo se deja el hueco.

**Mi recomendación de plataforma (la decides tú en el paso 1):**

| Opción | Efecto wow | Compra y pago | Velocidad | Panel Creador futuro | Comentario |
|---|---|---|---|---|---|
| **A. Shopify con tema hecho a medida** ⭐ | Alto (animaciones propias) | Excelente: carrito, tarjeta, PayPal, Google/Apple Pay; Bizum con app | Buena si se cuida | Fácil: apps de personalización o panel propio | Lo que usan casi todas las tiendas de calcetines con foto. Cuota mensual + comisión por venta |
| B. Web propia hecha a mano + Shopify solo para cobrar | Máximo | Excelente (pago de Shopify) | La más rápida | El más flexible | Más trabajo de mantenimiento; cada cambio pasa por Claude |
| C. Seguir en Wix, rediseñado | Bajo-medio | Regular | Lenta (≥ 1,5 MB de programas que no se pueden quitar) | Limitado | Lo más barato a corto plazo, pero no da el wow ni la velocidad |

Comprueba en shopify.es el precio del plan antes de decidir (no lo pongo para no darte una cifra vieja).

**Momentos en los que Claude se parará a pedirte OK:**
1. Elegir plataforma (A, B o C).
2. Elegir entre 3 propuestas de portada en móvil (verás capturas antes de construir nada).
3. Presupuesto de créditos de Higgsfield para el vídeo de portada y las fotos (te dirá la cifra antes).
4. Crear la tienda de Shopify y dar de alta los pagos (eso lo haces tú; Claude no mete datos bancarios).
5. Cambiar el dominio plutonlab.es a la web nueva (último paso; la web vieja sigue funcionando hasta entonces).

**Tiempo orientativo:** 1-2 semanas de trabajo de Claude con tus revisiones. Nada se publica sin tu OK.

---

## EL PROMPT (copia desde aquí hasta el final)

Eres el director de un estudio de diseño web de primer nivel y vas a rehacer desde cero la tienda online de
**Plutón Lab** (plutonlab.es): regalos personalizados por sublimación con la foto o la frase del cliente
(camisetas, tazas, botellas, calcetines, cojines, puzzles, llaveros, relojes, cajas de recuerdos). Hoy está
en Wix, pesa ~8 MB, las fichas de producto dan error 404 y todo acaba en WhatsApp.

Habla siempre en español de España, sin tecnicismos. Hazme las preguntas de una en una, con tu propuesta
por defecto. Enséñame lo importante en un panel visual y deja el detalle detrás.

### Lee primero
`CLAUDE.md`, `00-PROYECTO.md`, `01-auditoria-web.md`, `investigacion/mercado-espana.md`,
`investigacion/caso-calcetines-uk.md` y la web actual www.plutonlab.es entera en Chrome (portada,
camisetas, tazas-y-botellas, calcetines, hogar-y-regalos, catálogo), como la vería un cliente.

### Los tres objetivos (por este orden de importancia)
1. **Vender:** que cualquier producto se pueda encontrar, personalizar (subir foto o frase), añadir al
   carrito y pagar online en menos de un minuto desde el móvil. **Cero enlaces rotos.**
2. **Efecto wow:** que quien entre desde TikTok o Instagram se quede con la boca abierta en los primeros
   3 segundos y quiera seguir bajando.
3. **Rápida:** en móvil 4G, lo principal visible en menos de 2,5 s, menos de 2 MB y menos de 70 archivos
   en la primera carga. El wow no puede romper esto: si una animación frena, se simplifica.

### Reglas que no se saltan
- Pídeme OK antes de: elegir plataforma, crear la tienda, gastar créditos o dinero, publicar o tocar el dominio.
- No metas contraseñas ni datos bancarios: eso lo hago yo.
- Comprueba todo en un navegador real, en móvil y en ordenador, antes de decir que funciona.
- Fotos y textos reales de Plutón Lab siempre que existan (logo, productos, diseños propios). La IA solo
  para lo que falte, y que no se note.
- Nada de marcas ajenas (One Piece, Disney/Mickey, Grinch, Flork, equipos de fútbol…): fuera del catálogo.
- Nada de reseñas, cifras ni clientes inventados.
- Nunca pongas enlaces de claude.ai en la web, las redes ni los anuncios.

### Equipo: agentes y habilidades que debes usar
**Agentes del proyecto** (`.claude/agents/`): `tecnico-tienda-pluton`, `disenador-tienda-pluton`,
`creador-contenido-pluton`, `vigia-competencia-pluton`, `critico-tienda-pluton`.
**Agentes de la fábrica de webs:** `recolector-identidad-negocios` (saca logo, colores, fotos y textos de la
web actual y las redes), `especialista-sector-negocios` (perfil del sector regalos personalizados),
`director-creativo-negocios` (3 direcciones creativas distintas), `copywriter-negocios` (todos los textos),
`productor-medios-negocios` (vídeo de portada y fotos con Higgsfield, con presupuesto aprobado),
`creador-webs-negocios` (construye) y `critico-calidad-negocios` (nota ≥ 8 o vuelve atrás).
**Habilidades:**
- Proceso: `superpowers:brainstorming`, `superpowers:writing-plans`, `superpowers:verification-before-completion`.
- Diseño y wow: `creador-webs`, `renovador-webs`, `top-design`, `design-taste-frontend`,
  `frontend-design`, `cinematic-scroll-storytelling`, `cinematic-gsap-lenis-motion-system`, `scroll-cinematic`,
  `gsap-core`, `gsap-scrolltrigger`, `gsap-timeline`, `gsap-performance`,
  `audit-suite:web-animation-design`, `audit-suite:make-interfaces-feel-better`.
- Vender: `cro`, `copywriting`, `marketing:brand-review`.
- Rápida y encontrable: `web-perf`, `schema`, `rampstack-seo:seo-technical`, `rampstack-seo:seo-onpage`,
  `ai-seo`.
- Revisión final: `audit-suite:full-audit`, `web-design-reviewer`.
- Tienda: el conector de Shopify y sus propias guías (lístalas y carga la que toque antes de usarlo).
Lanza en paralelo lo que no dependa de otra cosa (identidad, sector y textos a la vez).

### Fase 0 — Inventario (sin tocar nada)
1. Saca el catálogo completo de la web actual: los 112 productos del mapa del sitio con nombre, categoría,
   precio, variantes (talla, color), fotos y textos. Guárdalo en `catalogo/productos.csv`. Marca los que tienen
   marcas ajenas para retirarlos.
2. Lista todas las URLs actuales para hacer después las redirecciones 301 (que Google no pierda nada).
3. Recoge la identidad real con `recolector-identidad-negocios` y el perfil del sector con
   `especialista-sector-negocios`.
Entrégame un resumen de una pantalla y **pregúntame la plataforma (A, B o C)**, con tu recomendación.

### Fase 1 — Tres direcciones creativas (yo elijo)
`director-creativo-negocios` propone **3 direcciones de verdad distintas**, todas con la esencia de Plutón Lab
(logo del gato, «Tu idea, hecha realidad», tono cercano con humor). Ideas de partida, no obligatorias:
- **«La máquina de sublimar»:** al bajar, una foto del cliente entra en la plancha y sale estampada en un
  calcetín que gira en 3D; luego en una taza y en una camiseta.
- **«Universo Plutón»:** el planeta Plutón como hilo conductor; los productos orbitan y al bajar se acercan
  uno a uno, con estrellas y profundidad (parallax).
- **«Del móvil al regalo»:** un móvil sube una foto, la foto vuela y se convierte en el regalo que se
  abre dentro de una caja con lazo (la reacción al abrir el regalo es lo que más vende en TikTok).
Para cada una: captura de la portada en móvil y en ordenador, paleta, tipografía y el «momento wow».
**Espera a que yo elija.**

### Fase 2 — Construir la tienda
1. Si elijo Shopify: crea primero una **vista previa** con el conector de Shopify para que yo la vea; cuando
   dé el OK, creo yo la tienda y los pagos, y tú montas el tema a medida.
2. Carga el catálogo limpio. Cada producto con: precio con IVA, fotos, variantes, campo para subir foto o
   escribir frase, plazo de producción y envío, y botón «Añadir al carrito».
3. **Páginas:** portada wow, una por línea (Calcetines, Camisetas, Tazas y botellas, Hogar), páginas por
   ocasión (Para él, Para ella, Para el padre, Para la madre, Mascotas, Parejas, Navidad y Reyes,
   Despedidas, Empresas y equipos con el formulario de pedidos al por mayor), Cómo funciona, Envíos y plazos,
   Preguntas frecuentes, Contacto, y las legales (aviso legal, privacidad, cookies, condiciones de venta con
   el aviso de que lo personalizado no tiene devolución salvo defecto — arts. 97.1.m, 103.c y 120 TRLGDCU).
4. **Oferta** (de `00-PROYECTO.md`): calcetín con foto como producto estrella, packs de 2 y 3, pack regalo
   con la misma foto en calcetín + taza + camiseta, envío gratis desde ~35 €, hora de corte y fecha límite
   de Reyes. Enséñame la tabla de precios y márgenes antes de ponerlos.
5. **El wow, con cabeza:** el efecto fuerte en la portada y en las cabeceras de línea; las fichas y el
   carrito, limpios y rápidos. Animaciones que no se cargan hasta que hacen falta y que se apagan si el
   móvil pide menos movimiento. El vídeo de portada, ligero (bucle corto) y con imagen fija de respaldo.
6. Píxel de Meta, píxel de TikTok y Google Analytics 4 con evento de compra; banner de cookies que los
   bloquea hasta aceptar. Datos de producto para Google (precio, disponibilidad) y para Google Shopping.
7. Botón de WhatsApp como **ayuda**, no como único camino.

### Fase 3 — Dejar preparado el Panel Creador (no se construye ahora)
Más adelante habrá un **Panel Creador** donde el cliente diseñe en la web su producto (subir foto, recortar,
añadir texto, elegir plantilla y ver la vista previa en 3D o sobre foto real). Ahora solo deja la base para que
añadirlo no obligue a rehacer nada:
- Cada artículo en blanco definido como **«lienzo»**: tipo (camiseta, taza, botella, calcetín, cojín, ropa
  interior, toalla, puzzle…), tallas y colores, zona imprimible en milímetros, resolución mínima de la foto,
  foto de base para la vista previa y coste del artículo sin imprimir. Guárdalo en `catalogo/lienzos.json` y,
  si es Shopify, en los campos personalizados del producto.
- Los diseños de Plutón Lab separados del artículo (el mismo diseño sirve en calcetín, taza y camiseta).
- Un sitio reservado en el menú y en la ficha («Diséñalo tú — muy pronto») que hoy lleve al campo de subir foto.
- Un informe corto `panel-creador/opciones.md` comparando: app de personalización de Shopify (tipo Customily,
  Teeinblue o Zakeke) frente a panel propio. Coste, vista previa, cómo llega el archivo de impresión al taller.
- Nuevas líneas previstas: cojines, ropa interior, toallas, mantas, delantales, bolsas. Solo en `lienzos.json`,
  sin publicarlas.

### Fase 4 — Comprobar que TODO funciona
1. Un robot recorre todas las páginas y enlaces: **cero errores 404**. Listado en `medicion/enlaces.md`.
2. Compra de prueba completa de un producto de cada línea, en modo prueba de pagos, en móvil y en ordenador:
   personalizar → carrito → pago → correo de confirmación. Con capturas.
3. Velocidad medida (PageSpeed o Lighthouse en móvil) en portada, una línea y una ficha. Si no cumple
   (< 2,5 s, < 2 MB, < 70 archivos), se aligera hasta que cumpla.
4. `critico-tienda-pluton` y `critico-calidad-negocios`: nota ≥ 8 o vuelve atrás. `audit-suite:full-audit`
   al final.
5. Panel visual para mí: capturas, nota, velocidad antes → después, lista de enlaces comprobados.

### Fase 5 — Estreno (solo con mi OK)
1. Redirecciones 301 de todas las URLs viejas a las nuevas.
2. Cambio del dominio plutonlab.es a la web nueva y comprobación de que todo sigue funcionando.
3. Alta en Google Search Console con el mapa del sitio nuevo y en Google Merchant Center.
4. Dejar la web de Wix sin publicar (no borrarla) durante un mes por si hay que volver atrás.

**Empieza por la Fase 0 y no toques nada hasta enseñarme el inventario y preguntarme la plataforma.**
