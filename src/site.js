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

// ---- Rastro de huellas: baja por un lado de cada carpeta, cruza al otro por el hueco
// (a veces dando una vuelta) y se va pintando a medida que bajas.
(function () {
  var sec = document.getElementById('cases');
  var svg = sec && sec.querySelector('.trailmap');
  if (!svg) return;
  var steps = [];

  function box(node, sr) {
    var r = node.getBoundingClientRect();
    return { top: r.top - sr.top, bottom: r.bottom - sr.top, left: r.left - sr.left, right: r.right - sr.left };
  }

  function build() {
    svg.textContent = '';
    steps = [];
    var sr = sec.getBoundingClientRect();
    var W = sr.width;
    var side = parseFloat(getComputedStyle(sec).paddingLeft);
    var L = Math.max(side / 2, 8), R = W - L;
    var size = side < 40 ? 10 : 15;
    var folders = [].slice.call(sec.querySelectorAll('.case--featured, .rows .folder'));
    var head = box(sec.querySelector('.section__head h2'), sr);
    var board = sec.querySelector('.board');
    if (!folders.length || !board) return;

    var pts = [[head.left + 70, head.bottom + 6], [L, box(folders[0], sr).top - 30]];
    folders.forEach(function (f, i) {
      var b = box(f, sr);
      var lane = i % 2 ? R : L, other = i % 2 ? L : R, dir = other > lane ? 1 : -1;
      pts.push([lane, b.top + 30], [lane, (b.top + b.bottom) / 2], [lane, b.bottom - 20]);
      var next = folders[i + 1];
      var y = next ? box(next, sr).top - 75 : b.bottom + 40;
      pts.push([lane + dir * 30, y]);
      if (i % 2 === 1 || i === 0) {
        // una vuelta en mitad del hueco, como un pato que se despista
        var cx = W / 2, r = 18;
        pts.push([cx - dir * 30, y], [cx + dir * r, y - r], [cx, y - 2 * r], [cx - dir * r, y - r], [cx + dir * 30, y]);
      }
      pts.push([other - dir * 30, y]);
      if (!next) pts.push([other, y + 40], [other, box(board, sr).top - 20]);
    });

    var path = el('path', { d: smooth(pts), fill: 'none', stroke: 'none' });
    svg.appendChild(path);
    var total = path.getTotalLength();
    for (var l = 0, n = 0; l < total - 2; l += size * 1.9, n++) {
      var p = path.getPointAtLength(l), q = path.getPointAtLength(l + 1);
      var a = Math.atan2(q.y - p.y, q.x - p.x);
      var off = (n % 2 ? 1 : -1) * size * 0.4;
      var x = p.x - Math.sin(a) * off, y2 = p.y + Math.cos(a) * off;
      var use = el('use', { href: '#foot', x: -size / 2, y: -size / 2, width: size, height: size, 'class': 'step',
        transform: 'translate(' + x.toFixed(1) + ' ' + y2.toFixed(1) + ') rotate(' + (a * 180 / Math.PI + 90).toFixed(1) + ')' });
      svg.appendChild(use);
      steps.push({ y: y2, node: use });
    }
    reveal();
  }

  function reveal() {
    var limit = calm ? Infinity : innerHeight * 0.8 - sec.getBoundingClientRect().top;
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
