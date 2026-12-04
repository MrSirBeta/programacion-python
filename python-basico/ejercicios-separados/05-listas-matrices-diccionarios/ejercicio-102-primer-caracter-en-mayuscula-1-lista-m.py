# Ejercicio 102: Primer carácter en mayúscula (1 lista) M
#
# Enunciado original:
# Cree un programa en python 3 que solicite por consola una lista M de palabras. De dicha lista
# obtenga otra lista N que guarde con el primer carácter en mayúscula las palabras de M que tienen más
# de 4 caracteres. Finalmente imprima la lista N por pantalla.
#
M=eval(input("Ingrese una lista \n"))
N=[]
for i in M:
    if len(i)>4:
        N.append(i.capitalize())
print(N)
Lista M palabras (lista 1)
