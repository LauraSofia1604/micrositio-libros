fetch("http://localhost:8000/productos")
    .then(res => res.json())
    .then(data => {
        const cont = document.getElementById("productos");
        data.forEach(p => {
            cont.innerHTML += `
            <div class="card">
                <img src="img/${p.imagen}" alt="${p.nombre}">
                <h3>${p.nombre}</h3>
                <p>Autor: ${p.autor}</p>
                <a href="detalle.html?id=${p.id}">Ver detalle</a>
            </div>
        `;
        });
    });