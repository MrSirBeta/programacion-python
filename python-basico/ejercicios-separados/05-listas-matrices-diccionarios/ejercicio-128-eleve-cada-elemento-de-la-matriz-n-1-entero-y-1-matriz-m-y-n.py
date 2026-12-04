# Ejercicio 128: Eleve cada elemento de la matriz N (1 entero y 1 matriz) M y N
#
# Enunciado original:
# Cree un programa en python 3 que solicite por consola un entero M y una matriz N. Posteriormente
# eleve cada elemento de la matriz N al entero M. En caso de que algún elemento de N sea un string,
# mostrar por pantalla el mensaje de error "No valido" y en ese lugar poner un 0. Finalmente, imprimir
# por pantalla la matriz resultante.
#
M=int(input("Ingrese un numero entero \n"))
N=eval(input("Ingrese una matriz \n"))
for e in range(len(N)):
    for i in range(len(N[0])):
        if type(N[e][i])==str:
            N[e][i]=0
            print("No valido")
        else:
            N[e][i]=N[e][i]**M
print(N)
