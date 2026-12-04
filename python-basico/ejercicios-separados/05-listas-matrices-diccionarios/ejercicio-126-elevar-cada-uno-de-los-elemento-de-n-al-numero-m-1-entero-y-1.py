# Ejercicio 126: Elevar cada uno de los elemento de N al número M (1 entero y 1 lista) M y N
#
# Enunciado original:
# Cree un programa en python 3 que solicite por consola un entero M y una lista N. Posteriormente,
# usando el manejo de errores, imprima sucesivamente por pantalla el resultado de elevar cada uno de
# los elemento de N al número M. En caso de que el elemento de N sea un string, el mensaje de error
# que se debe mostrar es "No valido" e imprimir el valor del elemento de N.
#
M=int(input("Ingrese un numero entero \n"))
N=eval(input("Ingrese una lista \n"))
for i in N:
    if type(i)==int:
        print(i**M)
    else:
        print("No valido")
        print(i)
