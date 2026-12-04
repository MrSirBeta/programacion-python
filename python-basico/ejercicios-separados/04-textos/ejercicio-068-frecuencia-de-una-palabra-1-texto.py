# Ejercicio 68: Frecuencia de una palabra (1 texto)
#
# Enunciado original:
# Escriba un programa en Python 3 que solicite una palabra y calcule la frecuencia de cada una de las
# letras de dicha palabra. El programa deberá imprimir para cada letra (en orden de aparición en la
# palabra) una lista donde la primera posición es dicha letray la segunda posición es la cantidad de
# apariciones de esa letra en la palabra.
#
m=str(input("Ingrese una palabra \n"))
for i in range(0,len(m)):
  print([m[i],m.count(m[i])])
