# Lista de URLs actuales de plutonlab.es y su destino propuesto en Shopify (para las 301 de la Fase 5)
import csv, unicodedata, re, pathlib
base = pathlib.Path(__file__).parent
def slug(s):
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode()
    s = re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")
    return re.sub(r"-1$", "", s)
LINEA = {"Camisetas": "camisetas", "Camisetas (niño)": "camisetas", "Tazas y botellas": "tazas-y-botellas",
         "Calcetines": "calcetines", "Hogar": "hogar", "Navidad": "navidad-y-reyes",
         "Navidad (diseño de camiseta)": "navidad-y-reyes"}
filas = []
for r in csv.DictReader(open(base / "productos.csv", encoding="utf-8-sig"), delimiter=";"):
    vieja = r["url_actual"]
    col = LINEA[r["linea"]]
    if r["accion_propuesta"] in ("retirar", "convertir en diseño") or r["estado_hoy"] == "agotado":
        nueva = f"/collections/{col}"
    else:
        nueva = f"/products/{slug(vieja.split('/')[-1])}"
    filas.append((vieja, nueva, "producto · " + r["accion_propuesta"]))
paginas = [("/", "/", "portada"), ("/catalogo", "/collections/all", "página"), ("/camisetas", "/collections/camisetas", "página"),
           ("/calcetines", "/collections/calcetines", "página"), ("/tazas-y-botellas", "/collections/tazas-y-botellas", "página"),
           ("/hogar-y-regalos", "/collections/hogar", "página"), ("/contacto", "/pages/contacto", "página"),
           ("/category/all-products", "/collections/all", "categoría (hoy da 404)"), ("/category/camisetas", "/collections/camisetas", "categoría (hoy da 404)"),
           ("/category/calcetines", "/collections/calcetines", "categoría (hoy da 404)"), ("/category/tazas", "/collections/tazas-y-botellas", "categoría (hoy da 404)"),
           ("/category/hogar", "/collections/hogar", "categoría (hoy da 404)")]
with open(base / "redirecciones-301.csv", "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f, delimiter=";"); w.writerow(["url_vieja", "url_nueva_shopify", "tipo"])
    for x in paginas + filas: w.writerow(x)
print(len(paginas) + len(filas), "direcciones")
