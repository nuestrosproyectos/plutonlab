# Lienzos (artículos en blanco) y biblioteca de diseños propios, base del futuro Panel Creador.
# Las medidas de zona imprimible son ORIENTATIVAS: Juan las confirma con sus plantillas reales.
import csv, json, re, unicodedata, pathlib
base = pathlib.Path(__file__).parent
PPP = 150  # resolución mínima aceptable para sublimar; ideal 300
def px(mm): return round(mm / 25.4 * PPP)
PASTEL = ["blanco", "rosa", "azul cielo", "verde menta", "amarillo", "lila", "melocotón", "gris"]
def L(id, tipo, nombre, estado, ancho, alto, tallas=None, colores=None, coste=None, fuente_coste=None, foto=None, notas=""):
    return {"id": id, "tipo": tipo, "nombre": nombre, "estado": estado,
            "tallas": tallas or [], "colores": colores or ["blanco"],
            "zona_imprimible_mm": {"ancho": ancho, "alto": alto, "confirmada": False},
            "resolucion_minima_px": {"ancho": px(ancho), "alto": px(alto), "ppp": PPP},
            "material": "poliéster o con recubrimiento para sublimar",
            "foto_base_vista_previa": foto,
            "coste_sin_imprimir_eur": coste, "fuente_coste": fuente_coste, "notas": notas}
lienzos = [
 L("camiseta-adulto", "camiseta", "Camiseta adulto", "activo", 280, 350, ["S","M","L","XL"], PASTEL, foto="identidad/portada/categoria-camisetas.webp", notas="falta precio de la camiseta en blanco; ¿añadir XXL?"),
 L("camiseta-nino", "camiseta", "Camiseta niño", "activo", 200, 250, ["2-4","4-6","6-8","8-10","10-12"], PASTEL),
 L("taza-325", "taza", "Taza blanca 325 ml", "activo", 200, 85, coste=1.62, fuente_coste="Brildor: taza 1,39 € + caja 0,23 € sin IVA (investigacion/mercado-espana.md)", foto="identidad/portada/categoria-tazas-y-botellas.webp"),
 L("taza-3d", "taza", "Taza 3D / con relieve", "activo", 200, 85, notas="hay 3 productos «Taza 3D»; confirmar qué artículo es"),
 L("taza-cuchara", "taza", "Taza con cuchara", "activo", 200, 85),
 L("botella-acero", "botella", "Botella de acero inoxidable", "activo", 180, 80, notas="confirmar capacidad"),
 L("calcetin", "calcetín", "Par de calcetines", "activo", 100, 380, ["talla única (confirmar)"], coste=1.99, fuente_coste="Brildor desde 1,99 € el par sin IVA (investigacion/mercado-espana.md)", foto="identidad/portada/categoria-calcetines.webp", notas="medida por calcetín y por cara; se imprimen los dos"),
 L("cojin-40", "cojín", "Cojín 40 × 40 cm", "activo", 380, 380, foto="identidad/portada/categoria-hogar.webp"),
 L("puzzle", "puzzle", "Puzzle", "activo", 270, 190, notas="confirmar tamaño y número de piezas"),
 L("llavero", "llavero", "Llavero", "activo", 45, 30),
 L("reloj-pared", "reloj", "Reloj de pared", "activo", 280, 280),
 L("alfombrilla", "alfombrilla", "Alfombrilla de ratón", "activo", 220, 180),
 L("portarretratos", "portarretratos", "Portarretratos de madera", "activo", 150, 200),
 L("cuadro-ceramico", "cuadro", "Cuadro cerámico", "activo", 150, 200),
 L("caja-recuerdos", "caja", "Caja de recuerdos (tapa)", "activo", 200, 200),
 L("album", "álbum", "Álbum de fotos (portada)", "activo", 210, 297),
 # Líneas previstas: solo aquí, sin publicar
 L("ropa-interior", "ropa interior", "Calzoncillo / braga con foto", "previsto", 250, 300, ["S","M","L","XL"], notas="Super Socks vende calzoncillos con cara a ~23 £"),
 L("toalla", "toalla", "Toalla de playa/baño", "previsto", 700, 1400),
 L("manta", "manta", "Manta de foto", "previsto", 1270, 1520),
 L("delantal", "delantal", "Delantal", "previsto", 500, 600),
 L("bolsa", "bolsa", "Bolsa de tela", "previsto", 350, 400),
]
TIPO = {"Camisetas": ["camiseta-adulto","calcetin","taza-325","cojin-40"], "Camisetas (niño)": ["camiseta-nino","taza-325"],
        "Tazas y botellas": ["taza-325","botella-acero"], "Calcetines": ["calcetin","taza-325","cojin-40"],
        "Navidad (diseño de camiseta)": ["camiseta-adulto","camiseta-nino","taza-325","calcetin"]}
def slug(s):
    s = unicodedata.normalize("NFKD", s).encode("ascii","ignore").decode()
    return re.sub(r"[^a-z0-9]+","-",s.lower()).strip("-")
disenos = []
for r in csv.DictReader(open(base/"productos.csv", encoding="utf-8-sig"), delimiter=";"):
    if r["accion_propuesta"] not in ("mantener","convertir en diseño","fusionar") or r["linea"] not in TIPO: continue
    if "personalizada — Navidad" in r["nombre"]: continue
    disenos.append({"id": slug(r["nombre"]), "nombre": r["nombre"], "de_donde_sale": r["url_actual"],
                    "imagen_actual": (r["fotos_wix"].split() or [None])[0],
                    "sirve_para": TIPO[r["linea"]], "archivo_original": None,
                    "nota": "falta el archivo del diseño sin la prenda (PNG con fondo transparente) — pedírselo a Juan"})
json.dump({"version": 1, "fecha": "2026-12-07",
           "aviso": "Medidas orientativas: Juan las confirma con sus plantillas. Costes solo donde hay fuente.",
           "lienzos": lienzos}, open(base/"lienzos.json","w",encoding="utf-8"), ensure_ascii=False, indent=2)
json.dump({"version": 1, "fecha": "2026-12-07", "disenos": disenos}, open(base/"disenos.json","w",encoding="utf-8"), ensure_ascii=False, indent=2)
print(len(lienzos), "lienzos ·", sum(l["estado"]=="previsto" for l in lienzos), "previstos ·", len(disenos), "diseños")
