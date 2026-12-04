# Ejercicio 40: Café colombiano o café importado (2 enteros) N y M
#
# Enunciado original:
# Escriba un programa en python 3 que solicite por consola dos números enteros N y M, luego utilice
# los números ingresados en el siguiente ejercicio:
# N representa el precio de la libra de café Colombiano, M representa el precio de la libra de café
# importado. Un comprador tiene $700000 pesos para comprar café. El comprador solo comprará café
# Colombiano si la cantidad de libras que puede comprar con el dinero supera por lo menos en 10
# unidades la cantidad de libras que puede comprar del importado. En caso contrario comprará café
# importado. Imprima por pantalla la cantidad de libras que va a comprar, según sea el caso.(Tenga en
# cuenta que solo se pueden comprar cantidades enteras de libras).
#
N=int(input("Ingrese un numero entero \n"))
M=int(input("Ingrese un numero entero \n"))
lc=700000//N
li=700000//M
dif=lc-li
if dif>=10:
    print(lc)
else:
    print(li)
