# Ejercicio 42: Área de un rectángulo (2 enteros) N y M
#
# Enunciado original:
# Escriba un programa en python 3 que solicite por consola dos números, N y M respectivamente. Luego
# utilice el número ingresado en el siguiente ejercicio:
# Calcule e imprima el área de un rectángulo que tiene como perímetro N metros y el ancho de uno de
# sus lados es M metros.
#
N=float(input("Ingrese un numero \n"))
M=float(input("Ingrese un numero \n"))
h=N-(2*M)
area=(h/2)*M
print(round(area,1))
