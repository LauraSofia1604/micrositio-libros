const params = new URLSearchParams(window.location.search);
const id = params.get("id");

fetch(`http://localhost:8000/productos/${id}`)
    .then(res => res.json())
    .then(p => {
        const cont = document.getElementById("detalle");
        cont.innerHTML = `
        <h2>${p.nombre}</h2>
        <img src="img/${p.imagen}" alt="${p.nombre}" style="width:200px">
        <p>Autor: ${p.autor}</p>
        <p>${p.descripcion}</p>
    `;
    });