# Micrositio de Libros

Sitio web de un catálogo de libros con su propia API. Muestra libros por género, el detalle de cada libro, un recomendador por género, un formulario de contacto y un mapa de librerías.

Proyecto académico de Ingeniería de Software, Universidad Manuela Beltrán (2025).

## Tecnologías

- **Backend:** Python, FastAPI y SQLite
- **Frontend:** HTML, CSS y JavaScript
- **Mapa:** Leaflet con OpenStreetMap

## Qué hace

- **Catálogo:** libros con portada, autor, género y video.
- **Detalle:** cada libro se carga desde la API (`/productos/{id}`).
- **Recomendador:** sugiere libros según el género que elijas.
- **Mapa:** ubica las librerías en un mapa interactivo.
- **Contacto:** formulario con validación de campos.

## Estructura

```
backend/
  main.py            API con FastAPI
  database.py        conexión a SQLite y datos de ejemplo
  models/producto.py consultas a la base de datos
frontend/
  index.html         inicio
  catalogo.html      catálogo y recomendador
  detalle.html       detalle de un libro
  mapa.html          mapa de librerías
  contacto.html      formulario de contacto
```

## Cómo ejecutarlo

1. Instala las dependencias:

   ```bash
   pip install -r requirements.txt
   ```

2. Inicia la API desde la carpeta principal del proyecto:

   ```bash
   uvicorn backend.main:app --reload
   ```

   La API queda en `http://localhost:8000`. La documentación automática está en `http://localhost:8000/docs`. La base de datos `libros.db` se crea sola con seis libros de ejemplo.

3. Abre `frontend/index.html` en el navegador.

## API

| Método | Ruta | Descripción |
| --- | --- | --- |
| GET | `/productos` | Lista todos los libros |
| GET | `/productos/{id}` | Devuelve un libro, o 404 si no existe |

## Autora

Laura Sofía Mahecha, estudiante de Ingeniería de Software.
