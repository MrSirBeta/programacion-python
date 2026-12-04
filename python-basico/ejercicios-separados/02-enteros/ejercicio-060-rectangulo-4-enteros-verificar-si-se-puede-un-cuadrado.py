# Ejercicio 60: Rectángulo (4 enteros) (verificar si se puede un cuadrado)
#
# Enunciado original:
# Escriba un programa en python 3 que solicite por consola cuatro números enteros correspondientes a
# los lados de un rectangulo. Verifique que con el tamaño de esos 4 lados se puede formar un cuadrado.
# Si se puede formar, imprima el área, si el área es mayor que 100 imprima "Es mayor", sino imprima
# "Es menor". Si no se forma un cuadrado, imprima "No es cuadrado"
#
l1=int(input("Ingrese un lado: \n"))
l2=int(input("Ingrese un lado: \n"))
l3=int(input("Ingrese un lado: \n"))
l4=int(input("Ingrese un lado: \n"))
if(l1==l2==l3==l4):
    area = l1**2
    print(area)
    if (area>100):
        print("Es mayor")
    else:
        print("Es menor")
else:
    print("No es cuadrado")
