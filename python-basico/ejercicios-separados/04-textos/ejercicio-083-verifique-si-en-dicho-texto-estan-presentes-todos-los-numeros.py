# Ejercicio 83: Verifique si en dicho texto están presentes todos los números entre 1 y 5 (1 texto) M
#
# Enunciado original:
# Cree un programa en python 3 que solicite un texto M por consola, posteriormente verifique si en
# dicho texto (En el texto no vienen flotantes y solo números entre 0-9), están presentes todos los
# números entre 1 y 5 (incluidos ambos extremos). En caso de que todos los números estén presentes,
# realice la sumatoria de estos  y muéstrela por pantalla. En caso contrario, imprima el número entero
# 0 por pantalla. La sumatoria impresa debe ser un entero.
#
M=str(input("Ingrese un texto \n"))
suma=0
l=[]
for i in M:
    if i.isdigit()==True:
        l.append(i)
if ("1" and "2" and "3" and "4" and "5")in l:
    for e in l:
        if e=="1" or e=="2" or e=="3" or e=="4" or e=="5":
            suma+=int(e)
    print(suma)
else:
    print(0)
