/* Catálogo real de Plutón Lab — pinta el catálogo en <section id="tienda" class="pc" data-base="../comun/"> */
(function () {
  var raiz = document.getElementById('tienda');
  var D = window.PLUTON_CAT;
  if (!raiz || !D) return;
  var base = raiz.getAttribute('data-base') || '../comun/';
  var accion = raiz.getAttribute('data-accion') || '#inicio';
  var eur = function (n) { return n == null ? 'Consultar' : n.toFixed(2).replace('.', ',') + ' €'; };
  var esc = function (s) { return String(s).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); };
  var img = function (id, alt) { return '<img src="' + base + 'img/' + id + '.webp" alt="' + esc(alt) + '" loading="lazy" decoding="async" width="480" height="480">'; };

  function tarjeta(p, linea) {
    var h = '<article class="pc-card" data-id="' + p.id + '"><figure class="pc-fig">' + img(p.id, p.nombre);
    if (p.mascara) h += '<span class="pc-tinte" aria-hidden="true"></span>';
    h += '</figure><div class="pc-body"><h3 class="pc-nom">' + esc(p.nombre) + '</h3>';
    h += '<p class="pc-precio">' + eur(p.precio) + '<small>IVA incl.</small></p>';
    if (p.mascara) {
      h += '<div class="pc-sws" role="group" aria-label="Color de la camiseta">';
      D.colores_camiseta.forEach(function (c, i) {
        h += '<button type="button" class="pc-sw" style="--c:' + c[1] + '" data-color="' + c[1] + '" data-nombre="' + esc(c[0]) + '" aria-label="' + esc(c[0]) + '" aria-pressed="' + (i === 0) + '"></button>';
      });
      h += '</div><p class="pc-col" aria-live="polite">Color: Blanco</p>';
      h += '<p class="pc-tallas">Tallas ' + p.tallas.join(' · ') + (p.publico === 'niño' ? ' años' : '') + '</p>';
    }
    h += '<a class="pc-btn" href="' + accion + '">Personalizar</a></div></article>';
    return h;
  }

  function navidad(p) {
    var d0 = p.disenos[0];
    var h = '<article class="pc-card pc-navcard" data-id="' + p.id + '"><figure class="pc-fig">' + img(d0.id, p.nombre + ': ' + d0.nombre) + '</figure>';
    h += '<div class="pc-body"><h3 class="pc-nom">' + esc(p.nombre) + '</h3><p class="pc-precio">' + eur(p.precio) + '<small>IVA incl.</small></p>';
    h += '<p class="pc-col" aria-live="polite">Diseño: ' + esc(d0.codigo + ' ' + d0.nombre) + '</p><div class="pc-diss" role="group" aria-label="Elige diseño">';
    p.disenos.forEach(function (d, i) {
      h += '<button type="button" class="pc-dis" data-id="' + d.id + '" data-nombre="' + esc(d.codigo + ' ' + d.nombre) + '" aria-label="' + esc(d.nombre) + '" aria-pressed="' + (i === 0) + '">' + img(d.id, '') + '</button>';
    });
    h += '</div><p class="pc-tallas">Tallas ' + p.tallas.join(' · ') + '</p><a class="pc-btn" href="' + accion + '">Personalizar</a></div></article>';
    return h;
  }

  var total = D.lineas.reduce(function (a, l) { return a + (l.id === 'navidad' ? l.productos.length : l.productos.length); }, 0);
  var tabs = '', panels = '';
  D.lineas.forEach(function (l, i) {
    tabs += '<button type="button" class="pc-tab" role="tab" id="pc-tab-' + l.id + '" aria-controls="pc-' + l.id + '" aria-selected="' + (i === 0) + '">' + esc(l.titulo) + '<span>' + l.productos.length + '</span></button>';
    var cuerpo = '<p class="pc-intro">' + esc(l.intro || '') + '</p>';
    if (l.tipos) cuerpo += '<div class="pc-tipos">' + l.tipos.map(function (t) { return '<b>' + esc(t) + '</b>'; }).join('') + '</div>';
    cuerpo += l.id === 'navidad'
      ? '<div class="pc-grid"><div class="pc-nav">' + l.productos.map(navidad).join('') + '</div></div>'
      : '<div class="pc-grid">' + l.productos.map(function (p) { return tarjeta(p, l); }).join('') + '</div>';
    panels += '<div class="pc-panel" role="tabpanel" id="pc-' + l.id + '" aria-labelledby="pc-tab-' + l.id + '"' + (i ? ' hidden' : '') + '>' + cuerpo + '</div>';
  });
  raiz.innerHTML = '<div class="pc-wrap"><p class="pc-eyebrow">' + (raiz.getAttribute('data-eyebrow') || 'Todo lo que hacemos') + '</p>' +
    '<h2>' + (raiz.getAttribute('data-titulo') || 'Elige tu regalo') + '</h2>' +
    '<p class="pc-sub">' + total + ' productos de nuestro taller. Todos se pueden personalizar con tu foto, tu frase o un diseño de Plutón Lab.</p>' +
    '<div class="pc-tabs" role="tablist" aria-label="Líneas de producto">' + tabs + '</div>' + panels +
    '<p class="pc-nota">Precios actuales de plutonlab.es con IVA incluido. Lo personalizado se hace por encargo y no admite devolución, salvo que llegue defectuoso: entonces lo rehacemos.</p></div>';
  // <!-- PROVISIONAL: precios de la web actual; se revisan con la tabla de precios y márgenes -->

  function abrir(id, desplazar) {
    raiz.querySelectorAll('.pc-tab').forEach(function (t) { t.setAttribute('aria-selected', t.id === 'pc-tab-' + id); });
    raiz.querySelectorAll('.pc-panel').forEach(function (p) { p.hidden = p.id !== 'pc-' + id; });
    if (desplazar) raiz.scrollIntoView({ behavior: matchMedia('(prefers-reduced-motion: reduce)').matches ? 'auto' : 'smooth' });
  }
  raiz.addEventListener('click', function (e) {
    var t = e.target.closest('.pc-tab');
    if (t) { abrir(t.id.replace('pc-tab-', '')); return; }
    var sw = e.target.closest('.pc-sw');
    if (sw) {
      var card = sw.closest('.pc-card'), tinte = card.querySelector('.pc-tinte'), c = sw.getAttribute('data-color');
      card.querySelectorAll('.pc-sw').forEach(function (b) { b.setAttribute('aria-pressed', b === sw); });
      card.querySelector('.pc-col').textContent = 'Color: ' + sw.getAttribute('data-nombre');
      if (!tinte.style.maskImage) {
        var u = 'url(' + base + 'img/' + card.getAttribute('data-id') + '-m.png)';
        tinte.style.webkitMaskImage = u; tinte.style.maskImage = u;
      }
      tinte.style.setProperty('--c', c);
      tinte.classList.toggle('on', c.toUpperCase() !== '#FFFFFF');
      return;
    }
    var di = e.target.closest('.pc-dis');
    if (di) {
      var k = di.closest('.pc-card');
      k.querySelectorAll('.pc-dis').forEach(function (b) { b.setAttribute('aria-pressed', b === di); });
      var im = k.querySelector('.pc-fig img');
      im.src = base + 'img/' + di.getAttribute('data-id') + '.webp';
      k.querySelector('.pc-col').textContent = 'Diseño: ' + di.getAttribute('data-nombre');
    }
  });
  // Flechas del teclado entre pestañas
  raiz.querySelector('.pc-tabs').addEventListener('keydown', function (e) {
    if (e.key !== 'ArrowRight' && e.key !== 'ArrowLeft') return;
    var ts = [].slice.call(raiz.querySelectorAll('.pc-tab')), i = ts.indexOf(document.activeElement);
    if (i < 0) return;
    var n = ts[(i + (e.key === 'ArrowRight' ? 1 : ts.length - 1)) % ts.length]; n.focus(); n.click();
  });
  // Enlaces del menú: #calcetines, #camisetas, #tazas, #hogar, #navidad abren su pestaña
  function porHash() {
    var h = location.hash.replace('#', '').replace('tienda-', '');
    if (D.lineas.some(function (l) { return l.id === h; })) abrir(h, true);
  }
  document.addEventListener('click', function (e) {
    var a = e.target.closest('a[href^="#"]'); if (!a) return;
    var h = a.getAttribute('href').slice(1).replace('tienda-', '');
    if (D.lineas.some(function (l) { return l.id === h; })) { e.preventDefault(); history.replaceState(null, '', '#' + h); abrir(h, true); }
  });
  window.addEventListener('hashchange', porHash); porHash();
  // Las pestañas se pegan justo debajo de la cabecera fija de cada demo (que puede esconderse al bajar)
  var barra = raiz.querySelector('.pc-tabs'), pendiente = false;
  function fijo(el) {
    for (; el && el !== document.body; el = el.parentElement) {
      if (raiz.contains(el)) return null;
      var p = getComputedStyle(el).position; if (p === 'fixed' || p === 'sticky') return el;
    }
    return null;
  }
  function medir() {
    pendiente = false;
    var x = innerWidth / 2, abajo = 0;
    for (var y = 1; y < 240; y += 3) {           // baja desde arriba mientras lo que hay encima sea cabecera fija
      var f = fijo(document.elementFromPoint(x, y)) || fijo(document.elementFromPoint(12, y));
      if (!f) break;
      abajo = Math.max(abajo, f.getBoundingClientRect().bottom);
    }
    barra.style.top = Math.round(abajo) + 'px';
  }
  window.addEventListener('scroll', function () { if (!pendiente) { pendiente = true; requestAnimationFrame(medir); } }, { passive: true });
  window.addEventListener('resize', medir);
  setInterval(function () { if (!document.hidden) medir(); }, 400); // por si la cabecera aparece o se esconde con animación
  medir();
})();
