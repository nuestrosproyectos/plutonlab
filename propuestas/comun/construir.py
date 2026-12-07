# Construye el catálogo real común para las 3 demos: fotos ligeras, máscaras de color de camisetas y datos.
import csv, json, re, unicodedata, pathlib
import numpy as np
from PIL import Image, ImageFilter
R = pathlib.Path(__file__).resolve().parents[2]          # carpeta PlutonLab
OUT = pathlib.Path(__file__).resolve().parent
IMG = OUT / "img"; IMG.mkdir(exist_ok=True)
FOTOS = R / "identidad" / "productos"
LADO = 480
RECORTE_IZQ = {"gatos-y-gaming-1": 0.17}

def slug(s):
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode()
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")

indice = {}
for f in FOTOS.rglob("*"):
    if f.is_file() and not f.parent.name.startswith("_"):
        indice[slug(f.stem)] = f

ALIAS = {"love-gamer-neon": "love-gamer"}
def foto(url):
    s = slug(url.split("/")[-1])
    return indice.get(s) or indice.get(ALIAS.get(s, ""))

def guardar(src, nombre):
    im = Image.open(src).convert("RGB"); im.thumbnail((LADO, LADO), Image.LANCZOS)
    im.save(IMG / f"{nombre}.webp", quality=72, method=6)
    return im

def mascara(im, nombre):
    """Silueta de la camiseta: todo lo que no es el fondo crema conectado con el borde."""
    a = np.asarray(im).astype(np.int16)
    r, g, b = a[..., 0], a[..., 1], a[..., 2]
    calidez = (r + g) / 2 - b
    brillo = (r + g + b) / 3
    sat = a.max(-1) - a.min(-1)
    cand = (calidez > 5) & (brillo > 140) & (sat < 45)
    seed = np.zeros_like(cand); seed[0, :] = seed[-1, :] = seed[:, 0] = seed[:, -1] = True
    reg = seed & cand
    candi = Image.fromarray((cand * 255).astype(np.uint8))
    for _ in range(400):
        d = np.asarray(Image.fromarray((reg * 255).astype(np.uint8)).filter(ImageFilter.MaxFilter(5))) > 0
        nuevo = d & cand
        if (nuevo == reg).all(): break
        reg = nuevo
    camiseta = ~reg
    m = Image.fromarray((camiseta * 255).astype(np.uint8))
    m = m.filter(ImageFilter.MinFilter(3)).filter(ImageFilter.MaxFilter(3)).filter(ImageFilter.GaussianBlur(0.8))
    if nombre in RECORTE_IZQ:  # p. ej. la escalera blanca de la foto con modelo
        from PIL import ImageDraw
        ImageDraw.Draw(m).rectangle([0, 0, int(m.width * RECORTE_IZQ[nombre]), m.height], fill=0)
    rgba = Image.new("RGBA", m.size, (255, 255, 255, 0)); rgba.putalpha(m)
    rgba.save(IMG / f"{nombre}-m.png", optimize=True)
    return m

LINEAS = {"Calcetines": "calcetines", "Camisetas": "camisetas", "Camisetas (niño)": "camisetas",
          "Tazas y botellas": "tazas", "Hogar": "hogar"}
EXCLUIR = {"gato-lunar-1": "la foto es la de Stay Wild Moon Child", "love-gamer": "duplicado de LOVE gamer neón"}
COLORES = [["Blanco", "#FFFFFF"], ["Rosa pastel", "#F4C2C2"], ["Azul cielo", "#BDE0FE"], ["Verde menta", "#B7E4C7"],
           ["Amarillo pastel", "#FDFD96"], ["Lila", "#C8A2C8"], ["Melocotón", "#FFDAB9"], ["Gris claro", "#D3D3D3"]]
cat = {k: [] for k in ["calcetines", "camisetas", "tazas", "hogar", "navidad"]}
disenos = {"adulto": [], "nino": []}
faltan = []
for row in csv.DictReader(open(R / "catalogo" / "productos.csv", encoding="utf-8-sig"), delimiter=";"):
    url = row["url_actual"].split("/")[-1]; s = slug(url)
    acc, lin = row["accion_propuesta"], row["linea"]
    if s in EXCLUIR: continue
    if acc == "convertir en diseño":
        f = foto(url)
        if not f: faltan.append(url); continue
        guardar(f, s)
        nombre = re.sub(r"^[AN]\d+\s+", "", row["nombre"].split(" · ")[0])
        disenos["adulto" if "adulto" in s else "nino"].append({"id": s, "nombre": nombre, "codigo": row["nombre"][:3]})
        continue
    if acc != "mantener" or lin not in LINEAS: continue
    f = foto(url)
    if not f: faltan.append(url); continue
    im = guardar(f, s)
    p = {"id": s, "nombre": row["nombre"], "precio": float(row["precio_eur_iva_incl"].replace(",", ".")) if row["precio_eur_iva_incl"] else None}
    if LINEAS[lin] == "camisetas":
        nino = lin.endswith("(niño)")
        p["tallas"] = ["2-4", "4-6", "6-8", "8-10", "10-12"] if nino else ["S", "M", "L", "XL"]
        p["publico"] = "niño" if nino else "adulto"
        mascara(im, s); p["mascara"] = True
    cat[LINEAS[lin]].append(p)
# Navidad: las dos camisetas reales con sus diseños (sus fotos en la web están cambiadas: usamos un diseño)
cat["navidad"] = [
    {"id": "camiseta-adulta-navidad", "nombre": "Camiseta adulta de Navidad", "precio": 19.9, "disenos": disenos["adulto"], "tallas": ["S", "M", "L", "XL"]},
    {"id": "camiseta-infantil-navidad", "nombre": "Camiseta infantil de Navidad", "precio": 16.9, "disenos": disenos["nino"], "tallas": ["2-4", "4-6", "6-8", "8-10", "10-12"]},
]
datos = {"fecha": "2026-12-07", "colores_camiseta": COLORES, "lineas": [
    {"id": "calcetines", "titulo": "Calcetines", "intro": "Suavidad técnica y estampados exclusivos creados para destacar en cada paso. Elige un diseño de colección o créalo a tu medida.", "tipos": ["Tobilleros", "Media caña", "Altos", "Deportivos"], "productos": cat["calcetines"]},
    {"id": "camisetas", "titulo": "Camisetas", "intro": "Diseños propios de Plutón Lab, hechos por encargo. Elige tu favorito y el color, o cuéntanos tu idea y la preparamos para ti.", "productos": cat["camisetas"]},
    {"id": "tazas", "titulo": "Tazas y botellas", "intro": "Tazas de cerámica con nuestros diseños, perfectas para regalar o para tus mañanas. Botellas de acero resistentes y reutilizables que te acompañan a cualquier parte.", "productos": cat["tazas"]},
    {"id": "hogar", "titulo": "Hogar", "intro": "Detalles únicos para decorar tu casa y regalar, diseñados a tu medida.", "productos": cat["hogar"]},
    {"id": "navidad", "titulo": "Navidad y Reyes", "intro": "Camisetas navideñas para toda la familia: elige el diseño y la talla.", "productos": cat["navidad"]},
]}
(OUT / "catalogo-datos.js").write_text("window.PLUTON_CAT=" + json.dumps(datos, ensure_ascii=False) + ";\n", encoding="utf-8")
for l in datos["lineas"]: print(l["titulo"], len(l["productos"]))
print("diseños navidad:", len(disenos["adulto"]), len(disenos["nino"]), "| sin foto:", faltan)
