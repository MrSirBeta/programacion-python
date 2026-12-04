# Ejercicio 96: Perímetro de triangulo (1 LISTA) N
#
# Enunciado original:
# Escriba un programa en python 3 que solicite por consola una lista N con 2 elementos, luego utilice
# la lista ingresada en el siguiente ejercicio:
# El primer elemento de la lista N corresponde a la medida del lado de un triángulo, el segundo
# elemento corresponde a la medida de otro lado del mismo triangulo, la medida del tercer lado del
# triangulo es la mitad de la medida del primer lado más el segundo lado. Calcule el perimetro de
# dicho triangulo, ingreselo al final de la lista aproximado a una cifra decimal y si el perimetro
# aproximado es mayor que 20, imprima por pantalla la lista. En caso contrario, ingrese tambien al
# final de la lista el texto "Menor" y luego imprimala.
#
N=eval(input("Ingrese una lista \n"))
l1=N[0]
l2=N[1]
l3=((l1)*(0.5))+(l2)
p=l1+l2+l3
p=round(p,1)
if p>20:
    lista=[l1,l2,p]
    print(lista)
else:
    lista=[l1,l2,p,"Menor"]
    print(lista)
