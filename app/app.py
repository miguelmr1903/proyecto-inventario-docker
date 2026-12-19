import os
import time
from flask import Flask, render_template, request, redirect, url_for, flash
import mysql.connector
from mysql.connector import Error

app = Flask(__name__)
app.secret_key = os.getenv("FLASK_SECRET_KEY", "clave-local-desarrollo")


def get_db_connection(retries=5, delay=2):
    for intento in range(retries):
        try:
            conn = mysql.connector.connect(
                host=os.getenv("DB_HOST", "mysql"),
                port=int(os.getenv("DB_PORT", "3306")),
                database=os.getenv("MYSQL_DATABASE", "inventario_db"),
                user=os.getenv("MYSQL_USER", "inventario_user"),
                password=os.getenv("MYSQL_PASSWORD", ""),
            )
            return conn
        except Error:
            if intento < retries - 1:
                time.sleep(delay)
            else:
                raise


@app.route("/", methods=["GET"])
def index():
    try:
        conn = get_db_connection()
        cursor = conn.cursor(dictionary=True)
        cursor.execute(
            "SELECT id, nombre, categoria, cantidad, precio, fecha_registro "
            "FROM productos ORDER BY id DESC"
        )
        productos = cursor.fetchall()
        cursor.close()
        conn.close()
        return render_template("index.html", productos=productos, error=None)
    except Error as e:
        return render_template("index.html", productos=[], error=f"Error de conexión a BD: {e}")


@app.route("/productos", methods=["POST"])
def crear_producto():
    nombre = request.form.get("nombre", "").strip()
    categoria = request.form.get("categoria", "").strip()
    cantidad = request.form.get("cantidad", "0").strip()
    precio = request.form.get("precio", "0").strip()

    if not nombre or not categoria:
        flash("Nombre y categoría son obligatorios.", "error")
        return redirect(url_for("index"))

    try:
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute(
            "INSERT INTO productos (nombre, categoria, cantidad, precio) VALUES (%s, %s, %s, %s)",
            (nombre, categoria, int(cantidad), float(precio)),
        )
        conn.commit()
        cursor.close()
        conn.close()
        flash("Producto registrado correctamente.", "ok")
    except Exception as e:
        flash(f"No se pudo registrar el producto: {e}", "error")

    return redirect(url_for("index"))


@app.route("/productos/<int:producto_id>/eliminar", methods=["POST"])
def eliminar_producto(producto_id):
    try:
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute("DELETE FROM productos WHERE id = %s", (producto_id,))
        conn.commit()
        cursor.close()
        conn.close()
        flash("Producto eliminado.", "ok")
    except Exception as e:
        flash(f"Error al eliminar: {e}", "error")

    return redirect(url_for("index"))


if __name__ == "__main__":
    puerto = int(os.getenv("APP_PORT", "5000"))
    app.run(host="0.0.0.0", port=puerto, debug=False)