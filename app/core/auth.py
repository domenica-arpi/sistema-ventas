from flask import Blueprint, jsonify, request

bp = Blueprint("auth", __name__)

USUARIOS = {"admin": "admin123"}


@bp.route("/login", methods=["POST"])
def login():
    datos = request.get_json()
    if not datos or "usuario" not in datos or "clave" not in datos:
        return jsonify({"error": "usuario y clave son obligatorios"}), 400
    if USUARIOS.get(datos["usuario"]) != datos["clave"]:
        return jsonify({"error": "credenciales invalidas"}), 401
    return jsonify({"mensaje": "Inicio de sesion correcto", "usuario": datos["usuario"]})