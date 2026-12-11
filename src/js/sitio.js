(function () {
  'use strict';

  var cabecera = document.querySelector('.cabecera');
  var portada = document.querySelector('.portada--principal');
  var boton = document.querySelector('.menu-btn');
  var nav = document.getElementById('nav');
  var enlaces = Array.prototype.slice.call(nav.querySelectorAll('a[href^="#"]'));

  // Cabecera: transparente sobre la portada, blanca al dejarla atrás
  function alDesplazar() {
    var limite = portada ? portada.offsetHeight - cabecera.offsetHeight - 8 : 40;
    cabecera.classList.toggle('fija', window.scrollY > limite);
    document.body.classList.toggle('barra-visible', window.scrollY > 80);
  }
  alDesplazar();
  window.addEventListener('scroll', alDesplazar, { passive: true });
  window.addEventListener('resize', alDesplazar);

  // Menú móvil
  function cerrarMenu() {
    nav.classList.remove('abierta');
    boton.setAttribute('aria-expanded', 'false');
    boton.setAttribute('aria-label', 'Abrir el menú');
    document.body.classList.remove('menu-abierto');
  }
  boton.addEventListener('click', function () {
    var abierta = nav.classList.toggle('abierta');
    boton.setAttribute('aria-expanded', String(abierta));
    boton.setAttribute('aria-label', abierta ? 'Cerrar el menú' : 'Abrir el menú');
    document.body.classList.toggle('menu-abierto', abierta);
  });
  nav.addEventListener('click', function (e) {
    if (e.target.closest('a')) cerrarMenu();
  });
  document.addEventListener('keydown', function (e) {
    if (e.key === 'Escape' && nav.classList.contains('abierta')) {
      cerrarMenu();
      boton.focus();
    }
  });
  window.matchMedia('(min-width: 901px)').addEventListener('change', cerrarMenu);

  // Menú: marca el capítulo que se está leyendo
  var capitulos = enlaces.map(function (a) {
    return document.getElementById(a.getAttribute('href').slice(1));
  });
  function marcarCapitulo() {
    var referencia = window.scrollY + window.innerHeight * 0.35;
    var actual = -1;
    capitulos.forEach(function (c, i) {
      if (c && c.getBoundingClientRect().top + window.scrollY <= referencia) actual = i;
    });
    enlaces.forEach(function (a, i) {
      if (i === actual) a.setAttribute('aria-current', 'true');
      else a.removeAttribute('aria-current');
    });
  }
  marcarCapitulo();
  window.addEventListener('scroll', marcarCapitulo, { passive: true });

  // Aparición de bloques al entrar en pantalla
  var bloques = document.querySelectorAll('.aparece');
  if ('IntersectionObserver' in window) {
    var observador = new IntersectionObserver(function (entradas) {
      entradas.forEach(function (entrada) {
        if (entrada.isIntersecting) {
          entrada.target.classList.add('visible');
          observador.unobserve(entrada.target);
        }
      });
    }, { rootMargin: '0px 0px -8% 0px', threshold: 0.08 });
    bloques.forEach(function (b) { observador.observe(b); });
  } else {
    bloques.forEach(function (b) { b.classList.add('visible'); });
  }

  // Formulario: abre el correo del visitante con el mensaje ya redactado
  document.querySelectorAll('form[data-correo]').forEach(function (form) {
    form.addEventListener('submit', function (e) {
      e.preventDefault();
      if (form.elements.web && form.elements.web.value) return; // trampa para robots
      var nombre = form.elements.nombre.value.trim();
      var correo = form.elements.correo.value.trim();
      var mensaje = form.elements.mensaje.value.trim();
      var asunto = (form.dataset.asunto || 'Consulta desde la web') + ' — ' + nombre;
      var cuerpo = mensaje + '\n\n' + nombre + '\n' + correo;
      window.location.href = 'mailto:' + form.dataset.correo +
        '?subject=' + encodeURIComponent(asunto) + '&body=' + encodeURIComponent(cuerpo);
    });
  });
})();
