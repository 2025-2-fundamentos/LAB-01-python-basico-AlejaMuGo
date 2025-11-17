"""
Escriba el codigo que ejecute la accion solicitada en cada pregunta. Los
datos requeridos se encuentran en el archivo data.csv. En este laboratorio
solo puede utilizar las funciones y librerias basicas de python. No puede
utilizar pandas, numpy o scipy.
"""

from pathlib import Path
def pregunta_03():
    """
    Retorne la suma de la columna 2 por cada letra de la primera columna como
    una lista de tuplas (letra, suma) ordenadas alfabéticamente.

    Rta/
    [('A', 53), ('B', 36), ('C', 27), ('D', 31), ('E', 67)]
    """
    base_dir = Path(__file__).resolve().parent
    ruta = base_dir.parent / "files" / "input" / "data.csv"

    acumulados = {}

    with ruta.open("r", encoding="utf-8") as f:
        for linea in f:
            linea = linea.strip()
            if not linea:
                continue

            columnas = linea.split("\t")
            letra = columnas[0]
            valor = int(columnas[1])

            if letra not in acumulados:
                acumulados[letra] = 0

            acumulados[letra] += valor

    return sorted(acumulados.items())

print(pregunta_03())