from flask import Blueprint, Response

from app.core.ventas import VENTAS

bp = Blueprint("exportacion", __name__)


@bp.route("/exportar", methods=["GET"])
def exportar():
    lineas = ["id,producto_id,cliente_id,cantidad,total"]
    for v in VENTAS:
        lineas.append(f"{v['id']},{v['producto_id']},{v['cliente_id']},{v['cantidad']},{v['total']}")
    return Response("\n".join(lineas), mimetype="text/csv")
