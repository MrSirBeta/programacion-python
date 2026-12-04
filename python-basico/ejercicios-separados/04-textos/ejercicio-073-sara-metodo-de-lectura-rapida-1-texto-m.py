# Ejercicio 73: Sara método de lectura rápida (1 texto) M
#
# Enunciado original:
# Sara esta probando un nuevo método de lectura rápida que le recomendaron. De un texto, solo se
# fijara en las palabras que contienen mínimo 2 letras "a", guardara dichas palabras en una lista y
# luego las imprimirá por pantalla unas tras otra con el string " !! " como separador de cada una de
# ellas. Cree un programa en python 3 que solicite el texto M por consola y pruebe el método de
# lectura rápida de Sara.
#
M=str(input("Ingrese un texto \n"))
l=M.split()
l1=[]
l2=[]
for i in l:
    a="a"
    if "a" in i:
        l1.append(i)
for e in l1:
    for j in e:
        x=e.count("a")
    if x>=2:
        l2.append(e)
print(" !! ".join(l2))
