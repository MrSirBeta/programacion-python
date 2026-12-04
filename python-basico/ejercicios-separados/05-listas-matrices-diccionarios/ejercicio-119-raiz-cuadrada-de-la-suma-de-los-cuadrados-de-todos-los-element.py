# Ejercicio 119: Raíz cuadrada de la suma de los cuadrados de todos los elementos de dicha matriz (1 Matriz cuadrada)
#
# Enunciado original:
# Escriba un programa en python 3 que solicite por consola una matriz, luego calcule e imprima la raíz
# cuadrada de la suma de los cuadrados de todos los elementos de dicha matriz redondeada a dos cifras
# decimales. Utilice la función round().
#
m=eval(input("Ingrese una matriz \n"))
x=len(m)
l=[]
for i in range(0,x):
  s=0
  for e in range(0,len(m[i])):
    c=m[i][e]*m[i][e]
    l.append(c)
    x=sum(l)
    y=x**(1/2)
print(round(y,2))
