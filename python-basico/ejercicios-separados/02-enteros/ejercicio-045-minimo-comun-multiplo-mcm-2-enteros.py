# Ejercicio 45: Mínimo Común Múltiplo (MCM) (2 enteros)
#
# Enunciado original:
# Escribe un programa en Python 3 que solicite por consola dos números enteros positivos e imprima su
# Mínimo Común Múltiplo (MCM).
#
def mcm(x, y):
   if x > y:
       mayor = x
   else:
       mayor = y
   while(True):
       if((mayor % x == 0) and (mayor % y == 0)):
           mcm = mayor
           break
       mayor += 1
   return mcm
num1 = int(input("Ingrese un numero entero \n"))
num2 = int(input("Ingrese un numero entero \n"))
print( mcm(num1, num2))
