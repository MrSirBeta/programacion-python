# Ejercicio 75: Censurar algunas palabras de los textos (1 texto) M
#
# Enunciado original:
# En una extraña universidad se decidió censurar algunas palabras de los textos. Las palabras a
# censurar son: "Guerra" en cualquier presentación ("GuErra","GUErra", "GUERRA", etc), "Sol" en
# cualquier presentación ("SoL","sol",etc), "Casa" en cualquier presentación ("CASA", "CAsa","casa",
# etc). Cree un programa en python 3 que solicite un texto M por consola, busque las palabras a
# censurar y en su lugar ponga "#!*?", en caso que de las palabras censuradas sean parte de otra
# palabra, convierta toda la palabra a mayúscula( ejemplo: "Solidaridad" cambiaría por
# "#!*?IDARIDAD"), posteriormente imprima todo el nuevo texto en minúscula excepto las palabras
# modificadas que se imprimen en mayúscula.
#
M=str(input("Ingrese un texto \n"))
c=[]
x=M.split()
for i in x:
    z=i.upper()
    if ("GUERRA" in z):
        a=z.replace("GUERRA", "#!*?")
        c.append(a)
    elif "SOL" in z:
        b=z.replace("SOL", "#!*?")
        c.append(b)
    elif "CASA" in z:
        d=z.replace("CASA","#!*?")
        c.append(d)
    else:
        c.append(i)

print(" ".join(c))
