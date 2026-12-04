# Ejercicio 48: Cantidad de dinero en pesos que invirtió un segundo socio (2 enteros) N y M
#
# Enunciado original:
# Escriba un programa en python 3 que solicite por consola dos números enteros, N y M respectivamente.
# Luego utilice el número ingresado en el siguiente ejercicio:
# En el banco de México, Pepito invirtió 7000 pesos durante 5 meses y gano 1200 pesos. Calcule e
# imprima la cantidad de dinero en pesos que invirtió un segundo socio (en el mismo banco de México)
# donde ganó N pesos si los invirtió durante M meses.
#
N=int(input("Ingrese un numero entero \n"))
M=int(input("Ingrese un numero entero \n"))
gan=(7000*5*N)/float((M*1200))
print(round(gan,1))
