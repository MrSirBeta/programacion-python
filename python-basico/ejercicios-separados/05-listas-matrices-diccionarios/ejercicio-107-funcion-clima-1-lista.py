# Ejercicio 107: Funcion Clima (1 lista)
#
# Enunciado original:
# Cree una función en python 3 llamada Clima, que reciba como parámetro una lista con una cantidad
# desconocida de elementos (Todos numéricos), dichos elementos corresponden a las temperaturas de los
# últimos días en alguna ciudad. La función debe calcular la temperatura promedio, si la temperatura
# promedio es por lo menos 25.6, debe imprimir por pantalla "Calor", en caso contrario, imprima por
# pantalla "Frio".
#
def Clima(l):
    suma=0
    for i in l:
        suma=suma+i
    prom=suma/(len(l))
    if prom>=(25.6):
        print("Calor")
    else:
        print("Frio")
