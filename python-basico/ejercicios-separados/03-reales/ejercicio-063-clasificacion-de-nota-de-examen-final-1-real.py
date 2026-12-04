# Ejercicio 63: Clasificación de nota de examen final (1 real)
#
# Enunciado original:
# Escriba un programa en python 3 que solicite un numero real, correspondiente a la nota de un
# examen y la clasifique entre "Excelente", "Sobresaliente, "Aceptable", "Insuficiente" y
# "Deficiente".
# Si la nota es "Insuficiente" o "Deficiente", imprima la diferencia de la nota ingresada con
# la menor nota que habría que tenido que ingresar para obtener "Aceptable" redondeada a dos cifras
# decimales.
# Para clasificar una nota según su valor:
# Una nota mayor igual a 0.0 y menor que 1.5 es "Deficiente"
# Una nota mayor igual a 1.5 y menor que 3.0 es "Insuficiente"
# Una nota mayor igual a 3.0 y menor que 4.0 es "Aceptable"
# Una nota mayor igual a 4.0 y menor que 5.0 es "Sobresaliente"
# Una nota igual a 5.0 es "Excelente"
# Si la nota ingresada no se encuentra entre el rango de notas a clasificar, imprima "No es una nota
# valida".
#
n=float(input("Ingrese una nota: \n"))
if n>= 0.0 and n<1.5:
    print("Deficiente")
    dif=(3.0-n)
    print(round(dif,2))
elif n>= 1.5 and n<3.0:
    print( "Insuficiente")
    dif=(3.0-n)
    print(round(dif,2))
elif n>= 3.0 and n<4.0:
    print("Aceptable")
elif n>= 4.0 and n<5.0:
    print("Sobresaliente")
elif n==5:
    print("Excelente")
else:
    print("No es una nota valida")
