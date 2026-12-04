# Ejercicio 113: La sumatoria de los elementos de la lista N y calcule la sumatoria de los elementos de la lista M. (2 lista)
#
# Enunciado original:
# Escriba un programa en python 3 que solicite por consola una lista N y una lista M, ambas númericas
# de 3 elementos, luego utilice las listas ingresadas en el siguiente ejercicio:
# Calcule la sumatoria de los elementos de la lista N y calcule la sumatoria de los elementos de la
# lista M. Si la sumatoria de N es mayor que la de M, verifique si la suma de N es por lo menos 50. Si
# la suma de N es por lo menos 50, añada 50 al final de la lista N e imprimala por pantalla. En caso
# de que la suma sea menor a 50, añada 0 al final de la lista N e imprimala por pantalla. En caso de
# que la sumatoria de M sea mayor, agregue al final de M la sumatoria de N e imprima M por pantalla.
# Si las sumatorias de N y M son iguales, imprima por pantalla "Iguales"
#
N=eval(input("Ingrese una lista \n"))
M=eval(input("Ingrese una lista \n"))
s1=N[0]+N[1]+N[2]
s2=M[0]+M[1]+M[2]
if s1>s2:
    if s1>=50:
        N.append(50)
        print(N)
    else:
        N.append(0)
        print(N)
elif s1==s2:
    print("Iguales")
else:
    M.append(s1)
    print(M)
