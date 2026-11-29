from flask import Blueprint, jsonify

from app.core.productos import PRODUCTOS
from app.core.ventas import VENTAS

bp = Blueprint("reportes", __name__)


@bp.route("/reportes", methods=["GET"])
def reporte():
    return jsonify({
        "total_ventas": len(VENTAS),
        "monto_total": sum(v["total"] for v in VENTAS),
        "total_productos": len(PRODUCTOS),
    })
