# Ejercicio 109: Funcion Ventas(1 lista)
#
# Enunciado original:
# El dueño de una empresa quiere calcular las ventas totales durante un mes. Para esto, el dueño
# cuenta con una matriz donde sus filas representan semanas del mes, dichas filas contienen las ventas
# de cada día de esas semanas en que la empresa trabajó. Cree una funcion en python 3 llamada Ventas
# que reciba como parámetro una matriz con las ventas de la empresa, realice la sumatoria total de las
# ventas y si el total de ventas es mayor a 100000, imprima por pantalla la lista de ventas de la
# primera semana, en caso contrario imprima por pantalla la lista de ventas de la ultima semana.
#
import numpy as np
def Ventas(m1):
    m=np.array(m1)
    s=m.sum()
    if sum(s)>100000:
        print(m[0])
    else:
        print(m[len(m)-1])
