# Ejercicio 80: Ciclo while número indefinido de palabras hasta recibir una palindroma (1 texto)
#
# Enunciado original:
# Cree un programa en python 3 que solicite palabras indeterminadamente hasta que reciba una palabra
# palindroma (palabra que se lee igual al derecho y al revés). Posteriormente guarde todas las
# palabras ingresadas (Incluida la palindroma) en una lista. Luego, las palabras que estén en indices
# pares, las sobrescriba en mayúscula y las que estén en posiciones impares, las sobrescriba con la
# primera letra en mayúscula. Finalmente, imprima la lista resultante.
#
n=1
l=[]
c=[]
while n==1:
    x=input("Ingrese una palabra \n")
    l.append(x)
    z=x[::-1]
    if x==z:
        n=2
for i in range(len(l)):
    if i%2==0:
        a=l[i].upper()
        c.append(a)
    else:
        a=l[i].capitalize()
        c.append(a)
print(c)
