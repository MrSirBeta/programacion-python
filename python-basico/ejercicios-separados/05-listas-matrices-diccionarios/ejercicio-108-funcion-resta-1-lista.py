# Ejercicio 108: Funcion Resta (1 lista)
#
# Enunciado original:
# Cree una función en python 3 llamada Resta que reciba dos parámetros, correspondientes a dos
# matrices. La función debe efectuar la resta de dichas matrices e imprimir la matriz resultante. En
# caso de que las matrices no puedan ser sumadas, el mensaje de error que se debe mostrar es "No se
# pueden restar estas matrices".
#
def Resta(a, b):
    if len(a)==len(b):
        c=[]
        for i in range(0, len(a)):
            c.append([])
            for j in range(0, len(a[0])):
                c[i].append(a[i][j] - b[i][j])
    else:
        c="No se pueden restar estas matrices"
    print(c)
