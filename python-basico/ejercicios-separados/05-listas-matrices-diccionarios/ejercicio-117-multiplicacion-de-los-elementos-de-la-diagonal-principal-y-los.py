# Ejercicio 117: Multiplicación de los elementos de la diagonal principal y los elementos de la diagonal secundaria de dicha matriz (1 matriz cuadrada)
#
# Enunciado original:
# Escriba un programa en python 3 que solicite por consola una matriz cuadrada, luego imprima
# la multiplicación de los elementos de la diagonal principal y los elementos de la diagonal
# secundaria de dicha matriz.
#
m=eval(input("Ingrese una matriz \n"))
sumadiap=1
sumadiasecu=1
for i in range(0,len(m)):
  sumadiap*=m[i][i]
for e in range(0,len(m)):
  sumadiasecu*=m[e][(((len(m[e]))-1)-e)]
print(sumadiasecu*sumadiap)
