# Ejercicio 41: Cuánto gana Margarita en total (2 enteros) N y M
#
# Enunciado original:
# Escriba un programa en python 3 que solicite por consola dos números enteros, N y M respectivamente.
# Luego utilice el número ingresado en el siguiente ejercicio:
# Margarita compra 15 docenas de polos 100.000 pesos el par. Luego, vende nueve docenas y media a N
# pesos cada polo y el resto de polos a M pesos el par. Calcule e imprima cuando gana Margarita en
# total aproximados a DOS cifras decimales.
#
N=int(input("Ingrese un numero entero \n"))
M=int(input("Ingrese un numero entero \n"))
gas=(90)*100000
ven=(114*N)+(33*M)
gan=ven-gas
gan=round(gan, 2)
print(gan)
