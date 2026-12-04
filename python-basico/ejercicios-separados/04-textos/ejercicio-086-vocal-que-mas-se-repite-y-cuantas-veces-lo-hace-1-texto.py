# Ejercicio 86: Vocal que más se repite y cuantas veces lo hace (1 texto)
#
# Enunciado original:
# Cree un programa en python 3 que solicite un texto M por consola, posteriormente imprima una lista
# que contenga en primera posición la vocal (En mayúscula) del alfabeto que más veces aparece en el
# texto (Sea en mayúscula o en minúscula) y en segunda posición la cantidad de veces que aparece. En
# caso de haber dos vocales con igual cantidad máxima de apariciones, imprima la lista correspondiente
# a la que primero este en el orden ("a","e","i","o","u"). El número de apariciones debe ser un número
# entero.
#
M=str(input("Ingrese un texto \n"))
c=M.upper()
l=[]
a=c.count("A")
e=c.count("E")
i=c.count("I")
o=c.count("O")
u=c.count("U")
l.append(a)
l.append(e)
l.append(i)
l.append(o)
l.append(u)
if max(l)==a:
    print(["A",a])
elif max(l)==e:
    print(["E",e])
elif max(l)==i:
    print(["I",i])
elif max(l)==o:
    print(["O",o])
else:
    print(["U",u])
