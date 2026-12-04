# Ejercicio 55: Cuánto dinero queda en total el vendedor luego de la donación a la fundación (2 enteros) N y M
#
# Enunciado original:
# Escriba un programa en python 3 que solicite por consola dos números enteros N y M, luego utilice
# los números ingresados en el siguiente ejercicio:
# Un vendedor de camisas quiere saber cuánto dinero obtendrá si vende N camisas a un precio de M pesos
# por unidad. El vendedor tiene una regla, si el dinero obtenido corresponde a un número par, dona a
# una fundación un total de $50 por cada camisa vendida. Si el dinero obtenido corresponde a un número
# impar, dona a una fundación un total de $25 por cada camisa vendida. Muestre por pantalla con cuánto
# dinero queda en total el vendedor en cada caso.
#
N=int(input("Ingrese un numero entero \n"))
M=int(input("Ingrese un numero entero \n"))
d=M*N
if d%2==0:
    dona=N*50
    dinero=d-dona
    print(dinero)
else:
    dona=N*25
    dinero=d-dona
    print(dinero)
