# Inventario de plutonlab.es — Fase 0 (7-dic-2026)

Sacado en Chrome como un cliente: páginas de línea, catálogo y mapa del sitio. Nada tocado en Wix.

## Archivos
- `productos.csv` — los 112 productos: dirección, nombre, línea, precio, tallas y colores, fotos, estado,
  marca ajena y acción propuesta. (Se regenera con `generar_csv.py`.)
- `redirecciones-301.csv` — las 124 direcciones actuales con su destino en la tienda nueva.

## Números
| Línea | Productos | Precio hoy |
|---|---|---|
| Camisetas adulto | 34 | 17,50 € (dos a 18 €) |
| Camisetas niño | 3 | 15,50 € |
| Tazas y botellas | 29 | 10-15 € (botellas 13 €) |
| Calcetines | 12 | 10 € (tres a 12,90 €) |
| Hogar | 8 | llavero 8 €, alfombrilla 15 €, cuadro 18 €, portarretratos 25 €, cojín 28 €, caja 32 €, reloj 35 €, álbum 45 € |
| Navidad: camiseta adulta / infantil con diseño | 2 | 19,90 € / 16,90 € |
| Navidad: «diseños» A01-A10 y N01-N10 dados de alta como productos a 0 € | 20 | 0 € |
| Navidad: puzzle, cojín, taza y camiseta vacíos | 4 | agotados, sin foto ni precio |

## Lo que hay que hacer con ellos
- **Retirar (17) por marca ajena** (comprobado mirando cada foto): Grinch Mode, Mickey con corona,
  One Piece dinámico, Superheroínas gamer (Las Supernenas), Pixel gamer y Minimal montaña (las dos son Mario),
  A02 y N09 «travieso» (imitan al Grinch), y las tazas Flork, Mickey, Minnie, Osos Amorosos, Beatles, KISS,
  «Con cariño» (imita Coca-Cola), serie favorita (Breaking Bad/Simpson) y anime (One Punch Man).
- **Revisar con Juan (7):** 4 de Navidad vacíos, «Hey Girl You Rock» sin foto, «Anime demonio rojo»
  (parece genérico) y «Get In Loser» (frase de película).
- **Convertir en diseños (18):** los A y N restantes no son productos sino diseños de la camiseta de Navidad.
- **Fusionar (1):** «LOVE gamer» y «LOVE gamer neón» usan la misma foto con distinto precio.
- **Mantener (69).**
- En la galería de portada «Nuestro trabajo» hay 2 fotos con camisetas de Dragon Ball y del Grinch: no se usan.

## Fallos nuevos que no estaban en la auditoría
- Las páginas de categoría de la tienda (`/category/...`) **también dan 404**, no solo las fichas.
- **Hogar no tiene tienda**: la página solo tiene texto («imágenes y precios provisionales»); sus 8 productos
  solo se ven en el carrusel del catálogo.
- **Fotos cambiadas:** en /camisetas, «Gato lunar» enseña la camiseta «Stay Wild Moon Child».
- Ningún producto tiene campo para subir foto ni para escribir frase: todo se personaliza por WhatsApp.
- Los colores de camiseta son 8 tonos pastel (blanco, rosa, azul cielo, verde menta, amarillo, lila,
  melocotón, gris) y las tallas solo S-XL (adulto) y 2-12 años (niño).
