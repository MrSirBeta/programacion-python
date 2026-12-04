# Ejercicio 118: ¿Numero par o impar de filas? (1 matriz cuadrada) N
#
# Enunciado original:
# 27.Escriba un programa en python 3 que solicite por consola una matriz cuadrada N de elementos
# númericos y luego utilice la matriz ingresada en el siguiente ejercicio:
# Si la matriz contiene un numero par de filas, intercambie la primera y la ultima fila.
# Posteriormente realice la suma de los elementos de la ultima fila. Si dicha suma es mayor a 45,
# añada otra fila al final de la matriz, que sea igual a la primera fila e imprima la matriz por
# pantalla. Si la suma no es mayor a 45, añada otra fila al final de la matriz, que sea igual a la
# ultima fila e imprima la matriz por pantalla.
# Si la matriz contiene un numero impar de filas, realice la suma de los elementos de la ultima fila
# mas los elementos de la primera fila. Si dicha suma es mayor o igual a 60, añada a una lista primero
# la suma de la primera fila, luego la suma de la ultima fila e imprima la lista por pantalla. Si
# dicha suma es menor a 60, imprima la matriz.
#
N= [[1],[2],[3],]
d=len(N)

if d%2==0:
    a=N[0]
    N[0]=N[d-1]
    N[d-1]=a
    suma=0
    for i in N[0]:
        suma+=i
        if suma>45:
            matriz=N+[N[d-1]]
            print(matriz)
        else:
            matriz=N+[N[0]]
            print(matriz)
else:
    acumulador=0
    suma=0
    for i in N[0]:
        acumulador=acumulador+i
    for e in N[d-1]:
        suma=suma+e
    suma_final=acumulador+suma
    if suma_final>=60:
        lista.append(acumulador)
        lista.append(suma)
        print(lista)
    else:
        print(N)
