"""
Escriba el codigo que ejecute la accion solicitada en cada pregunta. Los
datos requeridos se encuentran en el archivo data.csv. En este laboratorio
solo puede utilizar las funciones y librerias basicas de python. No puede
utilizar pandas, numpy o scipy.
"""
from pathlib import Path

def pregunta_10():
    """
    Retorne una lista de tuplas contengan por cada tupla, la letra de la
    columna 1 y la cantidad de elementos de las columnas 4 y 5.

    Rta/
    [('E', 3, 5),
     ('A', 3, 4),
     ...
     ('E', 2, 3),
     ('E', 3, 3)]


    """
    base_dir = Path(__file__).resolve().parent
    ruta = base_dir.parent / "files" / "input" / "data.csv"

    resultado = []

    with ruta.open("r", encoding="utf-8") as f:
        for linea in f:
            linea = linea.strip()
            if not linea:
                continue

            columnas = linea.split("\t")
            letra = columnas[0]
            col4 = columnas[3]
            col5 = columnas[4]

            cantidad_col4 = len(col4.split(","))
            cantidad_col5 = len(col5.split(","))

            resultado.append((letra, cantidad_col4, cantidad_col5))

    return resultado
print(pregunta_10())
