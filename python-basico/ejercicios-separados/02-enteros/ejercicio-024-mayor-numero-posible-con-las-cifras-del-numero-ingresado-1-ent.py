# Ejercicio 24: Mayor número posible con las cifras del número ingresado (1 entero) N
#
# Enunciado original:
# Escriba un programa en Python 3 que solicite por consola un número entero N, luego utilice el número
# ingresado en el siguiente ejercicio:
# Diseñe un algoritmo que lea un número entero de 3 cifras, y forme el mayor número posible con las
# cifras del número ingresado. El número formado debe tener el mismo signo que el número ingresado.
#
N = int(input("Ingrese un numero entero \n"))
decena=N%100
centena=(N-decena)/100
unidad=decena%10
decena=(decena-unidad)/10
lista=[unidad,decena,centena]
maximo=max(lista)
minimo=min(lista)
if N>0:
    if maximo==unidad:
        if minimo==decena:
            n2=(unidad*100)+(decena)+(centena*10)
            print(int(n2))
        else:
            n2=(unidad*100)+(decena*10)+(centena)
            print(int(n2))
    elif maximo==decena:
        if minimo==unidad:
            n2=(unidad)+(decena*100)+(centena*10)
            print(int(n2))
        else:
            n2=(unidad*10)+(decena*100)+(centena)
            print(int(n2))

    else:
        if minimo==unidad:
            n2=(unidad)+(decena*10)+(centena*100)
            print(int(n2))
        else:
            n2=(unidad*10)+(decena)+(centena*100)
            print(int(n2))
else:
    N=N*(-1)
    decena=N%100
    centena=(N-decena)/100
    unidad=decena%10
    decena=(decena-unidad)/10
    lista=[unidad,decena,centena]
    maximo=max(lista)
    minimo=min(lista)
    if minimo==unidad:
        if maximo==decena:
            n2=(-1)*((unidad*100)+(decena)+(centena*10))
            print(int(n2))
        else:
            n2=(-1)*((unidad*100)+(decena*10)+(centena))
            print(int(n2))
    elif minimo==decena:
        if maximo==unidad:
            n2=(-1)*((unidad)+(decena*100)+(centena*10))
            print(int(n2))
        else:
            n2=(-1)*((unidad*10)+(decena*100)+(centena))
            print(int(n2))

    else:
        if maximo==unidad:
            n2=(-1)*((unidad)+(decena*10)+(centena*100))
            print(int(n2))
        else:
            n2=(-1)*((unidad*10)+(decena)+(centena*100))
            print(int(n2))
