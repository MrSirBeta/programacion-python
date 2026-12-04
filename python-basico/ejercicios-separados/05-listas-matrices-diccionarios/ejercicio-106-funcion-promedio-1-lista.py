# Ejercicio 106: Funcion Promedio (1 lista)
#
# Enunciado original:
# Cree una función en python 3 llamada Promedio, que reciba como parámetro una lista con una cantidad
# desconocida de elementos (Todos numéricos), dichos elementos corresponden a las notas de un
# estudiante. La función debe calcular el promedio del estudiante, si el promedio es por lo menos 3.0,
# debe imprimir por pantalla "Aprueba", en caso contrario, imprima por pantalla "No aprueba".
#
def Promedio(x):
    suma=0
    for i in x:
        suma=suma+i
    prom=suma/(len(x))
    if prom>=3:
        print("Aprueba")
    else:
        print("No aprueba")
