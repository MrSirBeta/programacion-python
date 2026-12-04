# Ejercicio 54: Averigüé si con dicho dinero se puede construir la casa (2 enteros) N y M
#
# Enunciado original:
# Escriba un programa en python 3 que solicite por consola dos números enteros N y M, luego utilicelos
# en el siguiente ejercicio:
# El numero N representa la cantidad de kilos de cemento que necesita un constructor para hacer una
# casa. El número M representa el valor de cada kilo de cemento. Se cuenta con un presupuesto de
# 600000 para la construcción, averigue si con dicho dinero se puede construir la casa.En caso de que
# se pueda, averigue la cantidad de dinero que sobra. Si la cantidad de dinero que sobra es por lo
# menos 100000, imprima dicha cantidad sobrante por pantalla. Si la cantidad sobrante es menor que
# 100000, imprima por pantalla la mitad de la cantidad, redondeada a una cifra decimal. Si con el
# dinero no se puede construir la casa, imprima por pantalla la suma de M+N.
#
N=int(input("Ingrese un numero entero \n"))
M=int(input("Ingrese un numero entero \n"))
c=N*M
if c<=600000:
    sobra=600000-c
    if sobra>=100000:
        print(sobra)
    else:
        print(round(sobra/float(2),1))
else:
    print(N+M)
