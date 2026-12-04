# Ejercicio 94: El programa debe buscar cuantas veces aparece la letra N (respetando mayúsculas y minúsculas) en el texto M. (2 textos) N y M
#
# Enunciado original:
# Cree un programa en python 3 que solicite 2 strings por consola M,N. El string M corresponde a un
# texto y el string N corresponde a una letra. El programa debe buscar cuantas veces aparece la letra
# N (respetando mayúsculas y minúsculas) en el texto M. Si la cantidad de apariciones es un número
# par, reemplace la letra por un numero 5. Si la cantidad de apariciones es un número impar, reemplace
# cada aparición de la letra por el número total de apariciones. Finalmente imprima todo el texto
# modificado por pantalla. En caso de que no se encuentren apariciones de la letra, imprima todo el
# texto M al reves (De atrás hacia adelante).
#
M=str(input("Ingrese un string \n"))
N=str(input("Ingrese un string \n"))
t=M.count(N)
if t%2!=0:
    c=M.replace(N,str(t))
elif t==0:
    c=M[::-1]
else:
    c=M.replace(N,str(5))
print(c)
