import json
import os

RUTA = os.path.join(os.path.dirname(__file__), "..", "variants")


def cargar_variante(nombre=None):
    nombre = nombre or os.environ.get("APP_VARIANT", "basic")
    ruta = os.path.join(RUTA, nombre + ".json")
    with open(ruta, encoding="utf-8") as f:
        return json.load(f)
