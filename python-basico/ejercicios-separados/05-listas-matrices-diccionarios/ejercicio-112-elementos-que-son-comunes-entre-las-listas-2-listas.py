# Ejercicio 112: Elementos que son comunes entre las listas (2 listas)
#
# Enunciado original:
# Escriba un programa en Python 3 que solicite por consola dos listas e imprima una lista que contiene
# solo los elementos que son comunes entre las listas (sin duplicados). Asegúrese de que su programa
# funcione con dos listas de diferentes tamaños.
#
def listas(a, b):
    lista_final = []
    for i in a:
        if (i not in lista_final) and (i in b):
            lista_final.append(i)
    return lista_final
l1=eval(input("Ingrese una lista \n"))
l2=eval(input("Ingrese una lista \n"))
comunes=listas(l1,l2)
print(comunes)
