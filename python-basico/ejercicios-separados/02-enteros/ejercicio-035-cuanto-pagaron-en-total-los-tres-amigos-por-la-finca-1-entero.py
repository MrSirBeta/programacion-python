# Ejercicio 35: Cuanto pagaron en total los tres amigos por la finca (1 entero) N
#
# Enunciado original:
# Escriba un programa en python 3 que solicite por consola un número entero N, luego utilice el número
# ingresado en el siguiente ejercicio:
# Tres amigos se unen para comprar una casa. Eduardo aportó N pesos, Juliana aporta 10'000.000
# millones de pesos más que Eduardo y 50'000.000 millones de pesos menos que Arturo. Calcule e imprima
# cuanto pagaron en total los tres amigos por la finca.
#
N=int(input("Ingrese un numero entero \n"))
ed=N
jul=10000000+N
ar=50000000+jul
suma=ed+jul+ar
print(suma)
