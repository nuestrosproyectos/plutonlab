# Plutón Lab — Proyecto «que la web venda sola»

Creado el 7 de diciembre de 2026. Estado: **estudio hecho, nada tocado en la web todavía.**

## En una frase
La web es bonita, pero hoy **no puede vender**: las fichas de producto dan error 404, no se ven precios,
todo acaba en WhatsApp y la página pesa ~8 MB. Primero se arregla eso; después se copia el modelo de
las tiendas británicas de calcetines con foto (Super Socks, Solesmith).

## Lo que dicen los números (detalle y fuentes en `investigacion/`)
- Venta online de artículos de regalo en España: ~432 M€ en 2025, +82 % sobre 2024 (Interempresas citando a
  la CNMC; no comprobado en la CNMC).
- Navidad: ~75 % del gasto en personalizados (encuesta de 2020). 370 € por persona en regalos de Navidad y Reyes (OCU).
- Precios de la competencia: taza 4,95-13,99 €; camiseta 13,90-15,90 €; calcetín con cara 10,95-14 €.
  **Plutón Lab:** camiseta 17,50 € (la más cara), taza ~13 € (franja alta), calcetines ~10 € (barato).
- Coste de la prenda o taza sin imprimir: taza 1,39 €, calcetín 1,99 € (Brildor). Imprimir en casa deja
  mucho más margen que encargarlo a Printful.
- Anuncios: una compra por Meta cuesta de media ~39 $ (en diciembre ~72 $). **Con pedidos de 10-17 € no
  salen las cuentas**: hay que subir el pedido medio con packs, empresas, despedidas y clientes que repiten.

## El caso de Reino Unido (el que más se parece)
**Super Socks** («tu cara en unos calcetines»): dice haber vendido más de 500.000 calcetines (dato suyo),
6.714 reseñas en Trustpilot (4,4), 18,99 £ el par, entrega al día siguiente si pides antes de las 13:00,
puesto en Selfridges.
**Solesmith** (Lauren Dorling, 2014): empezó en una habitación de casa, más de 75.000 clientes en 2017,
imprime bajo pedido, vende también en marketplaces, envío gratis desde 30 £.

## Decisiones propuestas (pendientes del OK de Juan)
1. **Producto estrella:** «Tu foto en unos calcetines» a 12,95-14,95 € (hoy ~10 €), packs de 2 y 3.
2. **Pack regalo con la misma foto** (calcetín + taza + camiseta) para subir el pedido medio a más de 35 €.
3. **Hora de corte y fecha límite** visibles («Pide antes de las 12:00 y sale hoy», «Último día para Reyes»).
4. **Reseñas reales con foto** pidiéndolas tras cada pedido; quitar las estrellas vacías.
5. **Plataforma:** arreglar Wix ya (Fase 1) y estudiar el paso a Shopify con configurador de foto (Fase 2).
6. **Canales:** TikTok/Reels a diario + Etsy y Amazon Handmade + empresas/despedidas; anuncios pequeños solo
   cuando haya packs y píxeles.
7. **Legal:** retirar diseños con marcas ajenas; avisar antes de comprar de que lo personalizado no se puede
   devolver (art. 103.c y 97.1.m TRLGDCU), manteniendo la garantía por defectos.

## Decisión de Juan (7-dic-2026)
Tiene acceso a Wix, pero quiere **rehacer la web desde cero con efecto wow**, con todas las compras
funcionando y preparada para un futuro **Panel Creador** (camisetas, tazas, calcetines, cojines, ropa interior,
toallas…). El panel se deja para después. Prompt para leer antes de lanzar: `03-PROMPT-rehacer-web-wow.md`.
Pendiente: que Juan lo lea y elija plataforma (recomendada: Shopify con tema a medida).

## Archivos
- `03-PROMPT-rehacer-web-wow.md` (el que manda ahora) · `01-auditoria-web.md` · `02-PROMPT-mejora-web.md` · `investigacion/mercado-espana.md` ·
  `investigacion/caso-calcetines-uk.md` · agentes en `.claude/agents/`.

## Avance del rehacer en Shopify (7-dic-2026)
- **Fase 0 hecha:** `catalogo/productos.csv` (112; 69 se quedan, 17 fuera por marcas ajenas, 18 son diseños de Navidad),
  `catalogo/redirecciones-301.csv` (124), `identidad/` (logos, 106 fotos, colores, tono), `perfil-sector.md`. Panel: `informe/fase0.html`.
- **Base del Panel Creador adelantada:** `catalogo/lienzos.json` (21 artículos en blanco, 5 futuros), `catalogo/disenos.json` (78 diseños),
  `panel-creador/opciones.md` (recomendado: Teeinblue con piloto de calcetines).
- **Fase 1 en espera de Juan:** 3 portadas de muestra en `propuestas/1-3` (Taller dorado, Abre la caja, Órbita). Panel: `informe/fase1.html`.
  Recomendada: 2 «Abre la caja» + probador de foto de la 1.
- Pendiente de Juan: elegir portada; luego tabla de precios, datos legales (NIF, dirección, correo), plazos y envío, foto real del calcetín con caras.

## Fase 1 cerrada y Fase 2 empezada (7-dic-2026)
- **Juan eligió la portada 2 «Abre la caja»** (+ probador de foto de la 1 en la ficha). Lleva efecto de entrada, catálogo real
  (68 productos, camisetas teñidas en sus 8 colores, `propuestas/comun/`) y vídeo con la marca impresa en la caja (Higgsfield API).
- **Tienda de prueba Shopify** creada con el conector (España, EUR, tema «Base» de Shopify). Hay que cambiar la zona horaria a Madrid.
  La tienda antigua conectada a la cuenta de Shopify de Juan está bloqueada por facturación: no se toca.
- **Pendiente de Juan:** aprobar la tabla de precios (`informe/precios.html`) y darnos coste real de camiseta, botella, taza 3D, tinta y envío.

## En pausa (9-dic-2026, a petición de Juan)
Tienda guardada en la cuenta de Juan, en español, hora de Madrid, «12,95 €», aviso de cookies en barra abajo,
portada nueva (crítico 7,5/10). Al retomar, por este orden: 1) datos legales de Juan (titular, NIF, domicilio,
correo; lista en `propuestas/legal-informe.md`), 2) elegir plan (lo hace Juan), 3) pagos en modo prueba y compra
de prueba, 4) velocidad («Iniciar sesión con Shop»), 5) dominio plutonlab.es solo con OK. Detalle en `medicion/registro.md`.
