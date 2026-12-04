# Ejercicio 99: Cantidad de elementos de la lista (1 lista) N
#
# Enunciado original:
# Escriba un programa en python 3 que solicite por consola una lista N, luego utilice la lista
# ingresada en el siguiente ejercicio:
# Cuente la cantidad de elementos en la lista. Si la cantidad de elementos es por lo menos 4, sume los
# dos primeros elementos y añadalos al final de la lista, luego imprima la lista. En caso contrario,
# intercambie los elementos de la primera y la ultima posición de la lista e imprimala.
#
N=eval(input("Ingrese una lista \n"))
c=len(N)
if c>=4:
    l=(N[0]+N[1])
    lista=N+[l]
    print(lista)
else:
    l=N[0]
    N[0]=N[c-1]
    N[c-1]=l
    print(N)
