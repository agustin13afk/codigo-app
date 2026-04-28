from flask import Flask, request, jsonify
from flask_cors import CORS
import json
import os

app = Flask(__name__)
CORS(app)

ARCHIVO = "stock.json"

# Crear stock inicial si no existe
if not os.path.exists(ARCHIVO):
    productos = [
        {"nombre":"Leche","precio":1000,"stock":10},
        {"nombre":"Arroz","precio":800,"stock":8},
        {"nombre":"Fideos","precio":700,"stock":6},
        {"nombre":"Galletitas","precio":900,"stock":5},
        {"nombre":"Aceite","precio":2000,"stock":4}
    ]
    with open(ARCHIVO, "w") as f:
        json.dump(productos, f)

# Obtener productos
@app.route("/productos")
def obtener_productos():
    with open(ARCHIVO) as f:
        return jsonify(json.load(f))

# Comprar productos (restar stock)
@app.route("/comprar", methods=["POST"])
def comprar():
    data = request.json

    with open(ARCHIVO) as f:
        productos = json.load(f)

    for item in data:
        for p in productos:
            if p["nombre"] == item["nombre"]:
                if p["stock"] >= item["cantidad"]:
                    p["stock"] -= item["cantidad"]

    with open(ARCHIVO, "w") as f:
        json.dump(productos, f)

    return jsonify({"ok": True})

# Para Render (puerto automático)
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000)