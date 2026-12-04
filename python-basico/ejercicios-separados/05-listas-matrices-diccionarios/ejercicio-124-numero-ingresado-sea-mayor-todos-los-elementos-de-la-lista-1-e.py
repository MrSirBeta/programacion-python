# Ejercicio 124: Número ingresado sea mayor TODOS los elementos de la lista (1 entero y 1 lista)
#
# Enunciado original:
# Escriba un programa de Python 3 que solicite por consola una lista con números reales y un número
# entero. En caso de que a el número ingresado sea mayor  TODOS los elementos de la lista
# imprima "Mayor", por el contrario, en caso de que el número ingresado sea menor a TODOS los
# elementos de la lista imprima la suma de todos los elementos de la lista y el número. Si no se
# cumplen los casos anteriores imprima "No cumple".
#
a=eval(input("Ingrese una lista \n"))
b=int(input("Ingrese un numero entero \n"))
suma=0
lista=[]
for i in a:
    if b>i:
        lista.append(i)
        if lista==a:
            print("Mayor")
    elif b<i:
        lista.append(i)
        suma=suma+i
        if lista==a:
            print(suma+b)
    else:
        print("No cumple")
