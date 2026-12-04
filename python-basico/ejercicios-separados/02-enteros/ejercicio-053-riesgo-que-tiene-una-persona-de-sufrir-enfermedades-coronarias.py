# Ejercicio 53: Riesgo que tiene una persona de sufrir enfermedades coronarias (2 enteros) N y M
#
# Enunciado original:
# Escriba un programa en python 3 que solicite por consola dos números enteros N y M, luego utilice
# los números ingresados en el siguiente ejercicio:
# La siguiente imagen muestra el riesgo que tiene una persona de sufrir enfermedades coronarias:
# Imprima el riesgo de una persona que tiene un IMC de N y M años.
#
N = int(input("Ingrese un numero entero \n"))
M = int(input("Ingrese un numero entero \n"))
if N>=22 and M<45:
    print("medio")
elif N>=22 and M>=45:
    print("alto")
elif N<22 and M<45:
    print("bajo")
else:
    print("medio")
