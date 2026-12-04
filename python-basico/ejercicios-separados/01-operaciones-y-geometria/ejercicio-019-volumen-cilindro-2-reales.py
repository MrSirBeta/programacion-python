# Ejercicio 19: Volumen (cilindro) (2 reales)
#
# Enunciado original:
# Escriba un programa en python 3 que solicite por consola dos números reales, el primer número
# corresponde a la altura de un cilindro y el segundo número corresponde al radio de este. Calcule y
# muestre el volumen del cilindro. Para este ejercicio considere π = 3.14
#
h=float(input("Ingrese un numero real \n"))
r=float(input("Ingrese un numero real \n"))
volumen=h*(r**2)*3.14
print(volumen)
