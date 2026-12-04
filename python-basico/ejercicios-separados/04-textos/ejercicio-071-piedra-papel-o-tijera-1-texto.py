# Ejercicio 71: Piedra, papel o tijera (1 texto)
#
# Enunciado original:
# Realizar un programa en Python 3 que solicite un texto por consola y con él realizar un juego de
# piedra, papel o tijera en el que el programa siempre le gane al usuario.
# Entrada:
# El usuario va a entrar una cadena de texto 'piedra', 'papel' o 'tijera' la cuál puede tener letras
# en mayúscula y minúscula, es decir "PiEdrA", "TijerA" e incluso tener espacios adicionales: "PAPEL 
#  "
# Salida:
# El programa deberá imprimir el caso de piedra papel o tijera que le gane al usuario en minúscula y
# sin espacios adicionales
#
t=input()
m=t.lower()
n=m.strip()


if n=="piedra":
    print("papel")
elif n=="papel":
    print("tijera")
else:
    print("piedra")
