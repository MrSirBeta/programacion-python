# Ejercicio 114: Máximo y mínimo en una lista (1 matriz)
#
# Enunciado original:
# Escriba un programa en python 3 que solicite por consola una matriz, luego para cada fila calcule y
# muestre en una lista el número máximo y mínimo.
#
m=eval(input("Ingrese una matriz \n"))
x=len(m)
for i in range(0,x):
  mi=min(m[i])
  ma=max(m[i])
  print([ma,mi])
