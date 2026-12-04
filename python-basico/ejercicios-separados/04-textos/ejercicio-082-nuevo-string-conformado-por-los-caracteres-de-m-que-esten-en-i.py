# Ejercicio 82: Nuevo string conformado por los caracteres de M que estén en índices impares (1 texto) M
#
# Enunciado original:
# Cree un programa en python 3 que solicite por consola una palabra M. El programa debe crear un nuevo
# string conformado por los caracteres de M que estén en indices impares (1,3,5...) y finalmente debe
# imprimir dicho nuevo string.
#
M=str(input("Ingrese una palabra \n"))
c=[]
for i in range(len(M)):
    if i%2!=0:
        c.append(M[i])
print("".join(c))
