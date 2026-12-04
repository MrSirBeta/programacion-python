# Ejercicio 127: Costos de 3 servicios con claves (1 lista,1 diccionario) (N y M)
#
# Enunciado original:
# Escriba un programa en python 3 que solicite por consola un diccionario N Y una lista númerica M,
# luego utilice la lista y el diccionario en el siguiente ejercicio:
# El diccionario M contiene los costos de 3 servicios con claves "Celular","Television","Internet".
# Verifique si la suma de los costos que almacena el diccionario es igual a la suma de los elementos
# de la lista M. Si los costos son iguales a la suma de la lista, verifique si los costos son mayores
# a 100000. Si los costos son mayores a 100000, añada al diccionario la clave "Costo" y guarde el
# valor 100000 en dicha clave e imprima el diccionario por pantalla. Si los costos no son mayores a
# 100000, añada al diccionario la clave "CostoTotal" y almanece en ella el total del costo de los
# servicios e imprima el diccionario por pantalla. Si la suma de los costos que almacena el
# diccionario es diferente a la suma de los elementos de la lista, añada al diccionario la clave
# "Lista" y guarde en ella la lista M, posteriormente imprima el diccionario por pantalla.
#
N=eval(input("Ingrese un diccionario \n"))
M=eval(input("Ingrese una lista \n"))
sumaN=N["Celular"]+N["Television"]+N["Internet"]
suma=0
for i in M:
    suma=suma+i
if suma==sumaN:
    if suma>100000:
        N["Costo"] = 100000
        print(N)
    else:
        N["CostoTotal"] = sumaN
        print(N)
else:
    N["Lista"]=M
    print(N)
