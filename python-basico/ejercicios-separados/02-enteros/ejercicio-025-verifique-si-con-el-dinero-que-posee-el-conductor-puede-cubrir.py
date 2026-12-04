# Ejercicio 25: Verifique si con el dinero que posee el conductor puede cubrir todos los gastos del viaje (1 entero) N
#
# Enunciado original:
# Escriba un programa en python 3 que solicite por consola un número entero N, luego utilice el número
# ingresado en el siguiente ejercicio:
# N es el total de kilómetros que debe recorrer un carro para ir desde un lugar A a un lugar B. El
# costo de la gasolina por kilómetro es de $3340 pesos, adicionalmente cada 300 kilometros
# (exactamente) gasta $2000 en comida. El conductor dispone de $2300000 pesos para cubrir los gastos
# de viaje. Verifique si con el dinero que posee el conductor puede cubrir todos los gastos del viaje.
# En caso de que pueda, imprima por pantalla la cantidad de dinero que le sobra, en caso contrario,
# imprima por pantalla la cantidad de dinero que deberia tener para poder viajar.
#
N=int(input("Ingrese un numero entero \n"))
gaso=3340*N
com=(N//300)*2000
gasto=gaso+com
if gasto<=2300000:
    sob=2300000-gasto
    print(sob)
elif gasto>2300000:
    print(gasto)
