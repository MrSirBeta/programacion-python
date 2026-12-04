# Ejercicio 125: Manejo de error, división entera de cada uno de los elementos de la lista N entre el entero M (1 entero y 1 lista) M y N
#
# Enunciado original:
# Cree un programa en python 3 que solicite por consola un entero M y una lista N. Posteriormente,
# usando el manejor de errores imprima sucesivamente por pantalla la división entera de cada uno de
# los elementos de la lista N entre el entero M. En caso de que el elemento de N sea un string, el
# mensaje de error que se debe mostrar es "No valido". En caso de que haya alguna división por cero,
# el mensaje de error debe ser "No se puede dividir por cero".
#
M=int(input("Ingrese un numero entero \n"))
N=eval(input("Ingrese una lista \n"))
for i in N:
    try:
        div=i//M
        print(div)
    except TypeError:
        print("No valido")
    except ZeroDivisionError:
        print("No se puede dividir por cero")
