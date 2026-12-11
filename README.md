# Nuevo Ballet Español — web 

Web de una sola página de la compañía Nuevo Ballet Español: compañía de danza, Escuela de Danza Ciudad de Móstoles, producción y gestión, y eventos.

HTML, CSS y JavaScript estáticos, sin dependencias.

## Estructura

```
src/            ← la web lista para publicar
├── index.html  ← generado; no editar a mano
├── css/estilos.css
├── js/sitio.js
└── img/
paginas/        ← el contenido, un fichero por bloque
construir.py    ← une los bloques con la cabecera, la portada, el menú y el pie
```

## Cómo editar

1. Cambiar el texto en `paginas/*.html` (o la cabecera, el menú, las redes y el pie en `construir.py`).
2. Regenerar la página:

   ```
   python construir.py
   ```

## Verla en local

```
python -m http.server 8767 --bind 127.0.0.1 --directory src
```

Y abrir http://localhost:8767/.

## Publicar

Basta con servir la carpeta `src/` en cualquier alojamiento estático.
