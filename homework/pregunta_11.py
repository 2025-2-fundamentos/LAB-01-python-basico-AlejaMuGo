"""
Escriba el codigo que ejecute la accion solicitada en cada pregunta. Los
datos requeridos se encuentran en el archivo data.csv. En este laboratorio
solo puede utilizar las funciones y librerias basicas de python. No puede
utilizar pandas, numpy o scipy.
"""
from pathlib import Path

def pregunta_11():
    """
    Retorne un diccionario que contengan la suma de la columna 2 para cada
    letra de la columna 4, ordenadas alfabeticamente.

    Rta/
    {'a': 122, 'b': 49, 'c': 91, 'd': 73, 'e': 86, 'f': 134, 'g': 35}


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
            valor = int(columnas[1])
            letras = columnas[3].split(",")

            for letra in letras:
                if letra not in acumulados:
                    acumulados[letra] = 0
                acumulados[letra] += valor

    resultado = dict(sorted(acumulados.items()))

    return resultado
print(pregunta_11())
