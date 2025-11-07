from flask import Flask, request, jsonify
from controller.controller import Controller

app = Flask(__name__)
ctrl = Controller()
ctrl.construir_arbol_inicial()

@app.route("/")
def inicio():
    return "API del Árbol Binario en Flask funcionando 🚀"

@app.route("/mostrar")
def mostrar():
    # Devuelve el árbol en orden ascendente
    datos = ctrl.arbol.inorden()
    return jsonify({"inorden": datos})

@app.route("/buscar")
def buscar():
    nombre = request.args.get("nombre")
    if not nombre:
        return jsonify({"error": "Falta el parámetro 'nombre'"}), 400
    nodo = ctrl.arbol.buscar(nombre)
    if nodo:
        return jsonify({
            "nombre": nodo.nombre,
            "tipo": "Carpeta" if nodo.es_carpeta else "Archivo",
            "comparaciones": ctrl.arbol.comparaciones
        })
    else:
        return jsonify({
            "mensaje": f"'{nombre}' no encontrado",
            "comparaciones": ctrl.arbol.comparaciones
        }), 404
@app.route("/insertar", methods=["POST"])
def insertar():
    datos = request.get_json()
    if not datos or "nombre" not in datos or "tipo" not in datos:
        return jsonify({"error": "Debes enviar 'nombre' y 'tipo' (carpeta o archivo)"}), 400
    
    nombre = datos["nombre"]
    es_carpeta = datos["tipo"].lower() == "carpeta"
    resultado = ctrl.arbol.insertar(nombre, es_carpeta)
    
    if resultado:
        return jsonify({"mensaje": f"'{nombre}' insertado correctamente"}), 201
    else:
        return jsonify({"error": f"'{nombre}' ya existe"}), 409


@app.route("/eliminar", methods=["DELETE"])
def eliminar():
    nombre = request.args.get("nombre")
    if not nombre:
        return jsonify({"error": "Falta el parámetro 'nombre'"}), 400
    
    eliminado = ctrl.arbol.eliminar(nombre)
    if eliminado:
        return jsonify({"mensaje": f"'{nombre}' eliminado correctamente"})
    else:
        return jsonify({"error": f"'{nombre}' no encontrado"}), 404
if __name__ == "__main__":
    app.run(debug=True)
