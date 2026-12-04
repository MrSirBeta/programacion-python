# Ejercicio 11: Perímetro (trapecio isósceles)
#
# Enunciado original:
# Escriba un programa en python 3 que solicite por consola tres números reales, el primer número
# corresponde a la longitud de la base menor de un trapecio isósceles, el segundo número corresponde a
# la longitud de su base mayor y el tercer número corresponde a la longitud de los dos lados laterales
# de dicho trapecio. Calcule y muestre el perímetro de este.
#
n1=float(input("Ingrese un numero real \n"))
n2=float(input("Ingrese un numero real \n"))
n3=float(input("Ingrese un numero real \n"))
perimetro=n1+n2+(n3*2)
print(perimetro)
