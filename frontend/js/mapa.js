const map = L.map('map').setView([40.41, -3.70], 4);
L.tileLayer('https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png').addTo(map);

fetch($ { API }
        /recetas/)
    .then(r => r.json())
    .then(data => {
            data.forEach(r => {
                    L.marker([r.lat, r.lng]).addTo(map)
                        .bindPopup( < b > $ { r.nombre } < /b><br>${r.pais});
                        });
            });