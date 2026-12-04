# Ejercicio 28: Par o impar (divisible por 7) (1 entero)
#
# Enunciado original:
# Escriba un programa en python 3 que solicite por consola un número entero, y verifique si este es
# impar. Si el número es impar, imprima su división entera con 3. Si el número es par, verifique si es
# divisible por 7 (para ser divisible también tiene que ser mayor que 7), y en caso tal imprima el
# TRIPLE del número. Si el número no es divisible, imprima "No es divisible"
#
n=int(input("Ingrese un entero: \n"))
if n%2==0:
    if n>7 and n%7==0:
        print(3*n)
    else:
        print("No es divisible")
else:
    print(n//3)
