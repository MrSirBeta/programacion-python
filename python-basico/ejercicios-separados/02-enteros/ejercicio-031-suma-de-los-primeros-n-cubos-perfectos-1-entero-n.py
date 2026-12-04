# Ejercicio 31: Suma de los primeros N cubos perfectos (1 entero) N
#
# Enunciado original:
# Escriba un programa en python 3 que solicite por consola un número entero N, luego calcule e imprima
# la suma de los primeros N cubos perfectos.
#
N=int(input( "Ingrese un numero entero \n"))
acumulador=0
for i in range(0,N):
    cua=i**3
    acumulador=acumulador+cua
print(acumulador)
