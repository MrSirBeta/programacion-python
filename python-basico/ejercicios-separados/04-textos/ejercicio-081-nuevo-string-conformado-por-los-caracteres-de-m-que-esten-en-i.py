# Ejercicio 81: Nuevo string conformado por los caracteres de M que estén en índices pares (1 texto) M
#
# Enunciado original:
# Cree un programa en python 3 que solicite por consola una palabra M. El programa debe crear un nuevo
# string conformado por los caracteres de M que estén en indices pares (0,2,4...) y finalmente debe
# imprimir dicho nuevo string.
#
M=str(input("Ingrese una palabra \n"))
c=[]
for i in range(len(M)):
    if i%2==0:
        c.append(M[i])
print("".join(c))
