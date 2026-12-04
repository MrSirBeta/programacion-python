# Ejercicio 122: Hora a la que se levanta una persona (1 entero y 1 texto) (N y M)
#
# Enunciado original:
# Escriba un programa en python 3 que solicite por consola un número entero  N y un texto M, luego
# utilice el número y el texto ingresado en el siguiente ejercicio:
# N corresponde a la hora a la que se levanta una persona (formato 12 horas) en cualquier día (Solo
# horas cerradas: 1,2,3,4....12), M corresponde a un texto que indica si es am o pm. Teniedo en cuenta
# que temprano es de 5 am-12 pm (incluendo solo el extremo izquierdo), tarde es de 12 pm-6
# pm(incluyendo solo el extremo izquierdo) y noche es de 6 pm - 11 pm (incluyendo solo el extremo
# izquierdo). Si N es diferente de "am" o "pm" es un error. Imprima "Temprano", "Tarde", "Noche" o
# "Error" según sea el caso.
#
N=int(input("Ingrese un numero entero \n"))
M=str(input("Ingrese un texto \n"))
if M=="am" or M=="pm":
    if (12>N and N>=5) and (M=="am") :
        print("Temprano")
    elif (11>N and N>=6) and (M=="pm"):
        print( "Noche")
    else:
        print("Tarde")
else:
    print("Error")
