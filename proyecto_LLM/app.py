# app.py
from flask import Flask, request, jsonify
from flask_cors import CORS  # pip install flask-cors
from funciones import llm, bbdd
import psycopg2

# Configuración Flask
app = Flask(__name__)
CORS(app)
app.config["DEBUG"] = True

# --- Endpoint básico para probar ---
@app.route("/", methods=["GET"])
def home():
    return "API FITNESS OK"

# --- Endpoint para generar tabla con LLM y guardar en BBDD ---
@app.route("/tabla", methods=["POST"])
def tabla():
    try:
        data = request.get_json(silent=True)
        if not data:
            return jsonify({"ok": False, "error": "JSON vacío o inválido"}), 400

        nombre = data.get("nombre")
        peso   = data.get("peso")
        altura = data.get("altura")
        edad   = data.get("edad")
        faltan = [k for k, v in {"nombre": nombre, "peso": peso, "altura": altura, "edad": edad}.items() if not v]
        if faltan:
            return jsonify({"ok": False, "error": f"Faltan campos: {', '.join(faltan)}"}), 400

        prompt = f"Genera una tabla semanal de ejercicios para {nombre}, con peso {peso}, altura {altura} y edad {edad}."
        plan = llm(prompt)
        resp_bbdd = bbdd(nombre, peso, altura, edad)

        return jsonify({"ok": resp_bbdd == "ok", "medidas": data, "plan": plan}), 201
    except Exception as e:
        return jsonify({"ok": False, "error": str(e)}), 500

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=True)



    