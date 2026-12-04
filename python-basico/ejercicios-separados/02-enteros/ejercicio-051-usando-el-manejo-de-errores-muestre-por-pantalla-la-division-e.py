# Ejercicio 51: Usando el manejo de errores, muestre por pantalla la división entera de M entre N. (2 enteros) M y N
#
# Enunciado original:
# Cree un programa en Python 3 que solicite dos enteros M, N por consola y los use en el siguiente
# ejercicio. Usando el manejo de errores, muestre por pantalla la división entera de M entre N. En
# caso de N ser 0, muestre el error "No se puede dividir por cero" y el valor de M.
#
M=int(input("Ingrese un numero entero \n"))
N=int(input("Ingrese un numero entero \n"))
if N!=0:
    div=M//N
    print(div)
else:
    print("No se puede dividir por cero")
    print(M)
