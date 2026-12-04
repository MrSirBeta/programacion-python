# Ejercicio 57: Triangulo (3 enteros) (triangulo, si es equilátero ((perimetro)), no es equilátero)
#
# Enunciado original:
# Escriba un programa en python 3 que solicite por consola tres números enteros correspodientes a la
# longitud de 3 segmentos de recta. Verifique que con el tamaño de esos 3 segmentos se puede formar un
# triángulo. Si se puede formar, verifique que sea equilátero, si es equilátero, imprima el perímetro
# y si el perímetro es mayor que 20 imprima "Es mayor", sino imprima "Es menor". Si no se puede formar
# un triángulo imprima "No se puede", y si no es equilátero, imprima "No es equilatero".
#
a = int(input("Ingrese un segmento: \n"))
b = int(input("Ingrese un segmento: \n"))
c = int(input("Ingrese un segmento: \n"))
if ((a<(b+c)) and (a>(b-c)) and (b<(a+c)) and (b>(a-c)) and (c<(a+b)) and (c>(a-b))):
    perimetro = a+b+c
    if(a==b==c):
        print(perimetro)
        if perimetro>20:
            print("Es mayor")
        else:
            print("Es menor")
    else:
        print("No es equilatero")
else:
    print("No se puede")
