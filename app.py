from flask import Flask, request, jsonify
import sqlite3

from flask import render_template

app = Flask(__name__)
DB = "database.db"


def get_db():
    conn = sqlite3.connect(DB)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    conn = get_db()
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS usuarios (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        nombre TEXT,
        email TEXT UNIQUE,
        password TEXT,
        direccion TEXT
    );
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS categoria (
        categoria_id INTEGER PRIMARY KEY,
        precio NUMERIC,
        num_pedido INTEGER
    );
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS productos (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        precio NUMERIC,
        numero_producto TEXT,
        descripcion_producto TEXT,
        categoria_id INTEGER,
        stock INTEGER DEFAULT 10,
        FOREIGN KEY (categoria_id) REFERENCES categoria(categoria_id)
    );
    """)

    conn.commit()
    conn.close()

init_db()

@app.route("/usuarios", methods=["POST"])
def crear_usuario():
    data = request.json
    conn = get_db()
    cursor = conn.cursor()

    try:
        cursor.execute("""
            INSERT INTO usuarios (nombre, email, password, direccion)
            VALUES (?, ?, ?, ?)
        """, (data["nombre"], data["email"], data["password"], data["direccion"]))
        conn.commit()
        return jsonify({"mensaje": "Usuario creado"}), 201
    except Exception as e:
        return jsonify({"error": str(e)}), 400
    finally:
        conn.close()

@app.route("/usuarios", methods=["GET"])
def listar_usuarios():
    conn = get_db()
    usuarios = conn.execute("SELECT * FROM usuarios").fetchall()
    conn.close()

    return jsonify([dict(u) for u in usuarios])


@app.route("/categorias", methods=["POST"])
def crear_categoria():
    data = request.json
    conn = get_db()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO categoria (categoria_id, precio, num_pedido)
        VALUES (?, ?, ?)
    """, (data["categoria_id"], data["precio"], data["num_pedido"]))

    conn.commit()
    conn.close()
    return jsonify({"mensaje": "Categoría creada"})

@app.route("/categorias", methods=["GET"])
def listar_categorias():
    conn = get_db()
    categorias = conn.execute("SELECT * FROM categoria").fetchall()
    conn.close()

    return jsonify([dict(c) for c in categorias])

@app.route("/productos", methods=["POST"])
def crear_producto():
    data = request.json
    conn = get_db()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO productos (precio, numero_producto, descripcion_producto, categoria_id, stock)
        VALUES (?, ?, ?, ?, ?)
    """, (
        data["precio"],
        data["numero_producto"],
        data["descripcion_producto"],
        data["categoria_id"],
        data.get("stock", 10)
    ))

    conn.commit()
    conn.close()
    return jsonify({"mensaje": "Producto creado"})

@app.route("/productos", methods=["GET"])
def listar_productos():
    conn = get_db()
    productos = conn.execute("SELECT * FROM productos").fetchall()
    conn.close()

    return jsonify([dict(p) for p in productos])

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/catalogo")
def catalogo():
    return render_template("productos.html")

if __name__ == "__main__":
    app.run(debug=True)