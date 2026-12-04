# Ejercicio 52: Grado de eficiencia de un operario de una fábrica de tornillos (2 enteros) N y M
#
# Enunciado original:
# Escriba un programa en python 3 que solicite por consola dos números enteros N y M, luego utilice
# los números ingresados en el siguiente ejercicio:
# Para obtener el grado de eficiencia de un operario de una fábrica de tornillos, se utilizan las
# siguientes condiciones, que se le imponen para un período de prueba:
# Menos de 200 tornillos defectuosos.
# Más de 10000 tornillos producidos.
# El grado de eficiencia se determina de la siguiente manera:
# Si no cumple ninguna de las condiciones, "Grado 5".
# Si sólo cumple la primera condición, "Grado 6".
# Si sólo cumple la segunda condición, "Grado 7".
# Si cumple las dos condiciones, "Grado 8".
# Imprima el grado de eficiencia de un operario que tiene N tornillos defectuosos y M tornillos
# producidos.
#
N = int(input("Ingrese un numero entero \n"))
M = int(input("Ingrese un numero entero \n"))
if N<200 and M>10000:
    print("Grado 8")
elif N>200 and M>10000:
    print("Grado 7")
elif N<200 and M<10000:
    print("Grado 6")
else:
    print("Grado 5")
