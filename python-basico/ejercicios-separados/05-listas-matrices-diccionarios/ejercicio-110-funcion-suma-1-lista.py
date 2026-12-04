# Ejercicio 110: Funcion suma (1 lista)
#
# Enunciado original:
# Cree una función en python 3 llamada Suma que reciba dos parámetros, correspondientes a dos
# matrices. La función debe efectuar la suma de dichas matrices e imprimir la matriz resultante. En
# caso de que las matrices no puedan ser sumadas, el mensaje de error que se debe mostrar es "No se
# pueden sumar estas matrices".
#
def Suma(a,b):
    if len(a) != len(b) or len(a[0])!=len(b[0]):
        print("No se pueden sumar estas matrices")
    else:
        c = []
        for i in range(0, len(a)):
            c.append([])
            for j in range(0, len(a[0])):
                c[i].append(a[i][j] + b[i][j])
        print(c)
