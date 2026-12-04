# Ejercicio 30: Primeros N cuadrados perfectos (1 entero) N
#
# Enunciado original:
# Escriba un programa en python 3 que solicite por consola un número entero N, luego encuentre los
# primeros N cuadrados perfectos e imprímalos en una lista.
#
N=int(input("Ingrese un numero entero \n"))
lista=[]
for i in range(0,N):
    cua=i**2
    lista.append(cua)
print(lista)
