# Ejercicio 78: Ciclo while numero indefinido de palabras mayor palabra con A (1 texto)
#
# Enunciado original:
# Escriba un programa en python 3 que solicite un numero indefinido de palabras (Todas las entradas
# son en minúscula), hasta que se le ingrese la palabra "fin". El programa debe guardar todas las
# palabras en una lista (sin la palabra "fin"). Posteriormente el programa debe imprimir la lista
# entera y en otra linea la palabra de la lista que con tiene mayor cantidad de "a".
#
c=[]
c1=[]
x=True
while x==True:
    p=input("Ingrese una palabra \n")
    c.append(p)
    if p=="fin":
        x=False

print(c[0:len(c)-1])
for j in c[0:len(c)-1]:
    z=j.count("a")
    c1.append(z)

ma=max(c1)
for e in range(len(c1)):
    if c1[e]==ma:
        print(c[e])
