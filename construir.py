# -*- coding: utf-8 -*-
"""Genera src/index.html (una sola página) uniendo las secciones de paginas/*.html
con la cabecera, la portada y el pie. Uso: python construir.py"""
import io
import os

RAIZ = os.path.dirname(os.path.abspath(__file__))

# Orden de las secciones en la página
SECCIONES = ["inicio", "compania", "escuela", "produccion", "eventos", "voces", "contacto"]

# Menú: ancla y texto
MENU = [
    ("#sobre-nosotros", "Nosotros"),
    ("#espectaculos", "Espectáculos"),
    ("#escuela", "Escuela"),
    ("#produccion", "Producción"),
    ("#eventos", "Eventos"),
    ("#contacto", "Contacto"),
]

# Iconos de redes (SVG en línea, heredan el color del texto)
ICONOS = {
    "instagram": '<svg viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="1.7"><rect x="3.5" y="3.5" width="17" height="17" rx="4.6"/><circle cx="12" cy="12" r="4"/><circle cx="17" cy="7" r="1.1" fill="currentColor" stroke="none"/></svg>',
    "facebook": '<svg viewBox="0 0 24 24" aria-hidden="true" fill="currentColor"><path d="M13.6 21v-7.6h2.55l.4-3h-2.95V8.55c0-.87.26-1.45 1.5-1.45h1.6V4.42c-.28-.04-1.23-.12-2.33-.12-2.3 0-3.87 1.4-3.87 3.98v2.12H7.9v3h2.6V21z"/></svg>',
    "youtube": '<svg viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linejoin="round"><rect x="2.5" y="5.5" width="19" height="13" rx="3.6"/><path d="M10.2 9.2v5.600l4.800-2.800z" fill="currentColor"/></svg>',
    "whatsapp": '<svg viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linejoin="round" stroke-linecap="round"><path d="M3.6 20.400l1.250-4.300A8.400 8.400 0 1 1 8 19.300z"/><path d="M9.100 8.300c-.5 1.100.2 2.900 1.700 4.400 1.500 1.500 3.300 2.200 4.400 1.700l.5-1.300-1.700-1-.9.700c-.8-.4-1.500-1.100-1.900-1.900l.7-.9-1-1.700z" fill="currentColor" stroke="none"/></svg>',
}

# Redes: icono, dirección, texto accesible y rótulo visible (solo donde hay dos cuentas)
REDES = [
    ("instagram", "https://instagram.com/_companianbe_", "Instagram de la compañía", "Compañía"),
    ("instagram", "https://instagram.com/escueladedanzacdm", "Instagram de la escuela", "Escuela"),
    ("facebook", "https://facebook.com/escueladedanzaciudaddemostoles", "Facebook", ""),
    ("youtube", "https://youtube.com/@escueladedanzaciudaddemost4265", "YouTube", ""),
    ("whatsapp", "https://api.whatsapp.com/send?phone=34654344386", "WhatsApp", ""),
]


def lista_redes(sangria):
    filas = []
    for icono, url, nombre, rotulo in REDES:
        texto = "<span>%s</span>" % rotulo if rotulo else ""
        filas.append('%s  <li><a href="%s" target="_blank" rel="noopener" aria-label="%s" title="%s">%s%s</a></li>'
                     % (sangria, url, nombre, nombre, ICONOS[icono], texto))
    return '%s<ul class="redes">\n%s\n%s</ul>' % (sangria, "\n".join(filas), sangria)


PLANTILLA = """<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Nuevo Ballet Español — Compañía de danza, escuela y gestión cultural</title>
<meta name="description" content="Nuevo Ballet Español: compañía de danza española y flamenco con sede en Madrid, Escuela de Danza Ciudad de Móstoles, eventos a medida y servicios de producción y administración para las artes escénicas.">
<meta name="theme-color" content="#0a0a0a">
<link rel="icon" href="img/logo-nbe-negro.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:wght@400;500;600&family=Lato:wght@400;700&family=Montserrat:wght@500;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="css/estilos.css">
<script>document.documentElement.classList.add('js');</script>
</head>
<body id="inicio">
<a class="saltar" href="#contenido">Ir al contenido principal</a>

<header class="cabecera">
  <div class="contenedor">
    <a class="marca" href="#inicio" aria-label="Nuevo Ballet Español, inicio">
      <img src="img/logo-nbe.png" alt="" width="1100" height="949">
    </a>
    <button class="menu-btn" type="button" aria-controls="nav" aria-expanded="false" aria-label="Abrir el menú">
      <span></span><span></span><span></span>
    </button>
    <nav class="nav" id="nav" aria-label="Principal">
      <ul>
{menu}
      </ul>
    </nav>
  </div>
</header>

<main id="contenido">

<section class="portada portada--principal">
  <div class="portada__foto"><img src="img/fronteras-1.jpg" alt="Bailarines de la compañía en una escena del espectáculo Fronteras en el aire" width="1800" height="1201" fetchpriority="high"></div>
  <div class="contenedor">
    <h1 class="entra"><img src="img/logo-nbe.png" alt="Compañía Nuevo Ballet Español" width="1100" height="949"></h1>
    <p class="portada__lema entra">Tradición, pasión y excelencia en cada movimiento</p>
    <div class="portada__acciones entra">
      <a class="boton" href="#espectaculos">Espectáculos</a>
      <a class="boton boton--linea" href="#escuela">Clases y talleres</a>
    </div>
  </div>
</section>

{cuerpo}

</main>

<footer class="pie">
  <div class="contenedor">
    <div class="pie__rejilla">
      <div>
        <div class="pie__logos">
          <img src="img/logo-nbe.png" alt="Compañía Nuevo Ballet Español" width="1100" height="949" loading="lazy">
          <img class="redondo" src="img/logo-escuela.png" alt="Escuela de Danza Ciudad de Móstoles" width="366" height="326" loading="lazy">
        </div>
        <p>Empresa artística y de formación.</p>
      </div>
      <nav aria-label="Pie de página">
        <h2>Secciones</h2>
        <ul>
{menu_pie}
        </ul>
      </nav>
      <div>
        <h2>Contacto</h2>
        <ul>
          <li><a href="tel:+34654344386">654 34 43 86</a></li>
          <li><a href="mailto:oficina.nbe@gmail.com">oficina.nbe@gmail.com</a></li>
          <li><a href="mailto:produccion.nbe@gmail.com">produccion.nbe@gmail.com</a></li>
          <li><a href="mailto:escueladedanzacdm@gmail.com">escueladedanzacdm@gmail.com</a></li>
        </ul>
{redes_pie}
      </div>
    </div>
    <div class="pie__legal">
      <span>© 2025 - 2026 Nuevo Ballet Español</span>
      <span>Madrid · Móstoles</span>
    </div>
  </div>
</footer>

<div class="barra-movil" id="barra-movil">
  <a class="barra-movil__reserva" href="mailto:escueladedanzacdm@gmail.com?subject=Clase%20de%20prueba">Reserva tu clase</a>
  <a class="barra-movil__whatsapp" href="https://api.whatsapp.com/send?phone=34654344386" target="_blank" rel="noopener">{icono_whatsapp}<span>WhatsApp</span></a>
</div>

<script src="js/sitio.js"></script>
</body>
</html>
"""


def construir():
    partes = []
    for nombre in SECCIONES:
        with io.open(os.path.join(RAIZ, "paginas", nombre + ".html"), encoding="utf-8") as f:
            partes.append("<!-- ═══ %s ═══ -->\n%s" % (nombre, f.read().strip()))
    menu = "\n".join('        <li><a href="%s">%s</a></li>' % m for m in MENU)
    menu_pie = "\n".join('          <li><a href="%s">%s</a></li>' % m for m in MENU)
    cuerpo = "\n\n".join(partes).replace("        <!--REDES-->", lista_redes("        "))
    html = PLANTILLA.format(menu=menu, menu_pie=menu_pie, cuerpo=cuerpo,
                            redes_pie=lista_redes("        "), icono_whatsapp=ICONOS["whatsapp"])
    with io.open(os.path.join(RAIZ, "src", "index.html"), "w", encoding="utf-8", newline="\n") as f:
        f.write(html)
    print("src/index.html (%d secciones)" % len(SECCIONES))


if __name__ == "__main__":
    construir()
