# Ejercicio 74: Ortografía “cion” (1 texto)
#
# Enunciado original:
# Una maestra quiere diseñar un programa que corrija rápidamente las faltas ortográficas de sus
# estudiantes en las palabras terminadas en "ción" a las cuales no les pongan tilde. Cree un programa
# en python que solicite por consola un texto M, busque las palabras terminadas en "ción" ( en
# cualquier presentación "Ción", "CIÓN","CIÓn", etc) que NO esten tildadas, ponga en mayúscula toda la
# palabra no tildada. Finalmente imprima el nuevo texto en minúscula por pantalla, exceptuando las
# palabras corregidas que se imprimen en mayúscula .
#
M=str(input("Ingrese un texto \n"))
t=M.split()
c=[]
c1=[]
for i in t:
    x=i.upper()
    if x.find("CION")!=int(-1):
        c.append(x)
    else:
        c.append(i.lower())
z=" ".join(c)
print(z)
