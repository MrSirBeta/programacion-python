# Ejercicio 44: Costo de alojamiento (2 enteros)
#
# Enunciado original:
# Una agencia de viajes está ayudando a un usuario a realizar una reserva en un lujoso hotel. El costo
# del alojamiento es de $ 500.000 por persona por noche. El usuario debe indicar la cantidad de
# personas que van a hospedarse y la cantidad de noches que se quedarán en el hotel. Hay una promocion
# del 33% de descuento para parejas que se queden al menos dos noches.Adicionalmente, aquellas parejas
# que se queden al menos seis noches, se les dará cada sexta noche gratis.
# Escriba un programa en python 3 que solicite por consola dos números enteros, que corresponden a
# la cantidad de personas y a la cantidad de noches que se quedarán respectivamente. Calcule e imprima
# el costo total de alojamiento, incluyendo los respectivos descuentos, redondeado a dos cifras
# decimales.
#
personas = int(input("Ingrese un numero entero: \n"))
noches = int(input("Ingrese un numero entero: \n"))
valornoche = 500000
costo = (personas*valornoche)*noches
descuento = costo*0.33
if (personas==2):
  if noches>=2 and noches<6:
    total = costo-descuento
    print(round(total,2))
  if noches>=6:
    nochegratis = noches//6
    descuento1 = personas*valornoche*nochegratis
    total1 = costo-descuento1
    Valortotal = total1-(total1*0.33)
    print(round(Valortotal,2))
else:
  print(round(costo,2))
