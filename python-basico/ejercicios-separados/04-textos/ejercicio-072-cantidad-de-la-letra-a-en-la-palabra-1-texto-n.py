# Ejercicio 72: Cantidad de la letra “a” en la palabra (1 texto) N
#
# Enunciado original:
# Escriba un programa en python 3 que solicite por consola un texo  N, luego utilice el texto
# ingresado en el siguiente ejercicio:
# Usualmente, la palabra N tiene más de dos letras "a". Se desea saber si dicho número de "a" que
# contiene la palabra es por lo menos 2,igual a 2 o menor que 2. Si el numero de "a" en la palabra es
# mayor que dos, imprima "Mayor". Si es exactamente 2, imprima "Dos". Si es menor que 2, imprima
# "Menor".
#
N=str(input("Ingrese un texto \n"))
c=N.count("a")
if c>2:
    print("Mayor")
elif c==2:
    print("Dos")
else:
    print("Menor")
