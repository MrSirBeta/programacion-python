# Ejercicio 29: Meses de estudiar y vacaciones (1 entero)
#
# Enunciado original:
# Escriba un programa en python 3 que solicite por consola un número entero correspondiente a
# un número de mes entre 1 y 12 e imprima "Semestre" si es un mes en el que se estudia o "Vacaciones"
# si es un mes en el que no se estudia. En caso de que sea un mes en el que se estudia, deberá
# imprimir "1" si está en el primer semestre del año, o "2" si está en el segundo. Adicionalmente,
# deberá verificar que el número ingresado corresponda un número de mes válido, en caso contrario
# deberá imprimir "Error".
# Los meses de estudio son desde Febrero hasta Junio (Inclusive) y desde Agosto hasta Noviembre
# (Inclusive)
#
n=int(input("Ingrese un numero entero: \n"))
if n>=1 and n<=12:
    if (n>=2 and n<=6) or (n>=8 and n<=11):
        print("Semestre")
        if (n>=1 and n<=6):
            print(1)
        else:
            print(2)
    else:
        print("Vacaciones")
else:
    print("Error")
