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

// Rastro de huellas: se va pintando paso a paso cuando entra en pantalla
var walks = document.querySelectorAll('.walk');
if ('IntersectionObserver' in window) {
  var io = new IntersectionObserver(function (entries) {
    entries.forEach(function (en) {
      if (en.isIntersecting) { en.target.classList.add('is-in'); io.unobserve(en.target); }
    });
  }, { threshold: 0.6 });
  walks.forEach(function (w) { io.observe(w); });
} else {
  walks.forEach(function (w) { w.classList.add('is-in'); });
}
