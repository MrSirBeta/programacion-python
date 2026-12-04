# Ejercicio 20: Temperatura actual (1 entero)
#
# Enunciado original:
# Escriba un programa en python 3 que solicite por consola un número entero correspodiente a la
# temperatura actual en grados celcius. Si la temperatura es mayor que 27, imprima "Hace calor". Si la
# temperatura está entre 20 y 26, solicite por consola un texto. Si el texto es "sol", imprima "Usar
# ropa fresca". Si el texto es "nubes", imprima "Puede llover". Si la temperatura es menor que 20
# grados imprima "Que frio"
#
temperatura=int(input("Ingrese una temperatura: \n"))
if temperatura>27:
    print("Hace calor")
elif (temperatura>20 and temperatura<26):
    clima=input("Ingrese el clima actual: \n")
    if clima=="sol":
      print("Usar ropa fresca")
    elif clima=="nubes":
      print("Puede llover")
else:
    print("Que frio")
