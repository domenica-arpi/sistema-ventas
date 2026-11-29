from flask import Flask, jsonify

from app.config import cargar_variante


def create_app(variante=None):
    app = Flask(__name__)
    config = cargar_variante(variante)
    app.config["VARIANTE"] = config

    from app.core import productos, clientes, ventas

    app.register_blueprint(productos.bp)
    app.register_blueprint(clientes.bp)
    app.register_blueprint(ventas.bp)

    if config.get("reportes"):
        from app.features import reportes
        app.register_blueprint(reportes.bp)

    @app.route("/")
    def inicio():
        return jsonify({"mensaje": "Sistema de ventas activo", "variante": config["nombre"]})

    return app
