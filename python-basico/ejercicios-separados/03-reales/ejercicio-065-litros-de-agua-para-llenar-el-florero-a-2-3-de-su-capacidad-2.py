# Ejercicio 65: Litros de agua para llenar el florero a 2/3 de su capacidad. (2 reales) N y M
#
# Enunciado original:
# Escriba un programa en python 3 que solicite por consola dos números, N y M respectivamente. Luego
# utilice el número ingresado en el siguiente ejercicio:
# Un florero con forma cilíndrica tiene un diámetro interior de N cm y su altura es de M cm. Calcule e
# imprima cuantos litros de agua se necesitan si se quiere llenar el florero a 2/3 de su capacidad.
#
N=float(input("Ingrese un numero \n"))
M=float(input("Ingrese un numero \n"))
r=N/2
v=3.14*(r**2)*M
l=v*2/3
print(round(l,1))
