# Ejercicio 23: Edad de una persona (1 entero)
#
# Enunciado original:
# Escriba un programa en python 3 que solicite por consola un número entero, este corresponde a la
# edad de una persona. Si el número está entre 0 y 17, imprima el mensaje "Es menor de edad". Si el
# número solicitado es mayor o igual a 18, solicite por consola un texto. Si el texto es "s" imprima
# "Puede entrar", de lo contrario imprima "No puede entrar".
#
edad = int(input("Ingrese una edad: \n"))
if edad>=0 and edad<=17:
    print("Es menor de edad")
else:
    ide = str(input("Tiene cedula (s-n)\n"))
    if ide == "s":
        print("Puede entrar")
    else:
        print("No puede entrar")
