# Ejercicio 77: Ciclo while numero indefinido de palabras mayor palabra con E (1 texto)
#
# Enunciado original:
# Escriba un programa en python 3 que solicite un numero indefinido de palabras (Todas las entradas
# son en minúscula), hasta que se le ingrese un numero. El programa debe guardar todas las palabras en
# una lista. Posteriormente el programa debe imprimir la lista entera y en otra linea la palabra de la
# lista que con tiene mayor cantidad de "e".
#
c=[]
c1=[]
x=True
while x==True:
    p=input("Ingrese una palabra \n")
    c.append(p)
    for i in p:
        if i=="0" or i=="1" or i=="2" or i=="3" or i=="4" or i=="5" or i=="6" or i=="7" or i=="8" or i=="9":
            x=False

print(c[0:len(c)-1])
for j in c[0:len(c)-1]:
    z=j.count("e")
    c1.append(z)

ma=max(c1)
for e in range(len(c1)):
    if c1[e]==ma:
        print(c[e])
