# Genera los lotes de carga a Shopify (productSet) desde catalogo/productos.csv con los precios aprobados por Juan el 7-dic-2026
import csv, json, re, unicodedata, pathlib
B = pathlib.Path(__file__).resolve().parent; R = B.parents[1]
def slug(s):
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode()
    return re.sub(r"-1$", "", re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-"))
def img(url, name):  # Wix devuelve una versión de 2000 px en JPG
    return f"{url}/v1/fit/w_2000,h_2000,q_90/{name}.jpg"
PRECIO = {"Calcetines": "10.95", "Camisetas": "16.95", "Camisetas (niño)": "14.95"}
TAZA_ESPECIAL = {"taza-cuchara", "taza-3d-ovejillas-musicales", "taza-3d-pajarillos", "taza-3d-love"}
OCASION = {
 "parejas": ["calcetines-pareja-animada","pareja-nupcial","menique-prometido","taza-recuerdo-nuestra-boda","taza-san-valentin","taza-3d-love","love-gamer-neon"],
 "mascotas": ["calcetines-mascota","primer-plano-de-perro","taza-de-perritos-y-corazones","gato-y-cafe","gatos-y-gaming","rock-n-roll-cat","gato-rockero-sarcastico"],
 "para-ella": ["chica-entre-libros","rock-con-lazo-rosa","stay-wild-moon-child","calcetines-florales","taza-hojas-otono","avion-entre-flores","taza-frase-motivadora"],
 "para-el": ["dragon-gamer","esqueleto-gamer","mando-arcoiris","teclado-arcoiris","auriculares-coloridos","calcetines-gym","read-lift-repeat","freedom-rocks","samurai-lunar","rock-neon"],
 "mama": ["taza-vibrante-para-la-mejor-abuela","cojin-decorativo-personalizado","portarretratos-sublimado-madera","album-fotos-personalizado","caja-recuerdos-memorabilia","reloj-pared-sublimable"],
 "papa": ["taza-cuchara","botella-acero-inox-tu-nombre","llavero-personalizado-sublimacion","mousepad-ergonomico-textil","taza-brown-sugar"],
}
DESC = {
 "Calcetines": "<p>Calcetines con diseño propio de Plutón Lab, impresos por sublimación en nuestro taller. Suavidad técnica y colores que no se van con los lavados.</p>",
 "Camisetas": "<p>Camiseta con diseño propio de Plutón Lab, impresa por sublimación en nuestro taller. Elige talla y color.</p>",
 "Camisetas (niño)": "<p>Camiseta infantil con diseño propio de Plutón Lab, impresa por sublimación en nuestro taller. Elige talla y color.</p>",
 "Tazas y botellas": "<p>Personalizada por sublimación en nuestro taller, con un diseño de Plutón Lab o con tu nombre, tu frase o tu foto.</p>",
 "Hogar": "<p>Detalle para casa personalizado por sublimación con tu foto o tu frase. Lo preparamos a mano en nuestro taller.</p>",
}
TYPE = {"Calcetines":"Calcetines","Camisetas":"Camiseta","Camisetas (niño)":"Camiseta","Tazas y botellas":"Taza","Hogar":"Hogar"}
LINEA = {"Calcetines":"calcetines","Camisetas":"camisetas","Camisetas (niño)":"camisetas","Tazas y botellas":"tazas-y-botellas","Hogar":"hogar"}
SALTAR = {"gato-lunar","love-gamer","auriculares-coloridos"}  # foto cambiada, duplicado, ya creado
V = lambda name, opt, price: {"optionValues":[{"optionName":opt,"name":name}],"price":price,"inventoryPolicy":"CONTINUE","inventoryItem":{"tracked":False}}
def uno(price): return {"productOptions":[{"name":"Title","values":[{"name":"Default Title"}]}],"variants":[V("Default Title","Title",price)]}
def tallas(vals, price): return {"productOptions":[{"name":"Talla","position":1,"values":[{"name":v} for v in vals]}],"variants":[V(v,"Talla",price) for v in vals]}
productos = []; camisetas = []
for r in csv.DictReader(open(R/"catalogo"/"productos.csv", encoding="utf-8-sig"), delimiter=";"):
    if r["accion_propuesta"] != "mantener" or r["linea"] not in LINEA: continue
    h = slug(r["url_actual"].split("/")[-1])
    if h in SALTAR: continue
    lin = r["linea"]; fotos = r["fotos_wix"].split()
    if lin == "Tazas y botellas":
        price = "14.95" if (h in TAZA_ESPECIAL or h.startswith("botella")) else "10.95"
    elif lin == "Hogar":
        price = f"{float(r['precio_eur_iva_incl'].replace(',', '.')):.2f}"
    else: price = PRECIO[lin]
    tags = ["linea:" + LINEA[lin]] + ["ocasion:" + o for o, hs in OCASION.items() if h in hs]
    if lin == "Camisetas (niño)": tags.append("ninos")
    p = {"title": r["nombre"], "handle": h, "vendor": "Plutón Lab", "productType": TYPE[lin], "status": "ACTIVE",
         "tags": tags, "descriptionHtml": DESC[lin],
         "files": [{"originalSource": img(u, h), "contentType": "IMAGE", "alt": r["nombre"]} for u in fotos[:3]]}
    if lin.startswith("Camisetas"):
        p.update(tallas(["2-4","4-6","6-8","8-10","10-12"] if "niño" in lin else ["S","M","L","XL"], price)); camisetas.append(h)
    else: p.update(uno(price))
    productos.append(p)
W = "https://static.wixstatic.com/media/"
# Navidad: dos camisetas con 9 diseños cada una
nav = {"adulto": [], "nino": []}
for r in csv.DictReader(open(R/"catalogo"/"productos.csv", encoding="utf-8-sig"), delimiter=";"):
    if r["accion_propuesta"] == "convertir en diseño":
        nav["adulto" if "Adulto" in r["nombre"] else "nino"].append((r["nombre"].split(" · ")[0], r["fotos_wix"].split()[0]))
for k, titulo, h in (("adulto","Camiseta adulta de Navidad","camiseta-adulta-navidad"),("nino","Camiseta infantil de Navidad","camiseta-infantil-navidad")):
    dis = nav[k]
    productos.append({"title": titulo, "handle": h, "vendor": "Plutón Lab", "productType": "Camiseta", "status": "ACTIVE",
        "tags": ["linea:camisetas","ocasion:navidad"] + (["ninos"] if k=="nino" else []),
        "descriptionHtml": "<p>Camiseta navideña con uno de nuestros diseños propios. Elige el diseño y la talla: la imprimimos en el taller.</p>",
        "files": [{"originalSource": img(u, slug(n)), "contentType": "IMAGE", "alt": n} for n, u in dis],
        "productOptions": [{"name":"Diseño","position":1,"values":[{"name":n} for n,_ in dis]}],
        "variants": [V(n,"Diseño","17.95") for n,_ in dis]})
    camisetas.append(h)
# Productos nuevos de la oferta
SOCK = W + "b2cbaf_c3a1f871ba0444409ac7c9b9da50920d~mv2.png"
TAZA = W + "b2cbaf_c6880ed9669c4221b5d296c16c718947~mv2.jpg"
PERRO = W + "b2cbaf_6ea99e024d03437cb0ac130bc9408813~mv2.webp"
productos.append({"title": "Calcetines con tu foto", "handle": "calcetines-con-tu-foto", "vendor": "Plutón Lab", "productType": "Calcetines", "status": "ACTIVE",
  "tags": ["linea:calcetines","personalizado","estrella","ocasion:parejas","ocasion:mascotas","ocasion:despedidas-empresas","ocasion:papa","ocasion:mama","ocasion:para-el","ocasion:para-ella"],
  "descriptionHtml": "<p>Tu cara, la de tu pareja o la de tu perro en unos calcetines. Sube la foto desde el móvil: una persona la revisa antes de imprimir y te avisamos si no sale bien.</p>",
  "files": [{"originalSource": img(SOCK, "calcetines-con-tu-foto"), "contentType": "IMAGE", "alt": "Calcetines con caras de una pareja impresas"}],
  "productOptions": [{"name":"Pack","position":1,"values":[{"name":"1 par"},{"name":"2 pares"},{"name":"3 pares"}]}],
  "variants": [V("1 par","Pack","12.95"), V("2 pares","Pack","22.95"), V("3 pares","Pack","31.95")]})
productos.append({"title": "Taza con tu foto", "handle": "taza-con-tu-foto", "vendor": "Plutón Lab", "productType": "Taza", "status": "ACTIVE",
  "tags": ["linea:tazas-y-botellas","personalizado","ocasion:parejas","ocasion:mama","ocasion:papa","ocasion:mascotas"],
  "descriptionHtml": "<p>Taza blanca de cerámica con tu foto o tu frase. Apta para lavavajillas.</p>",
  "files": [{"originalSource": img(TAZA, "taza-con-tu-foto"), "contentType": "IMAGE", "alt": "Taza blanca con una foto impresa"}], **uno("12.95")})
productos.append({"title": "Pack regalo misma foto: calcetines + taza + camiseta", "handle": "pack-regalo-misma-foto", "vendor": "Plutón Lab", "productType": "Pack", "status": "ACTIVE",
  "tags": ["linea:packs","personalizado","estrella","ocasion:navidad","ocasion:parejas","ocasion:papa","ocasion:mama"],
  "descriptionHtml": "<p>La misma foto en tres regalos: unos calcetines, una taza y una camiseta. Sale más barato que por separado y el envío va gratis.</p>",
  "files": [{"originalSource": img(SOCK,"pack-calcetines"),"contentType":"IMAGE","alt":"Calcetines con foto"},
            {"originalSource": img(TAZA,"pack-taza"),"contentType":"IMAGE","alt":"Taza con foto"},
            {"originalSource": img(PERRO,"pack-camiseta"),"contentType":"IMAGE","alt":"Camiseta con foto"}],
  **tallas(["S","M","L","XL"], "36.95")})
MUT = "mutation(" + ",".join(f"$a{i}:ProductSetInput!" for i in range(6)) + "){" + "".join(f"p{i}:productSet(input:$a{i},synchronous:true){{product{{id handle}}userErrors{{field message}}}}" for i in range(6)) + "}"
n = 0
for k in range(0, len(productos), 6):
    lote = productos[k:k+6]
    q = "mutation(" + ",".join(f"$a{i}:ProductSetInput!" for i in range(len(lote))) + "){" + "".join(f"p{i}:productSet(input:$a{i},synchronous:true){{product{{id handle}}userErrors{{field message}}}}" for i in range(len(lote))) + "}"
    json.dump({"query": q, "variables": {f"a{i}": p for i, p in enumerate(lote)}}, open(B/f"lote-{n:02d}.json","w",encoding="utf-8"), ensure_ascii=False, separators=(",",":"))
    n += 1
json.dump({"camisetas_para_colores": camisetas, "total": len(productos)+1}, open(B/"resumen.json","w",encoding="utf-8"), ensure_ascii=False, indent=1)
print(len(productos), "productos en", n, "lotes;", len(camisetas), "camisetas (", camisetas[-3:], ")")
