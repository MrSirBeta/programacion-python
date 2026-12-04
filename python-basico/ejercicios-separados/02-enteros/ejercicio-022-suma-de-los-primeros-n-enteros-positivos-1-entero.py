# Ejercicio 22: Suma de los primeros n enteros positivos (1 entero)
#
# Enunciado original:
# Escribe un programa en Python 3 que solicite por consola un número entero positivo n e imprima la
# suma de los primeros n enteros positivos.
#
n=int(input("Ingrese un numero entero \n"))
acumulador = 0
for i in range(0,n+1):
    if i/1 > 0:
        acumulador = acumulador + i
print(acumulador)
