# Ejercicio 95: Concatenado al principio con los dos primeros caracteres de M y concatenado al final con los dos últimos caracteres de M y viceversa (2 textos) N y M
#
# Enunciado original:
# Cree un programa en python 3 que solicite por consola dos strings N y M. El programa debe crear dos
# nuevos strings. El primero compuesto por el string N, concatenado al principio con los dos primeros
# caracteres de M y concatenado al final con los dos últimos caracteres de M. El segundo compuesto por
# el string M, concatenado al principio con los dos primeros caracteres de N y concatenado al final
# con los dos últimos caracteres de N. Finalmente, imprima ambos nuevos strings en su respectivo
# orden.
#
N=str(input("Ingrese un string \n"))
M=str(input("Ingrese un string \n"))
n=len(N)
m=len(M)
a=M[0:2]+N+M[m-2:m]
b=N[0:2]+M+N[n-2:n]
print(a)
print(b)
