# Ejercicio 121: Datos de 2 personas (2 diccionarios)
#
# Enunciado original:
# Cree un programa en python 3 que solicite por teclado dos diccionarios M,N con los datos de 2
# personas: "Nombre", "Cedula" y "Telefono". Posteriormente, imprima por pantalla la secuencia de
# datos de la primera persona, luego la secuencia de datos de la segunda persona. En caso de que la
# persona no haya proporcionado algún dato (La clave no exista), el mensaje de error que se debe
# mostrar es: "Dato no proporcionado".
#
M=eval(input("Ingrese un diccionario \n"))
N=eval(input("Ingrese un diccionario \n"))
try:
    print(M["Nombre"])
except KeyError:
    print("Dato no proporcionado")
try:
    print(M["Cedula"])
except KeyError:
    print("Dato no proporcionado")
try:
    print(M["Telefono"])
except KeyError:
    print("Dato no proporcionado")
try:
    print(N["Nombre"])
except KeyError:
    print("Dato no proporcionado")
try:
    print(N["Cedula"])
except KeyError:
    print("Dato no proporcionado")
try:
    print(N["Telefono"])
except KeyError:
    print("Dato no proporcionado")
