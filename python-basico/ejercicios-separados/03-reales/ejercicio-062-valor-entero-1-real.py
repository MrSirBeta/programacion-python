# Ejercicio 62: Valor entero (1 real)
#
# Enunciado original:
# Escriba un programa en python 3 que solicite por consola un número real. Si el número real, es igual
# a su valor entero, por ejemplo (3.0 tiene un valor entero de 3), imprima "Es entero"  y cálcule el
# residuo de la división por 5, si el residuo de la división por 5 es 0, imprima "Es divisible", sino
# imprima "No es divisible". SI no es igual a su valor entero imprima "No es entero".
#
n=float(input("Ingrese un numero real: \n"))
if (n%2==0) or ((n+1)%2==0):
    print("Es entero")
    if (n%5==0):
        print("Es divisible")
    else:
        print("No es divisible")
else:
    print("No es entero")
