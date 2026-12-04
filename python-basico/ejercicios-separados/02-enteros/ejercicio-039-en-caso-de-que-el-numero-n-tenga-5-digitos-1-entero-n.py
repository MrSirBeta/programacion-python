# Ejercicio 39: En caso de que el número N tenga 5 dígitos…(1 entero) N
#
# Enunciado original:
# Escriba un programa en python 3 que solicite por consola un número entero N, luego utilice el número
# ingresado en el siguiente ejercicio:
# En caso de que el número N tenga 5 dígitos, imprimir la suma de todos sus dígitos. Ademas, en caso
# de que la suma sea mayor a 10, imprimir en otra línea la palabra “Alerta”. Por otro lado, si el
# numero N no tiene 5 dígitos imprima "Error".
#
N = int(input("Ingrese un numero entero \n"))
N=str(N)
suma=0
for i in N:
    suma+=int(i)
if len(N)==5:
    print(suma)
    if suma>10:
        print("Alerta")
else:
    print("Error")
