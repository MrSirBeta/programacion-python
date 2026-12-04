# Ejercicio 34: Cantidad de galones de leche que produce cada vaca (1entero) N
#
# Enunciado original:
# Escriba un programa en python 3 que solicite por consola un número entero N, luego utilice el número
# ingresado en el siguiente ejercicio:
# El grupo de segundo grado del colegio Salamanca, visita una finca para aprender sobre la producción
# de leche. Ellos aprenden que N vacas en una finca deben ser ordeñadas dos veces al día. Las vacas
# producen 1050 galones de leche por semana. Imprima la cantidad de galones de leche que produce cada
# vaca al día aproximado a DOS cifras decimales.
#
N=int(input("Ingrese un numero entero \n"))
gln=1050/float(N)
vaca=gln/7
vaca=round(vaca, 2)
print(vaca)
