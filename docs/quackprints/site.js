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

// Fotos: Web3Forms gratis no admite adjuntos, asi que las fotos se suben desde el navegador a
// Cloudinary (subida sin firma con un preset propio) y al correo llega solo el enlace de cada una.
// Antes de subirlas se reducen a 2000 px de lado: una foto de movil pasa de varios MB a unos 400 KB.
function setupPhotos(field) {
  var MAX_FILES = 5;
  var MAX_SIDE = 2000;
  var MAX_BYTES = 10 * 1024 * 1024; // limite de Cloudinary para el plan gratuito
  var input = field.querySelector('.photos__input');
  var list = field.querySelector('.photos__list');
  var err = field.querySelector('.field__err');
  var items = []; // { file, thumb, url } ; url queda guardada si ya se subio, para no repetir

  function render() {
    list.textContent = '';
    items.forEach(function (it, i) {
      var li = document.createElement('li');
      var img = document.createElement('img');
      img.src = it.thumb;
      img.alt = '';
      var rm = document.createElement('button');
      rm.type = 'button';
      rm.textContent = 'Quitar';
      rm.setAttribute('aria-label', 'Quitar ' + it.file.name);
      rm.addEventListener('click', function () {
        items.splice(i, 1);
        render();
        // se libera un poco despues: si la miniatura aun estaba cargando, no da error
        setTimeout(function () { URL.revokeObjectURL(it.thumb); }, 2000);
        input.focus();
      });
      li.appendChild(img);
      li.appendChild(rm);
      list.appendChild(li);
    });
    list.hidden = items.length === 0;
  }

  input.addEventListener('change', function () {
    var msg = '';
    [].slice.call(input.files).forEach(function (file) {
      if (!/^image\//.test(file.type)) { msg = 'Solo se pueden añadir imágenes.'; return; }
      if (items.length >= MAX_FILES) { msg = 'Caben ' + MAX_FILES + ' fotos como máximo. Si tienes más, pega un enlace a una carpeta.'; return; }
      items.push({ file: file, thumb: URL.createObjectURL(file), url: null });
    });
    err.textContent = msg;
    input.value = ''; // permite volver a elegir la misma foto despues de quitarla
    render();
  });

  function shrink(file) {
    if (!window.createImageBitmap) return Promise.resolve(file);
    return createImageBitmap(file, { imageOrientation: 'from-image' }).then(function (bmp) {
      var scale = Math.min(1, MAX_SIDE / Math.max(bmp.width, bmp.height));
      var canvas = document.createElement('canvas');
      canvas.width = Math.round(bmp.width * scale);
      canvas.height = Math.round(bmp.height * scale);
      canvas.getContext('2d').drawImage(bmp, 0, 0, canvas.width, canvas.height);
      return new Promise(function (ok) { canvas.toBlob(function (b) { ok(b || file); }, 'image/jpeg', 0.85); });
    }).catch(function () { return file; }); // formato que el navegador no sabe abrir: se sube tal cual
  }

  function uploadOne(it) {
    if (it.url) return Promise.resolve(it.url);
    return shrink(it.file).then(function (blob) {
      if (blob.size > MAX_BYTES) throw new Error('demasiado grande');
      var body = new FormData();
      body.append('file', blob, it.file.name.replace(/\.\w+$/, '') + '.jpg');
      body.append('upload_preset', field.dataset.preset || '');
      return fetch('https://api.cloudinary.com/v1_1/' + encodeURIComponent(field.dataset.cloud) + '/image/upload', { method: 'POST', body: body });
    }).then(function (res) {
      return res.json().then(function (json) {
        if (!res.ok || !json.secure_url) throw new Error('subida ' + res.status);
        it.url = json.secure_url;
        return it.url;
      });
    });
  }

  return {
    count: function () { return items.length; },
    // TODO: hasta que se ponga el nombre de la cuenta de Cloudinary en el HTML, las fotos no se pueden subir
    ready: function () { var c = field.dataset.cloud || ''; return c !== '' && c.indexOf('PON_AQUI') !== 0; },
    upload: function (onProgress) {
      var urls = [];
      return items.reduce(function (chain, it, i) {
        return chain.then(function () {
          onProgress(i + 1, items.length);
          return uploadOne(it).then(function (u) { urls.push(u); });
        });
      }, Promise.resolve()).then(function () { return urls; });
    },
    clear: function () {
      var old = items;
      items = [];
      err.textContent = '';
      render();
      setTimeout(function () { old.forEach(function (it) { URL.revokeObjectURL(it.thumb); }); }, 2000);
    }
  };
}

// Formularios: se envian a Web3Forms sin salir de la pagina. Sin JavaScript, el formulario
// hace un POST normal a la misma direccion y Web3Forms muestra su propia pagina de confirmacion.
(function () {
  var ENDPOINT = 'https://api.web3forms.com/submit';

  function messageFor(field) {
    var v = field.validity;
    if (v.valueMissing) {
      if (field.type === 'checkbox') return 'Marca la casilla para poder enviarlo.';
      if (field.tagName === 'SELECT') return 'Elige una opción.';
      return 'Falta este dato.';
    }
    if (v.typeMismatch && field.type === 'email') return 'Revisa el correo, parece que le falta algo (tiene que ser como nombre@correo.com).';
    if (v.typeMismatch && field.type === 'url') return 'Pega el enlace completo, empezando por https://';
    if (v.rangeUnderflow || v.rangeOverflow || v.badInput) return 'Pon un número entre 1 y 999.';
    return 'Revisa este dato.';
  }

  function errorBox(field) {
    var ids = (field.getAttribute('aria-describedby') || '').split(' ');
    for (var i = 0; i < ids.length; i++) {
      var el = document.getElementById(ids[i]);
      if (el && el.classList.contains('field__err')) return el;
    }
    return null;
  }

  function check(field) {
    var box = errorBox(field);
    if (field.checkValidity()) {
      field.removeAttribute('aria-invalid');
      if (box) box.textContent = '';
      return true;
    }
    field.setAttribute('aria-invalid', 'true');
    if (box) box.textContent = messageFor(field);
    return false;
  }

  document.querySelectorAll('form[data-form]').forEach(function (form) {
    var status = form.querySelector('.form__status');
    var send = form.querySelector('.btn--send');
    var sendLabel = send.textContent;
    var done = form.querySelector('.form__done');
    var fields = [].slice.call(form.querySelectorAll('input[required], select[required], textarea[required], input[type=email], input[type=url]'));
    var photoField = form.querySelector('[data-photos]');
    var photos = photoField ? setupPhotos(photoField) : null;

    // el error se corrige en cuanto el dato vuelve a ser valido, sin esperar a reenviar
    fields.forEach(function (f) {
      f.addEventListener(f.type === 'checkbox' || f.tagName === 'SELECT' ? 'change' : 'input', function () {
        if (f.getAttribute('aria-invalid') === 'true') check(f);
      });
      f.addEventListener('blur', function () {
        if (f.value !== '' && f.type !== 'checkbox') check(f);
      });
    });

    function setStatus(text, isError) {
      status.textContent = text;
      status.classList.toggle('is-error', !!isError);
    }

    form.addEventListener('submit', function (e) {
      e.preventDefault();
      setStatus('');

      var firstBad = null;
      fields.forEach(function (f) { if (!check(f) && !firstBad) firstBad = f; });
      if (firstBad) {
        setStatus('Falta algún dato. Lo tienes marcado arriba.', true);
        firstBad.focus();
        return;
      }

      var data = {};
      new FormData(form).forEach(function (value, key) { data[key] = value; });

      // TODO: hasta que se ponga la clave de Web3Forms en el HTML, el formulario avisa de que no envia
      if (!data.access_key || data.access_key.indexOf('PON_AQUI') === 0) {
        setStatus('Este formulario todavía no está conectado, así que no se ha enviado nada.', true);
        return;
      }

      if (photos && photos.count() && !photos.ready()) {
        setStatus('La subida de fotos todavía no está conectada. Quita las fotos o pega un enlace.', true);
        return;
      }

      send.disabled = true;
      var stage = 'fotos';
      var upload = photos && photos.count()
        ? photos.upload(function (n, total) {
            send.textContent = 'Subiendo fotos…';
            setStatus('Subiendo foto ' + n + ' de ' + total + '…');
          })
        : Promise.resolve([]);

      upload
        .then(function (urls) {
          if (urls.length) data.fotos = urls.join('\n');
          stage = 'envio';
          send.textContent = 'Enviando…';
          setStatus('');
          return fetch(ENDPOINT, {
            method: 'POST',
            headers: { 'Content-Type': 'application/json', 'Accept': 'application/json' },
            body: JSON.stringify(data)
          });
        })
        .then(function (res) {
          return res.json().catch(function () { return {}; }).then(function (json) {
            if (!res.ok || !json.success) throw new Error(json.message || 'respuesta ' + res.status);
          });
        })
        .then(function () {
          form.classList.add('is-done');
          done.hidden = false;
          done.focus();
        })
        .catch(function () {
          setStatus(stage === 'fotos'
            ? 'No se ha podido subir alguna foto. Lo que has escrito sigue aquí: prueba otra vez, o quita esa foto y pega un enlace.'
            : 'No se ha podido enviar. Lo que has escrito sigue aquí: prueba otra vez en un momento.', true);
        })
        .then(function () {
          send.disabled = false;
          send.textContent = sendLabel;
        });
    });

    form.querySelector('[data-again]').addEventListener('click', function () {
      form.reset();
      if (photos) photos.clear();
      fields.forEach(function (f) { f.removeAttribute('aria-invalid'); var b = errorBox(f); if (b) b.textContent = ''; });
      done.hidden = true;
      form.classList.remove('is-done');
      setStatus('');
      form.querySelector('input:not([type=hidden]):not(.hp), textarea').focus();
    });
  });
})();

// Paisaje en 3D: gira despacio mientras el ratón está encima. Al salir deja de girar y vuelve de
// frente por el camino más corto. En pantallas táctiles, un toque lo pone a girar y otro lo para.
// Con "reducir movimiento" no gira solo: cada pulsación lo mueve 60 grados.
document.querySelectorAll('[data-spin]').forEach(function (btn) {
  var piece = btn.querySelector('.piece');
  var stage = btn.closest('.stage');
  var reduce = matchMedia('(prefers-reduced-motion: reduce)');
  var REST = -18;    // mismo ángulo que --ry en style.css
  var SPEED = 24;    // grados por segundo: una vuelta cada 15 s
  var ACCEL = 30;    // arranca poco a poco en vez de salir a toda velocidad
  var RETURN = 90;   // velocidad máxima al volver de frente
  var angle = REST, speed = 0, hovering = false, pinned = false, raf = 0, last = 0;

  function paint() {
    var c = Math.cos(angle * Math.PI / 180);
    piece.style.transform = 'rotateX(6deg) rotateY(' + angle.toFixed(2) + 'deg)';
    stage.style.setProperty('--lit-front', (0.7 + 0.3 * Math.max(c, 0)).toFixed(3));
    stage.style.setProperty('--lit-back', (0.7 + 0.3 * Math.max(-c, 0)).toFixed(3));
    stage.style.setProperty('--sx', (0.3 + 0.62 * Math.abs(c)).toFixed(3));
  }
  function frame(t) {
    var dt = last ? Math.min((t - last) / 1000, 0.05) : 0;
    last = t;
    if (hovering || pinned) {
      speed = Math.min(SPEED, speed + ACCEL * dt);
      angle += speed * dt;
    } else {
      speed = 0;
      // distancia al reposo por el lado más corto, entre -180 y 180
      var diff = ((REST - angle) % 360 + 540) % 360 - 180;
      if (Math.abs(diff) < 0.05) {
        angle = REST; paint(); raf = 0; last = 0;
        return;
      }
      var step = Math.sign(diff) * Math.min(Math.abs(diff), Math.max(Math.min(RETURN, Math.abs(diff) * 3), 6) * dt);
      angle += step;
    }
    paint();
    raf = requestAnimationFrame(frame);
  }
  function run() { if (!raf) raf = requestAnimationFrame(frame); }
  function setPinned(on) { pinned = on; btn.setAttribute('aria-pressed', on ? 'true' : 'false'); run(); }

  btn.addEventListener('pointerenter', function (e) {
    if (e.pointerType === 'mouse' && !reduce.matches) { hovering = true; run(); }
  });
  btn.addEventListener('pointerleave', function (e) {
    if (e.pointerType !== 'mouse') return;
    hovering = false;
    if (pinned) setPinned(false);
    run();
  });
  btn.addEventListener('click', function () {
    if (reduce.matches) {
      angle = REST + ((angle - REST + 60) % 360);
      paint();
      return;
    }
    setPinned(!pinned);
  });
  // Si sale de la pantalla girando, se para para no gastar batería.
  if ('IntersectionObserver' in window) {
    new IntersectionObserver(function (entries) {
      if (!entries[0].isIntersecting && pinned) setPinned(false);
    }).observe(btn);
  }
  paint();
});
