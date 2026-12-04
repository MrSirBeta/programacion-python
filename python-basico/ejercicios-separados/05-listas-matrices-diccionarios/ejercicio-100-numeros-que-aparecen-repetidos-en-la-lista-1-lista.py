# Ejercicio 100: Números que aparecen repetidos en la lista (1 Lista)
#
# Enunciado original:
# Escriba un programa en Python 3 que solicite una lista de números enteros por
# consola e imprima otra lista con los números que aparecen repetidos en la lista de entrada, sólo una
# vez por número repetido, los repetidos deben aparecer en su orden de aparición. Si no existen
# elementos repetidos imprima la lista vacía.
#
l1=eval(input("Ingrese una lista \n"))
l=[]
l2=[]
for i in l1:
    if l1.count(i) > 1:
        l.append(i)
        for e in l:
          if e not in l2:
            l2.append(e)
print(l2)
