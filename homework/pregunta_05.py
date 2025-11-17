"""
Escriba el codigo que ejecute la accion solicitada en cada pregunta. Los
datos requeridos se encuentran en el archivo data.csv. En este laboratorio
solo puede utilizar las funciones y librerias basicas de python. No puede
utilizar pandas, numpy o scipy.
"""
from pathlib import Path

def pregunta_05():
    """
    Retorne una lista de tuplas con el valor maximo y minimo de la columna 2
    por cada letra de la columa 1.

    Rta/
    [('A', 9, 2), ('B', 9, 1), ('C', 9, 0), ('D', 8, 3), ('E', 9, 1)]

    """
    base_dir = Path(__file__).resolve().parent
    ruta = base_dir.parent / "files" / "input" / "data.csv"

    stats = {}  

    with ruta.open("r", encoding="utf-8") as f:
        for linea in f:
            linea = linea.strip()
            if not linea:
                continue

            columnas = linea.split("\t")
            letra = columnas[0]
            valor = int(columnas[1])

            if letra not in stats:
                
                stats[letra] = [valor, valor]
            else:
               
                if valor < stats[letra][0]:
                    stats[letra][0] = valor
                
                if valor > stats[letra][1]:
                    stats[letra][1] = valor

    resultado = []
    for letra in sorted(stats.keys()):
        min_val, max_val = stats[letra]
        resultado.append((letra, max_val, min_val))

    return resultado
print(pregunta_05())