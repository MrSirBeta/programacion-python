# Ejercicio 84: Concatene en un solo string todos los elementos de dicha lista que tengan máximo dos caracteres (1 texto) M
#
# Enunciado original:
# Cree un programa en python 3 que solicite por consola un texto M. Posteriormente forme una lista con
# dicho texto y luego concatene en un solo string todos los elementos de dicha lista que tengan más de
# dos caracteres. Finalmente imprima dicho string por pantalla.
#
M=str(input("Ingrese un texto \n"))
c=M.split()
l=[]
for i in c:
    if len(i)<=2:
        l.append(i)
print("".join(l))
