# Ejercicio 32: Primeros N múltiplos de 5 (1 entero) N
#
# Enunciado original:
# Escriba un programa en python 3 que solicite por consola un número entero N, luego calcule
# los primeros N números múltiplos de 5 e imprímalos en una lista.
#
N=int(input("Ingrese un numero entero \n"))
lista=[]
for i in range(0,N):
    mul=i*5
    lista.append(mul)
print(lista)
