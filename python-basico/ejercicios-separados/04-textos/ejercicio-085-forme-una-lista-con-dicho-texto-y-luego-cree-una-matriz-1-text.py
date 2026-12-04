# Ejercicio 85: Forme una lista con dicho texto y luego cree una matriz (1 texto) M
#
# Enunciado original:
# Cree un programa en python 3 que solicite por consola un texto M. Posteriormente forme una lista con
# dicho texto y luego cree una matriz, donde cada uno de sus elementos corresponde a una lista que en
# su primera posición tiene la palabra extraída de la lista formada anteriormente y en segunda
# posición contiene el numero de caracteres de dicha palabra. Finalmente imprima la matriz.
#
M=str(input("Ingrese un texto \n"))
c=M.split()
l=[]
for i in c:
    l.append([i,len(i)])
print(l)
