# Ejercicio 97: Simulación de calculadora (1 lista) N
#
# Enunciado original:
# Escriba un programa en python 3 que solicite por consola una lista N, luego utilice la lista
# ingresada en el siguiente ejercicio:
# La lista ingresada contiene en la primera y segunda posición dos números enteros. Además, en su
# tercera posición contiene uno de los siguientes símbolos: +, -, *, /
# Construya un programa que simule una calculadora e imprima el resultado de la operación (según el
# símbolo de la tercera posición) implementada a los dos primeros números de la lista.
# En el caso de la división, imprima el resultado de la división con una cifra decimal. Utilice la
# función round().
#
N = eval(input("Ingrese una lista \n"))
if N[2]=="+":
    suma=N[1]+N[0]
    print(suma)
elif N[2]=="-":
    resta=N[0]-N[1]
    print(resta)
elif N[2]=="*":
    mul=N[0]*N[1]
    print(mul)
else:
    l=N[1]
    div=N[0]/l
    div=round(div,1)
    print(div)
