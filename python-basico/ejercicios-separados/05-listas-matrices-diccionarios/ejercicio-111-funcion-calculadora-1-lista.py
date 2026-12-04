# Ejercicio 111: Función Calculadora (1 lista)
#
# Enunciado original:
# Cree una funcion en python 3 llamada Calculadora, que reciba como parámetro una lista compuesta por
# 3 elementos. Los dos primeros elementos de la lista corresponden a números enteros y el tercer
# elemento es un operador (*,/,+,-), la función debe realizar la operación que indique el tercer
# elemento, entre el primer y segundo elemento. Ejemplo: [3,4,"+"] significa 3+4. Finalmente debe
# imprimir el resultado de dicha operación. En caso de que la operación sea una división, el resultado
# debe aproximarse a 1 cifra decimal usando la función round().
#
def Calculadora(N):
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
