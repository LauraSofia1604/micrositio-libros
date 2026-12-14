from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from backend.database import init_db
from backend.models.producto import obtener_productos, obtener_producto

app = FastAPI(title="Micrositio de Libros API")

# Crea la base de datos y los libros de ejemplo al iniciar
init_db()

# Permitir CORS para frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"]
)

@app.get("/")
def inicio():
    return {"mensaje": "API del Micrositio de Libros. Usa /productos o /docs"}


@app.get("/productos")
def api_productos():
    return [dict(p) for p in obtener_productos()]

@app.get("/productos/{id}")
def api_producto(id: int):
    p = obtener_producto(id)
    if p is None:
        raise HTTPException(status_code=404, detail="Producto no encontrado")
    return dict(p)
