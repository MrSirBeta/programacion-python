# Ejercicio 64: Cuanto recibe el hermano del medio (1 real) N
#
# Enunciado original:
# Escriba un programa en python 3 que solicite por consola un número, N. Luego utilice el número
# ingresado en el siguiente ejercicio:
# Los tres hermanos Goyenechea se reparten N euros. El mayor recibe el doble que el mediano y este el
# cuádruple que el pequeño. Calcule e imprima cuanto recibe el hermano del medio aproximado a DOS
# cifras decimales.
#
N=float(input("Ingrese un numero \n"))
b=N/13
euros=4*b
print(round(euros,2))
