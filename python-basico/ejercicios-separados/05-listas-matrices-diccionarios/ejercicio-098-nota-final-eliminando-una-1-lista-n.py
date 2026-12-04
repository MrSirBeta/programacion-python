# Ejercicio 98: Nota final eliminando una (1 lista) N
#
# Enunciado original:
# Escriba un programa en python 3 que solicite por consola una lista, luego utilice la lista ingresada
# en el siguiente ejercicio
# La lista ingresada contiene cuatro números reales pertenecientes a cuatro practicas calificadas en
# un curso. La nota final del curso se calcula eliminando la nota menor y promediando las notas
# restantes. Calcule e imprima en líneas diferentes, la nota eliminada y luego, la notal final del
# curso.
# Además, en otra línea, imprima “Pasa” en caso de que la nota final sea mayor o igual a 3.0. En caso
# de que la nota sea menor a 3.0 imprima “Repite”.
#
N = eval(input("Ingrese una lista \n"))
n1=N[0]
n2=N[1]
n3=N[2]
n4=N[3]
minimo=min(N)
if minimo==n1:
    nota=(n2+n3+n4)/3.0
    print(n1)
    print(round(nota,1))
    if nota>=3.0:
        print("Pasa")
    else:
        print("Repite")
elif minimo==n2:
    nota=(n1+n3+n4)/3.0
    print(n2)
    print(round(nota,1))
    if nota>=3.0:
        print("Pasa")
    else:
        print("Repite")
elif minimo==n3:
    nota=(n2+n1+n4)/3.0
    print(n3)
    print(round(nota,1))
    if nota>=3.0:
        print("Pasa")
    else:
        print("Repite")
elif minimo==n4:
    nota=(n2+n3+n1)/3.0
    print(n4)
    print(round(nota,1))
    if nota>=3.0:
        print("Pasa")
    else:
        print("Repite")
