"""
Escriba el codigo que ejecute la accion solicitada en cada pregunta. Los
datos requeridos se encuentran en el archivo data.csv. En este laboratorio
solo puede utilizar las funciones y librerias basicas de python. No puede
utilizar pandas, numpy o scipy.
"""
from pathlib import Path

def pregunta_06():
    """
    La columna 5 codifica un diccionario donde cada cadena de tres letras
    corresponde a una clave y el valor despues del caracter `:` corresponde al
    valor asociado a la clave. Por cada clave, obtenga el valor asociado mas
    pequeño y el valor asociado mas grande computados sobre todo el archivo.

    Rta/
    [('aaa', 1, 9),
     ('bbb', 1, 9),
     ('ccc', 1, 10),
     ('ddd', 0, 9),
     ('eee', 1, 7),
     ('fff', 0, 9),
     ('ggg', 3, 10),
     ('hhh', 0, 9),
     ('iii', 0, 9),
     ('jjj', 5, 17)]

    """
    base_dir = Path(__file__).resolve().parent
    ruta = base_dir.parent / "files" / "input" / "data.csv"

    valores = {}  

    with ruta.open("r", encoding="utf-8") as f:
        for linea in f:
            linea = linea.strip()
            if not linea:
                continue

            columnas = linea.split("\t")
           
            if len(columnas) < 5:
                continue

            col5 = columnas[4] 
            pares = col5.split(",")

            for par in pares:
                if not par:
                    continue
                clave, valor_str = par.split(":")
                valor = int(valor_str)

                if clave not in valores:
                    valores[clave] = [valor, valor]
                else:
                   
                    if valor < valores[clave][0]:
                        valores[clave][0] = valor
                    
                    if valor > valores[clave][1]:
                        valores[clave][1] = valor


    resultado = []
    for clave in sorted(valores.keys()):
        min_val, max_val = valores[clave]
        resultado.append((clave, min_val, max_val))

    return resultado
print(pregunta_06())
