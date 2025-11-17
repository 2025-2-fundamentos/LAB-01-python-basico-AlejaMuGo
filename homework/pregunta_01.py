"""
Escriba el codigo que ejecute la accion solicitada en cada pregunta. Los
datos requeridos se encuentran en el archivo data.csv. En este laboratorio
solo puede utilizar las funciones y librerias basicas de python. No puede
utilizar pandas, numpy o scipy.
"""
from pathlib import Path

def pregunta_01():
    """
    Retorne la suma de la segunda columna.

    Rta/
    214
    """

    base_dir = Path(__file__).resolve().parent
  
    ruta = base_dir.parent / "files" / "input" / "data.csv"

    suma = 0
    with ruta.open("r", encoding="utf-8") as f:
        for linea in f:
            linea = linea.strip()
            if not linea:
                continue
            columnas = linea.split("\t")
            suma += int(columnas[1])

    return suma
