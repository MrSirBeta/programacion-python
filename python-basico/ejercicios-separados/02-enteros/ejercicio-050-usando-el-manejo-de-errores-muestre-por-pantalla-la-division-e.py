# Ejercicio 50: Usando el manejo de errores, muestre por pantalla la división entera de M entre N. (2 enteros) M y N
#
# Enunciado original:
# Cree un programa en python 3 que solicite por consola dos variables M,N (Pueden ser números o texto.
# N nunca será cero). Posteriormente, usando el manejo de errores, imprima por pantalla la división
# entera de M/N. En caso de que alguno o ambos sean texto mostrar el mensaje de error "No se puede
# operar con texto".
#
M=input("Ingrese un valor \n")
N=input("Ingrese un valor \n")
if M.isdigit()==True and N.isdigit()==True:
    print(int(M)//int(N))
else:
    print("No se puede operar con texto")
