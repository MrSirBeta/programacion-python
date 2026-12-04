# Ejercicio 33: Numero par o impar (raro, nada raro) (1 entero)
#
# Enunciado original:
# Escriba un programa en python 3 que solicite por consola un número entero, si el numero es impar
# imprima "Raro", si el número es par y se encuentra entre 10 y 20, imprima "Nada raro", si el número
# es par y está entre 21 y 30 imprima "Raro", si el número es mayor que 30 imprima "Nada raro".
#
n=int(input("Ingrese un entero: \n"))
if n%2==0:
    if n>=10 and n<=20:
        print("Nada raro")
    elif n>=21 and n<=30:
        print("Raro")
    elif n>30:
        print("Nada raro")
else:
    print("Raro")
