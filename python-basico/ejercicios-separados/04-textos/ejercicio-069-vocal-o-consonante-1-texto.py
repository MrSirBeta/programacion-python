# Ejercicio 69: Vocal o consonante (1 texto)
#
# Enunciado original:
# Escriba un programa en python 3 que solicite por consola un texto que debe corresponder a una sola
# letra y verifique si la letra ingresada es una vocal o una consonante, si la letra es vocal, imprima
# "Vocal", de lo contrario imprima "Consonante". Si el texto tiene más de una letra, imprimir "Error".
#
t=str(input("Ingrese una letra: \n"))
c=len(t)
if c==1:
    if t=="a" or t=="A" or t=="e" or t=="E" or t=="i" or t=="I" or t=="o" or t=="O" or t=="U" or t=="u":
        print("Vocal")2
    else:
        print("Consonante")
else:
    print("Error")
