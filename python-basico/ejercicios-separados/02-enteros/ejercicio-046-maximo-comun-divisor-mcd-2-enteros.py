# Ejercicio 46: Máximo Común Divisor (MCD) (2 enteros)
#
# Enunciado original:
# Escribe un programa en Python 3 que solicite dos números enteros positivos e imprima su Máximo Común
# Divisor (MCD).
#
def mcd(a, b):
	resto = 0
	while(b > 0):
		resto = b
		b = a % b
		a = resto
	return a
num1 = int(input("Ingrese un numero entero \n"))
num2 = int(input("Ingrese un numero entero \n"))
print(mcd(num1, num2))
