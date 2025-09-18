// api.js

// Obtener todos los productos (libros)
export function obtenerProductos() {
    return fetch("http://localhost:8000/productos")
        .then(res => res.json());
}

// Obtener un producto por id
export function obtenerProductoPorId(id) {
    return fetch(`http://localhost:8000/productos/${id}`)
        .then(res => res.json());
}

// También podrías agregar funciones para crear, actualizar o borrar productos
export function enviarProducto(producto) {
    return fetch("http://localhost:8000/productos", {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify(producto)
    }).then(res => res.json());
}