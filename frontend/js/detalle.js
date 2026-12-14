const params = new URLSearchParams(window.location.search);
const id = params.get("id");

fetch(`http://localhost:8000/productos/${id}`)
    .then(res => {
        if (!res.ok) throw new Error("Libro no encontrado");
        return res.json();
    })
    .then(p => {
        const cont = document.getElementById("detalle");
        cont.innerHTML = `
        <h2>${p.nombre}</h2>
        <img src="${p.imagen}" alt="${p.nombre}" style="width:200px">
        <p>Autor: ${p.autor}</p>
        <p>Género: ${p.genero}</p>
        <p>${p.descripcion}</p>
    `;
    })
    .catch(() => {
        document.getElementById("detalle").innerHTML =
            "<p>⚠ No se pudo cargar el libro. Revisa que el backend esté corriendo en el puerto 8000.</p>";
    });
