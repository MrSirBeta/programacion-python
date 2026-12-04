# Ejercicio 26: 48 mujeres más que hombres (1 entero) N
#
# Enunciado original:
# Escriba un programa en python 3 que solicite por consola un número entero, N. Luego utilice el
# número ingresado en el siguiente ejercicio:
# En un concierto hay N personas. Si sabemos que hay 48 mujeres más que hombres. Calcule e imprima
# cuantas mujeres hay en el concierto.
# **Importe la librería math para usar la función floor(x), que permite obtener el piso de un número
# (El entero más cercano hacia abajo). Ejemplo: math.floor(14.3) = 14.
#
N=int(input("Ingrese un numero entero \n"))
import math
m=(N+48)/2
print(math.floor(m))
