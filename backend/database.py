import sqlite3
from pathlib import Path

# La base de datos se crea junto a este archivo la primera vez que se usa.
DB_PATH = Path(__file__).resolve().parent / "libros.db"

LIBROS_INICIALES = [
    ("Cien Años de Soledad", "Gabriel García Márquez", "Ficción",
     "La historia de la familia Buendía en el pueblo de Macondo.",
     "https://i.postimg.cc/2SY6jXmk/100-a-os.jpg"),
    ("Harry Potter y la Piedra Filosofal", "J.K. Rowling", "Fantasía",
     "Un niño descubre que es mago y empieza a estudiar en Hogwarts.",
     "https://i.postimg.cc/Kj49MN24/descarga-1.jpg"),
    ("Orgullo y Prejuicio", "Jane Austen", "Romance",
     "Elizabeth Bennet y el señor Darcy en la Inglaterra del siglo XIX.",
     "https://i.postimg.cc/ZKxc523j/descarga-3.jpg"),
    ("Sapiens: De Animales a Dioses", "Yuval Noah Harari", "Historia",
     "Un recorrido por la historia de la humanidad.",
     "https://i.postimg.cc/5thv3SL6/descarga-5.jpg"),
    ("Sherlock Holmes", "Arthur Conan Doyle", "Misterio",
     "Los casos del detective más famoso de Londres.",
     "https://i.postimg.cc/g0Z4mJKL/descarga-7.jpg"),
    ("Breve Historia del Tiempo", "Stephen Hawking", "Ciencia",
     "Una explicación sencilla del universo, el tiempo y los agujeros negros.",
     "https://i.postimg.cc/9FgB9T8q/descarga-9.jpg"),
]


def get_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    """Crea la tabla de productos y carga los libros de ejemplo si está vacía."""
    conn = get_connection()
    conn.execute(
        """
        CREATE TABLE IF NOT EXISTS productos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nombre TEXT NOT NULL,
            autor TEXT NOT NULL,
            genero TEXT,
            descripcion TEXT,
            imagen TEXT
        )
        """
    )
    if conn.execute("SELECT COUNT(*) FROM productos").fetchone()[0] == 0:
        conn.executemany(
            "INSERT INTO productos (nombre, autor, genero, descripcion, imagen) VALUES (?, ?, ?, ?, ?)",
            LIBROS_INICIALES,
        )
    conn.commit()
    conn.close()
