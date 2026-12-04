# Ejercicio 56: Triangulo (3 enteros) (equilátero, isósceles (()), escaleno)
#
# Enunciado original:
# Escriba un programa en python 3 que solicite por consola tres números enteros correspondientes a los
# tres lados de un triángulo. Si el triángulo es equilátero imprima "Equilatero", si el triángulo es
# isósceles imprima "Isosceles". Y si es escaleno imprima "Escaleno". Además, si el triángulo es
# isósceles, imprima el área redondeada a una cifra decimal; adicionalmente, si el área corresponde a
# un valor entero, imprima el cuadrado del área redondeada sin cifras decimales, de lo contrario si el
# área es mayor que 20, imprima "Es mayor", de lo contrario imprima "Es menor".
#
l1=int(input("Ingrese un lado: \n"))
l2=int(input("Ingrese un lado: \n"))
l3=int(input("Ingrese un lado: \n"))
if l1==l2==l3:
    print("Equilatero")
elif l1==l2 and l2!=l3:
    print("Isosceles")
    area=round((((l3)*(((l1**2)-(((l3**2)/4)))**(0.5)))/2),1)
    print(area)
    if area%1==0:
        cua=area**2
        print(int(cua))
    else:
        if area>20:
            print("Es mayor")
        else:
            print("Es menor")

elif l1==l3 and l3!=l2:
    print("Isosceles")
    area=round((((l2)*(((l1**2)-(((l2**2)/4)))**(0.5)))/2),1)
    print(area)
    if area%1==0:
        cua=area**2
        print(int(cua))
    else:
        if area>20:
            print("Es mayor")
        else:
            print("Es menor")
elif l2==l3 and l2!=l1:
    print("Isosceles")
    area=round((((l1)*(((l2**2)-(((l1**2)/4)))**(0.5)))/2),1)
    print(area)
    if area%1==0:
        cua=area**2
        print(int(cua))
    else:
        if area>20:
            print("Es mayor")
        else:
            print("Es menor")
else:
    print("Escaleno")
