# Ejercicio 27: Par o impar (divisible por 5) (1 entero)
#
# Enunciado original:
# Escriba un programa en python 3 que solicite por consola un número entero, y verifique si este es
# par. Si el número es par, imprima su CUADRADO. Si el número es impar, verifique si es divisible por
# 5, y en caso tal imprima el DOBLE del número.
#
n=int(input("Ingrese un entero: \n"))
if n%2==0:
        print(n**2)
else:
    if n>5 and n%5==0:
        print(n*2)
