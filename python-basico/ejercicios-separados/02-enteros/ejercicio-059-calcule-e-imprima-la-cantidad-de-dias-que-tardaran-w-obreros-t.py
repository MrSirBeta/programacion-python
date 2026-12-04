# Ejercicio 59: Calcule e imprima la cantidad de días que tardarán W obreros trabajando N horas diarias para construir una piscina de M kl (3 enteros)  W, N y M
#
# Enunciado original:
# Escriba un programa en python 3 que solicite por consola tres números enteros, W, N y M
# respectivamente. Luego utilice el número ingresado en el siguiente ejercicio:
# Para construir una piscina de 400kl de capacidad, 10 obreros, que trabajaron 8 horas diarias
# tardaran 60 días. Calcule e imprima la cantidad de días que tardarán W obreros trabajando N horas
# diarias para construir una piscina de M kl.
#
W=int(input("Ingrese un numero entero \n"))
N=int(input("Ingrese un numero entero \n"))
M=int(input("Ingrese un numero entero \n"))
d=(10*8*60*M)/float(W*N*400)
print(round(d,1))
