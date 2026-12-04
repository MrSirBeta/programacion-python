# Ejercicio 93: El programa debe buscar la palabra M dentro del string N (2 textos) N y M
#
# Enunciado original:
# Cree un programa en python 3 que solicite dos strings N,M por consola. El string N corresponde a un
# texto y el string M corresponde a una palabra. El programa debe buscar la palabra M dentro del
# string N. Si la palabra M no se encuentra dentro del texto, se debe imprimir por pantalla el texto
# al revés en mayúscula (de atrás hacia adelante). Si la palabra M sí se encuentra dentro del texto,
# se debe imprimir por pantalla la palabra que este inmediatamente después de esta con la primera
# letra en mayúscula. Se puede estar seguro que nunca se trata de buscar la última palabra del texto
# (Pues no tiene siguiente).
#
N=str(input("Ingrese un string \n"))
M=str(input("Ingrese un string \n"))
c=N.split()
if M in c:
    d=c.index(M)
    e=c[d+1]
    print(e.capitalize())
else:
    d=N[::-1]
    print(d.upper())
