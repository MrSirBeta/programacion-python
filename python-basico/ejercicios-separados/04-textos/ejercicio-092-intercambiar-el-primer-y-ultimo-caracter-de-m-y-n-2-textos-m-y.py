# Ejercicio 92: Intercambiar el primer y último carácter de M y N (2 textos) M y N
#
# Enunciado original:
# Cree un programa en python 3 que solicite dos palabras M y N por consola (En las cuales no se repite
# un carácter dentro de una palabra). Posteriormente intercambie el primer carácter de M por el primer
# carácter de N, así mismo el primer carácter de N por el primer carácter de M. Repita el proceso
# anterior para la ultimo carácter de cada palabra. Guarde las dos nuevas palabras e imprimalas por
# pantalla.
#
M=str(input("Ingrese una palabra \n"))
N=str(input("Ingrese una palabra \n"))
n1=N.replace(N[0], M[0])
n2=M.replace(M[0],N[0])
n3=n1.replace(N[len(N)-1],M[len(M)-1])
n4=n2.replace(M[len(M)-1],N[len(N)-1])
print(n4)
print(n3)
