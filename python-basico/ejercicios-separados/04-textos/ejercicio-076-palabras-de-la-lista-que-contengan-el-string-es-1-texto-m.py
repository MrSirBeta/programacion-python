# Ejercicio 76: Palabras de la lista que contengan el string "es" (1 texto) M
#
# Enunciado original:
# Escriba un programa en python 3 que solicite por consola un texto M, haga una lista con dicho texto
# e imprima las palabras de la lista que contengan el string "es".
#
M=str(input("Ingrese un texto \n"))
l=M.split()
for i in l:
    if "es" in i:
        print(i)
