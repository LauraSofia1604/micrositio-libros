from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from backend.models.producto import obtener_productos, obtener_producto

app = FastAPI()

# Permitir CORS para frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"]
)

@app.get("/productos")
def api_productos():
    return [dict(p) for p in obtener_productos()]

@app.get("/productos/{id}")
def api_producto(id: int):
    p = obtener_producto(id)
    return dict(p) if p else {"error": "Producto no encontrado"}
