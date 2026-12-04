# Ejercicio 47: Dueños de una finca cantidad de plata que les sobra (2 enteros) N y M
#
# Enunciado original:
# Escriba un programa en python 3 que solicite por consola dos números enteros, N y M respectivamente.
# Luego utilice el número ingresado en el siguiente ejercicio:
# Los dueños de una finca quieren saldar las 12 cuotas pendientes de €2.500 de un corral que
# compraron. También quieren pagar a cada uno de sus 39 empleados un bono de €850. Quieren comprar una
# máquina cuyo costo es de €4.386, y decidieron pagar una deuda de €5.489. Para ello ahorraron este
# año €N y tienen ahorrados de años anteriores €M. Calcule e imprima la cantidad de plata que les
# sobra.
#
N=int(input("Ingrese un numero entero \n"))
M=int(input("Ingrese un numero entero \n"))
din=N+M
sob=din-73025
print(sob)
