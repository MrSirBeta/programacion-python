# Ejercicio 49: Cantidad de pesos que costará otra pieza de espuma acústica
#
# Enunciado original:
# Escriba un programa en python 3 que solicite por consola dos números enteros, N y M respectivamente.
# Luego utilice el número ingresado en el siguiente ejercicio:
# Una pieza de espuma acústica de 2.5 metros de largo y 80 centimetros de ancho cuesta 8000 pesos.
# Calcule e imprima la cantidad de pesos que costará otra pieza de espuma acústica, de la misma
# calidad, de N metros de largo y M metros de ancho.
#
N=int(input("Ingrese un numero \n"))
M=int(input("Ingrese un numero \n"))
N=N*10
M=M*10
pesos=(N*M*8000)/(2.5*80)
print(int(pesos))
