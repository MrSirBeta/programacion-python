# Ejercicio 43: Si A>B o si B>A (2 enteros) A y B
#
# Enunciado original:
# Escriba un programa en python 3 que solicite por consola dos números enteros que corresponden a A y
# B siendo A el primer número y B el segundo. Si A es mayor que B, calcule e imprima el cociente entre
# A y B (sin cifras decimales). Si A es menor que B, calcule e imprima el producto entre ambos y si
# dicho producto es mayor a 100 imprima "Mayor que 100" si no lo es, no imprima. Si son iguales
# calcule e imprima la suma entre ambos.
#
A=int(input("Ingrese un numero entero \n"))
B=int(input("Ingrese un numero entero \n"))
if A>B:
    co=A//B
    print(co)
elif A<B:
    pro=A*B
    print(pro)
    if pro>100:
        print("Mayor que 100")
elif A==B:
    su=A+B
    print(su)
