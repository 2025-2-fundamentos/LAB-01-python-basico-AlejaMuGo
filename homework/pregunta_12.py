"""
Escriba el codigo que ejecute la accion solicitada en cada pregunta. Los
datos requeridos se encuentran en el archivo data.csv. En este laboratorio
solo puede utilizar las funciones y librerias basicas de python. No puede
utilizar pandas, numpy o scipy.
"""
from pathlib import Path

def pregunta_12():
    """
    Genere un diccionario que contengan como clave la columna 1 y como valor
    la suma de los valores de la columna 5 sobre todo el archivo.

    Rta/
    {'A': 177, 'B': 187, 'C': 114, 'D': 136, 'E': 324}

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
            col5 = columnas[4]
            pares = col5.split(",")

            suma_fila = 0
            for par in pares:
                _, valor_str = par.split(":")
                suma_fila += int(valor_str)

            if letra not in acumulados:
                acumulados[letra] = 0
            acumulados[letra] += suma_fila

    resultado = dict(sorted(acumulados.items()))

    return resultado
print(pregunta_12())
