// Boton de tema: alterna claro y oscuro y lo recuerda. Sin eleccion guardada, sigue al sistema.
document.querySelectorAll('.theme').forEach(function (btn) {
  function current() {
    var set = document.documentElement.dataset.theme;
    if (set) return set;
    return matchMedia('(prefers-color-scheme: dark)').matches ? 'dark' : 'light';
  }
  function sync() { btn.setAttribute('aria-pressed', current() === 'dark' ? 'true' : 'false'); }
  sync();
  btn.addEventListener('click', function () {
    var next = current() === 'dark' ? 'light' : 'dark';
    document.documentElement.dataset.theme = next;
    try { localStorage.setItem('theme', next); } catch (e) {}
    sync();
  });
});

var NS = 'http://www.w3.org/2000/svg';
var calm = matchMedia('(prefers-reduced-motion: reduce)').matches;

function el(name, attrs) {
  var n = document.createElementNS(NS, name);
  for (var k in attrs) n.setAttribute(k, attrs[k]);
  return n;
}

// Curva suave que pasa por todos los puntos (Catmull-Rom convertida a curvas de Bezier)
function smooth(pts) {
  var d = 'M' + pts[0][0] + ' ' + pts[0][1];
  for (var i = 0; i < pts.length - 1; i++) {
    var p0 = pts[i - 1] || pts[i], p1 = pts[i], p2 = pts[i + 1], p3 = pts[i + 2] || p2;
    d += ' C' + (p1[0] + (p2[0] - p0[0]) / 6) + ' ' + (p1[1] + (p2[1] - p0[1]) / 6) + ' ' +
      (p2[0] - (p3[0] - p1[0]) / 6) + ' ' + (p2[1] - (p3[1] - p1[1]) / 6) + ' ' + p2[0] + ' ' + p2[1];
  }
  return d;
}

// ---- Rastro de huellas: en cada hueco entre casos, un pato cruza de un lado a otro.
// Paso irregular, pie izquierdo y derecho con la punta hacia fuera, alguna parada,
// y las huellas mas viejas mas borradas. Se van pintando a medida que bajas.
(function () {
  var sec = document.getElementById('cases');
  var svg = sec && sec.querySelector('.trailmap');
  if (!svg) return;
  var steps = [];

  // aleatorio con semilla: el mismo rastro en cada visita y al cambiar el tamano
  function rng(seed) {
    return function () {
      seed |= 0; seed = seed + 0x6D2B79F5 | 0;
      var t = Math.imul(seed ^ seed >>> 15, 1 | seed);
      t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t;
      return ((t ^ t >>> 14) >>> 0) / 4294967296;
    };
  }

  function box(node, sr) {
    var r = node.getBoundingClientRect();
    return { top: r.top - sr.top, bottom: r.bottom - sr.top };
  }

  function foot(x, y, deg, size, left, fade) {
    var t = 'translate(' + x.toFixed(1) + ' ' + y.toFixed(1) + ') rotate(' + deg.toFixed(1) + ')' + (left ? ' scale(-1 1)' : '');
    var u = el('use', { href: '#foot', x: -size / 2, y: -size / 2, width: size, height: size, 'class': 'step', transform: t });
    u.style.setProperty('--o', fade.toFixed(2));
    svg.appendChild(u);
    steps.push({ y: y, node: u });
  }

  // entra por un lado, da unos pasos zigzagueando y se mete por debajo de la siguiente carpeta
  function wander(r, W, x0, y0, x1, y1, size) {
    var dx = x1 - x0, dy = y1 - y0, dist = Math.hypot(dx, dy);
    var stride = size * 1.9, n = 0, x = x0, y = y0;
    var phase = r() * 6.28, bend = (r() - 0.5) * 1.2;
    var total = Math.max(3, Math.floor(dist / stride));
    for (var k = 0; k < total; k++) {
      var f = k / total;
      // rumbo hacia el destino, torcido por una curva suave y un poco de despiste en cada paso
      var a = Math.atan2(y1 - y, x1 - x) + Math.sin(phase + f * 4) * 0.45 * (1 - f) + bend * (1 - f) * 0.5 + (r() - 0.5) * 0.2;
      var len = stride * (0.75 + r() * 0.5);
      x += Math.cos(a) * len; y += Math.sin(a) * len;
      var left = n % 2 === 0;
      var side = (left ? -1 : 1) * size * 0.4;
      var px = x - Math.sin(a) * side, py = y + Math.cos(a) * side;
      var toe = (left ? -1 : 1) * (8 + r() * 10);
      // las primeras huellas, mas viejas, mas borradas
      foot(px, py, a * 180 / Math.PI + 90 + toe, size * (0.9 + r() * 0.2), left, 0.3 + 0.5 * f);
      n++;
      if (k > 2 && r() < 0.08) {
        // se para un momento: junta el otro pie
        foot(px + Math.sin(a) * side * 2, py - Math.cos(a) * side * 2, a * 180 / Math.PI + 90 - toe, size, !left, 0.3 + 0.5 * f);
        n++;
      }
    }
  }

  function build() {
    svg.textContent = '';
    steps = [];
    var sr = sec.getBoundingClientRect();
    var W = sr.width;
    var size = W < 700 ? 15 : 21;
    var folders = [].slice.call(sec.querySelectorAll('.case--featured, .rows .folder'));
    var r = rng(43);
    // solo en uno de cada dos huecos, alternando el lado por el que entra
    for (var i = 0; i < folders.length - 1; i += 2) {
      var a = box(folders[i], sr), b = box(folders[i + 1], sr);
      var fromLeft = (i / 2) % 2 === 0;
      var x0 = fromLeft ? -size * 2 : W + size * 2;
      var x1 = W * (fromLeft ? 0.28 + r() * 0.2 : 0.52 + r() * 0.2);
      wander(r, W, x0, a.bottom + 20 + r() * 20, x1, b.top + 30, size);
    }
    reveal();
  }

  function reveal() {
    var limit = calm ? Infinity : innerHeight * 0.85 - sec.getBoundingClientRect().top;
    for (var i = 0; i < steps.length; i++) if (steps[i].y < limit) steps[i].node.classList.add('on');
  }

  var t;
  function later() { clearTimeout(t); t = setTimeout(build, 120); }
  build();
  addEventListener('load', build);
  addEventListener('resize', later);
  addEventListener('scroll', reveal, { passive: true });
  if ('ResizeObserver' in window) new ResizeObserver(later).observe(sec);
})();

// ---- Sellos: se estampan sobre la carpeta cuando llega a la pantalla
(function () {
  var cases = document.querySelectorAll('.folder, .pincard');
  if (!('IntersectionObserver' in window) || calm) {
    cases.forEach(function (c) { c.classList.add('stamped'); });
    return;
  }
  var io = new IntersectionObserver(function (entries) {
    entries.forEach(function (en) {
      if (en.isIntersecting) { en.target.classList.add('stamped'); io.unobserve(en.target); }
    });
  }, { threshold: 0.5 });
  cases.forEach(function (c) { io.observe(c); });
})();

// ---- Hilo rojo del tablon: une las chinchetas de las fichas abiertas y la nota
(function () {
  var board = document.querySelector('.board');
  var svg = board && board.querySelector('.threads');
  if (!svg) return;
  var drawn = false;

  function draw() {
    svg.textContent = '';
    var br = board.getBoundingClientRect();
    var pins = [].map.call(board.querySelectorAll('.pin'), function (p) {
      var r = p.getBoundingClientRect();
      return [r.left + r.width / 2 - br.left, r.top + r.height / 2 - br.top];
    });
    var pairs = [];
    for (var i = 0; i < pins.length - 1; i++) pairs.push([pins[i], pins[i + 1]]);
    if (pins.length > 2) pairs.push([pins[0], pins[pins.length - 1]]);
    pairs.forEach(function (pr) {
      var a = pr[0], b = pr[1];
      var sag = Math.hypot(b[0] - a[0], b[1] - a[1]) * 0.12;
      var d = 'M' + a[0] + ' ' + a[1] + ' Q' + (a[0] + b[0]) / 2 + ' ' + ((a[1] + b[1]) / 2 + sag) + ' ' + b[0] + ' ' + b[1];
      svg.appendChild(el('path', { d: d, fill: 'none', stroke: '#2B160833', 'stroke-width': 3, transform: 'translate(0 2)' }));
      var line = el('path', { d: d, fill: 'none', stroke: '#C62828', 'stroke-width': 2.5, 'stroke-linecap': 'round', 'class': 'thread' });
      svg.appendChild(line);
      if (!drawn && !calm) {
        var len = line.getTotalLength();
        line.style.strokeDasharray = len;
        line.style.strokeDashoffset = len;
      }
    });
  }

  if (calm || !('IntersectionObserver' in window)) drawn = true;
  var t;
  draw();
  if (!drawn) {
    // el hilo se tiende solo la primera vez que el tablon aparece en pantalla
    var io = new IntersectionObserver(function (entries) {
      if (!entries[0].isIntersecting) return;
      drawn = true;
      io.disconnect();
      svg.querySelectorAll('.thread').forEach(function (l, i) {
        l.style.transition = 'stroke-dashoffset 1s ease-in-out ' + (i * 0.35) + 's';
        l.style.strokeDashoffset = 0;
      });
    }, { threshold: 0.4 });
    io.observe(board);
  }
  addEventListener('load', draw);
  addEventListener('resize', function () { clearTimeout(t); t = setTimeout(draw, 120); });
})();

// ---- Visor 3D del montaje (pagina del tamagotchi): el modulo y las mallas pesan algo menos de 1 MB,
// asi que solo se descargan cuando la seccion se acerca a la pantalla.
(function () {
  var box = document.querySelector('[data-model3d]');
  if (!box) return;
  var started = false;
  function load() {
    if (started) return;
    started = true;
    // import() de un script clasico resuelve contra site.js: se pasa la direccion ya completa
    var url = new URL(box.dataset.model3d, document.baseURI).href;
    import(url).then(function (m) {
      m.montar(box, { idioma: box.dataset.lang });
    }).catch(function () {
      var wait = box.querySelector('.model3d__wait');
      if (wait) wait.textContent = box.dataset.error;
    });
  }
  if (!('IntersectionObserver' in window)) return load();
  var io = new IntersectionObserver(function (entries) {
    if (entries[0].isIntersecting) { io.disconnect(); load(); }
  }, { rootMargin: '600px 0px' });
  io.observe(box);
})();
