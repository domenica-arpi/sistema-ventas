from flask import Flask, jsonify

from app.config import cargar_variante


def create_app(variante=None):
    app = Flask(__name__)
    config = cargar_variante(variante)
    app.config["VARIANTE"] = config

    from app.core import auth, productos, clientes, ventas  # <- agregado "auth"

    app.register_blueprint(auth.bp)  # <- línea nueva
    app.register_blueprint(productos.bp)
    app.register_blueprint(clientes.bp)
    app.register_blueprint(ventas.bp)

    if config.get("reportes"):
        from app.features import reportes
        app.register_blueprint(reportes.bp)

    if config.get("descuentos"):
        from app.features import descuentos
        app.register_blueprint(descuentos.bp)

    if config.get("exportacion"):
        from app.features import exportacion
        app.register_blueprint(exportacion.bp)

    @app.route("/")
    def inicio():
        return jsonify({"mensaje": "Sistema de ventas activo", "variante": config["nombre"]})

    return app