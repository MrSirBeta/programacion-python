# Ejercicio 104: Medida de un lado de un triángulo (1 lista) N
#
# Enunciado original:
# Escriba un programa en python 3 que solicite por consola una lista N con 2 elementos, luego utilice
# la lista ingresada en el siguiente ejercicio:
# El primer elemento de la lista N corresponde a la medida del lado de un triangulo, el segundo
# elemento corresponde a la medida de otro lado del mismo triangulo, la medida del tercer lado del
# triangulo es la mitad de la medida del primer lado más el segundo lado. Calcule el perimetro de
# dicho triangulo, ingreselo al final de la lista aproximado a una cifra decimal y si el perimetro
# aproximado es mayor que 20, imprima por pantalla la lista. En caso contrario, ingrese tambien al
# final de la lista el texto "Menor" y luego imprimala.
#
N=eval(input("Ingrese una lista \n"))
tercerlado=(N[0]/float(2))+N[1]
perimetro=N[0]+N[1]+tercerlado
N.append(round(perimetro,1))
if perimetro>20:

    print(N)
else:
    N.append("Menor")
    print(N)
