# Ejercicio 61: Descripción del terremoto (1 real)
#
# Enunciado original:
# Elabore un programa en python 3 que solicite por consola un número real, este corresponde a la
# magnitud de un terremoto en escala de Richter, e imprima la descripción del terremoto.
# En la escala de Richter:
# Las magnitudes entre 0.0 y 1.9 corresponden a un terremoto "Micro".
# Las magnitudes entre 2.0 y 2.9 corresponden a un terremoto "Muy menor".
# Las magnitudes entre 3.0 y 3.9 corresponden a un terremoto "Menor".
# Las magnitudes entre 4.0 y 4.9 corresponden a un terremoto "Ligero".
# Las magnitudes entre 5.0 y 5.9 corresponden a un terremoto "Moderado".
# Las magnitudes entre 6.0 y 6.9 corresponden a un terremoto "Fuerte".
# Las magnitudes entre 7.0 y 7.9 corresponden a un terremoto "Mayor".
# Las magnitudes entre 8.0 y 9.9 corresponden a un terremoto "Cataclismico".
# Las magnitudes mayores a 9.9 corresponden a un terremoto "Apocaliptico".
# Las descripciones son las que aparecen entre comillas, y en cada uno de los intervalos el último
# valor es excluido. Si el número ingresado es negativo, imprima "Error", de lo contrario imprima la
# correspondiente descripción para el terremoto.
#
n=float(input("Ingrese un numero real: \n"))
if 0.0<=n and n<1.9:
    print("Micro")
elif 2.0<=n and n<2.9:
    print("Muy menor")
elif 3.0<=n and n<3.9:
    print("Menor")
elif 4.0<=n and n<4.9:
    print("Ligero")
elif 5.0<=n and n<5.9:
    print("Moderado")
elif 6.0<=n and n<6.9:
    print("Fuerte")
elif 7.0<=n and n<7.9:
    print("Mayor")
elif 8.0<=n and n<9.9:
    print( "Cataclismico")
elif n>9.9:
    print("Apocaliptico")
else:
    print( "Error")
