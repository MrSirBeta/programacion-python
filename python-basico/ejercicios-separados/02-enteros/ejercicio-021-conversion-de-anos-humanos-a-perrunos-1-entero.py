# Ejercicio 21: Conversión de años humanos a perrunos (1 entero)
#
# Enunciado original:
# Escriba un programa en python 3 que solicite por consola un número entero, que corresponde a la
# cantidad de años humanos, y haga la conversión a años perrunos. Asegúrese que su programa funcione
# correctamente cuando la cantidad de años sea menor que 2 y cuando sea mayor. Su programa debe
# imprimir "Error" si se ingresa un número negativo. Imprima el resultado redondeado a una cifra
# decimal.
#
x=int(input("Ingrese un numero entero: \n"))
if 0<=x<=2.1:
    y=x*10.5
    print(round(y,1))
if x>2:
    y=21
    z=((x-2)*4)+y
    print(round(z,1))
if x<0:
    print("Error")
