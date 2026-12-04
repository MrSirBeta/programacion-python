# Ejercicio 36: Si el número es mayor que 17, imprima el doble de la diferencia entre el número y 17 (1 entero)
#
# Enunciado original:
# Escriba un programa en Python 3 solicite por consola un número entero, si el número es mayor que 17,
# imprima el doble de la diferencia entre el número y 17, en caso contrario imprima No es mayor.
#
n=int(input("Ingrese un numero entero \n"))
if n>17:
    print(2*(n-17))
else:
    print("No es mayor")
