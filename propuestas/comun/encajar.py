# Encaja el catálogo real común en una demo: sustituye una sección y enlaza el menú.
import re, sys, pathlib, json
def encajar(html_path, seccion_id, vars_css, menu, extra_reemplazos=()):
    p = pathlib.Path(html_path); s = p.read_text(encoding="utf-8")
    if 'id="tienda"' in s:
        s = re.sub(r'<section id="tienda".*?</section>', '@@TIENDA@@', s, flags=re.S)
    else:
        m = re.search(r'<section[^>]*id="%s"[^>]*>.*?</section>' % re.escape(seccion_id), s, flags=re.S)
        if not m: sys.exit("no encuentro la sección " + seccion_id)
        s = s[:m.start()] + '@@TIENDA@@' + s[m.end():]
    estilo = ";".join(f"{k}:{v}" for k, v in vars_css.items())
    tienda = (f'<section id="tienda" class="pc" data-base="../comun/" data-accion="#inicio" style="{estilo}">'
              '<noscript><p>El catálogo necesita JavaScript.</p></noscript></section>')
    s = s.replace('@@TIENDA@@', tienda)
    for viejo, nuevo in list(menu) + list(extra_reemplazos):
        s = s.replace(viejo, nuevo)
    s = s.replace('<link rel="stylesheet" href="../comun/catalogo.css" media="print" onload="this.media=\'all\'">', '')
    s = s.replace('</head>', '<link rel="stylesheet" href="../comun/catalogo.css" media="print" onload="this.media=\'all\'">\n</head>', 1)
    if '../comun/catalogo.js' not in s:
        s = s.replace('</body>', '<script src="../comun/catalogo-datos.js" defer></script>\n<script src="../comun/catalogo.js" defer></script>\n</body>', 1)
    p.write_text(s, encoding="utf-8"); print("encajado en", p)
if __name__ == "__main__":
    cfg = json.loads(pathlib.Path(sys.argv[1]).read_text(encoding="utf-8"))
    encajar(cfg["html"], cfg["seccion"], cfg["vars"], cfg["menu"], cfg.get("extra", []))
