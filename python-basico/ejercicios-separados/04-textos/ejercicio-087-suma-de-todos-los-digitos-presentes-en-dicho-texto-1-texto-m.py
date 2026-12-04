# Ejercicio 87: Suma de todos los dígitos presentes en dicho texto (1 texto) M
#
# Enunciado original:
# Cree un programa en python 3 que solicite por consola un texto M. Luego, realice la suma de todos
# los dígitos presentes en dicho texto (números del 0-9). Finalmente si dicha suma es mayor a 15,
# imprima "Mayor" por pantalla. En caso de que sea igual, imprima por pantalla "Igual". En caso
# contrario, imprima "Menor" por pantalla.
#
M=str(input("Ingrese un texto \n"))
suma=0
for i in M:
    if i.isdigit()==True:
        suma+=int(i)
if suma>15:
    print("Mayor")
elif suma==15:
    print("Igual")
else:
    print("Menor")
