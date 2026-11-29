import glob
import json
import sys

CAMPOS = ["reportes", "descuentos", "exportacion"]


def validar():
    errores = []
    for ruta in glob.glob("variants/*.json"):
        with open(ruta, encoding="utf-8") as f:
            datos = json.load(f)
        if "nombre" not in datos:
            errores.append(ruta + ": falta nombre")
        for campo in CAMPOS:
            if not isinstance(datos.get(campo), bool):
                errores.append(ruta + ": campo " + campo + " ausente o no booleano")
    return errores


if __name__ == "__main__":
    errores = validar()
    for e in errores:
        print("ERROR:", e)
    if errores:
        sys.exit(1)
    print("Configuracion de variantes valida")
