# Ejercicio 38: Dos enteros M,N tantas veces como W indique (1  entero) W
#
# Enunciado original:
# Cree un programa en python 3 que solicite un entero W. posteriormente, solicite dos enteros M,N
# tantas veces como W indique. Además, usando el manejo de errores, por cada par de M,N, imprima por
# pantalla la division entera M//N. En caso de haber división por cero, el mensaje de error debe ser
# "No se puede dividir por cero" e imprima el valor de M, y en ese momento se terminara el programa.
#
W=int(input("Ingrese un numero entero \n"))
n=W
while n>0:
    M=int(input("Ingrese un numero entero \n"))
    N=int(input("Ingrese un numero entero \n"))
    n=n-1
    if N==0:
        print("No se puede dividir por cero")
        print(M)
        n=0
    else:
        print(M//N)
