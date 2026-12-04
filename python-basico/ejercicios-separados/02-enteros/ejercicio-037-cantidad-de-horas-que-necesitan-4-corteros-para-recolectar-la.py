# Ejercicio 37: Cantidad de horas que necesitan 4 corteros para recolectar la caña de otro terreno (1 entero) N
#
# Enunciado original:
# Escriba un programa en python 3 que solicite por consola un número entero N, luego utilice el número
# ingresado en el siguiente ejercicio:
# Para recolectar la caña de un terreno de Azúcar Manuelita de 1500 m², se necesitan 5 corteros
# trabajando durante 1 hora. Calcule e imprima la cantidad de horas que necesitan 4 corteros para
# recolectar la caña de otro terreno de N m²
#
N=int(input("Ingrese un numero entero \n"))
h=(5*N)/float((1500*4))
print(round(h,1))
