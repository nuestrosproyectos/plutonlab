# Panel Creador: lo que ya está preparado en Shopify

Fecha: 7-dic-2026 · Tienda de prueba: [tienda-de-prueba].myshopify.com · **No se ha gastado nada.**
No se ha tocado el tema, ni las colecciones, ni las páginas, ni los precios o variantes.

## En una frase
Cada uno de los 71 productos ya «sabe» sobre qué artículo en blanco se imprime, qué tamaño se puede
imprimir y qué calidad mínima debe tener la foto del cliente. Cuando llegue el Panel Creador, solo
habrá que leer esos datos: no hará falta rehacer el catálogo.

## 1. Fichas nuevas dentro de cada producto (campos personalizados)
En el panel de Shopify, dentro de cada producto, abajo del todo, aparecen estos campos:

| Grupo | Campo | Qué guarda | Ejemplo |
|---|---|---|---|
| Lienzo | tipo | El artículo en blanco (el mismo código que `catalogo/lienzos.json`) | camiseta-adulto, calcetin, taza-325, pack |
| Lienzo | zona imprimible (mm) | Ancho y alto que se puede imprimir. «confirmada: no» = medida orientativa | 280 × 350 mm |
| Lienzo | resolución mínima (px) | Tamaño mínimo de la foto para que salga nítida | 1654 × 2067 px |
| Lienzo | coste en blanco (€) | Lo que cuesta el artículo sin imprimir, sin IVA. Solo donde hay fuente | calcetín 1,99 € · taza 1,62 € |
| Lienzo | material | Material del artículo | poliéster o con recubrimiento para sublimar |
| Lienzo | foto base | Foto del artículo en blanco para la vista previa | identidad/portada/categoria-camisetas.webp |
| Lienzo | estado | activo o previsto | activo |
| Panel | admite foto | Si el cliente puede subir su foto | sí, en los 71 |
| Panel | admite frase | Si el cliente puede escribir un nombre o frase | **vacío: lo decide Juan** |
| Panel | diseño de Plutón Lab | Qué diseño propio lleva (código de `catalogo/disenos.json`) | rock-con-lazo-rosa |

Todos son visibles para la web (menos el coste), así que el tema o una app los pueden leer.

## 2. Reparto de los 71 productos

| Lienzo | Productos |
|---|---|
| camiseta-adulto | 26 (incluida la camiseta adulta de Navidad) |
| calcetin | 13 |
| taza-325 | 13 |
| botella-acero | 4 |
| taza-3d | 3 |
| camiseta-nino | 2 (Silueta anime y camiseta infantil de Navidad) |
| taza-cuchara, cojin-40, reloj-pared, alfombrilla, portarretratos, cuadro-ceramico, caja-recuerdos, album, llavero | 1 cada uno |
| pack | 1 (pack regalo: guarda las medidas de calcetín, taza y camiseta a la vez) |

- **Con diseño de Plutón Lab enlazado:** 58 productos.
- **Sin diseño (es lo correcto):** los 8 de hogar (son «pon tu foto»), las 2 camisetas de Navidad (llevan
  9 diseños cada una como opción), calcetines con tu foto, taza con tu foto y el pack.
- **Puzzle:** existe como lienzo pero hoy no hay ningún producto de puzzle en la tienda.

## 3. Ficha general de cada lienzo («Lienzo», en Contenido → Metaobjetos)
Una tarjeta por artículo en blanco con todo lo de `catalogo/lienzos.json`: código, nombre, tipo, estado,
tallas, colores, zona imprimible, resolución mínima, material, foto base, coste, de dónde sale el coste y notas.

- **16 activos:** camiseta adulto y niño, taza 325 ml, taza 3D, taza con cuchara, botella, calcetín, cojín,
  puzzle, llavero, reloj, alfombrilla, portarretratos, cuadro cerámico, caja de recuerdos y álbum.
- **5 previstos (sin producto creado, nada publicado):** ropa interior, toalla, manta, delantal y bolsa.

Así, cuando Juan confirme una medida o un coste, se cambia en una sola tarjeta.

## 4. Cómo se usará cuando se active el panel

**Si se elige Teeinblue (la recomendación de `opciones.md`):**
1. Se instala la app en la tienda de prueba (prueba gratis) y se crea una plantilla por lienzo usando la
   zona imprimible y la foto base de su tarjeta.
2. La plantilla se asigna a todos los productos con el mismo «lienzo · tipo» (por ejemplo, los 13 calcetines).
3. La app avisa al cliente si su foto es más pequeña que la «resolución mínima».
4. El archivo de impresión llega con el pedido, con el tamaño exacto de la zona imprimible.

**Si se hace un panel propio:**
1. La ficha del producto lee «lienzo · tipo», busca su tarjeta y dibuja la foto del cliente sobre la foto base,
   dentro de la zona imprimible.
2. Si el producto tiene «diseño de Plutón Lab», lo carga como punto de partida; si «admite frase» está en sí,
   muestra la caja de texto.
3. Con el coste en blanco se puede calcular el margen de cada pedido.
4. Para lanzar una línea prevista (por ejemplo la toalla) basta con pasar su tarjeta a «activo» y crear el producto.

## 5. Lo que falta para que el panel funcione bien (pendiente de Juan)
1. Confirmar las medidas reales de impresión con sus plantillas (hoy todas están marcadas como orientativas).
2. Costes en blanco que faltan: camiseta, taza 3D, taza con cuchara, botella, cojín y el resto de hogar.
3. Fotos base que faltan: camiseta niño, tazas 3D y con cuchara, botella, puzzle, llavero, reloj, alfombrilla,
   portarretratos, cuadro, caja y álbum. Hoy apuntan a archivos de la carpeta del proyecto; habrá que subirlas a
   Shopify (Contenido → Archivos) cuando se active el panel.
4. Decidir en qué productos se puede escribir frase («admite frase»).
5. Los archivos originales de cada diseño en PNG sin fondo (`disenos.json` los tiene todos pendientes).

## Notas
- Nada del conector de Shopify se ha bloqueado: todas las operaciones estaban permitidas y no dieron errores.
- Comprobado al final: los 71 productos tienen lienzo y «admite foto»; 58 tienen diseño; existen las 21 tarjetas
  (16 activas + 5 previstas). Revisados a fondo: rock-con-lazo-rosa (camiseta), calcetines-con-tu-foto (calcetín),
  taza-3d-love (taza 3D) y pack-regalo-misma-foto (pack).
