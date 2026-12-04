# Ejercicio 79: Ciclo while número indefinido de enteros hasta recibir un capicúa (1 texto)
#
# Enunciado original:
# Cree un programa en python 3 que solicite como strings números enteros indeterminadamente hasta que
# reciba un número capicua (Número que se lee igual al derecho y al reves). Posteriormente guarde
# todos los números ingresados (Incluido el capicua) en una lista. Luego, los números que estén en
# indices pares, los concatene  con el mismo número y los que estén en posiciones impares, los
# sobrescriba dejando solo su primer dígito. Finalmente imprima la lista resultante
#
n=4
c=[]
while n==4:
    x=(input("Ingrese un numero entero \n"))
    c.append(x)
    z=x[::-1]
    if (x==z):
        n=3
c1=[]
for i in range(len(c)):
    if i%2==0:
        d=c[i]*2
        c1.append(d)
    else:
        d=c[i]
        c1.append(d[0])
print(c1)
