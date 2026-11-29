from flask import Blueprint, jsonify, request

bp = Blueprint("descuentos", __name__)


@bp.route("/descuentos", methods=["POST"])
def aplicar_descuento():
    datos = request.get_json()
    if not datos or "monto" not in datos or "porcentaje" not in datos:
        return jsonify({"error": "monto y porcentaje son obligatorios"}), 400
    final = datos["monto"] * (1 - datos["porcentaje"] / 100)
    return jsonify({"monto_final": round(final, 2)})
