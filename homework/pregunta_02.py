"""
Escriba el codigo que ejecute la accion solicitada en cada pregunta. Los
datos requeridos se encuentran en el archivo data.csv. En este laboratorio
solo puede utilizar las funciones y librerias basicas de python. No puede
utilizar pandas, numpy o scipy.
"""
from pathlib import Path

def pregunta_02():
    """
    Retorne la cantidad de registros por cada letra de la primera columna como
    la lista de tuplas (letra, cantidad), ordenadas alfabéticamente.

    Rta/
    [('A', 8), ('B', 7), ('C', 5), ('D', 6), ('E', 14)]
    """
    base_dir = Path(__file__).resolve().parent
    ruta = base_dir.parent / "files" / "input" / "data.csv"

    conteo = {}

    with ruta.open("r", encoding="utf-8") as f:
        for linea in f:
            linea = linea.strip()
            if not linea:
                continue

            columnas = linea.split("\t")
            letra = columnas[0]

            if letra not in conteo:
                conteo[letra] = 0

            conteo[letra] += 1


    resultado = sorted(conteo.items())

    return resultado

print(pregunta_02())