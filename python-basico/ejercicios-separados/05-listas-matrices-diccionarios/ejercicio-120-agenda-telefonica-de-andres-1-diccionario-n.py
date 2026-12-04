# Ejercicio 120: Agenda telefónica de Andrés (1 diccionario) N
#
# Enunciado original:
# Escriba un programa en python 3 que solicite por consola un diccionario N, luego utilice  el
# diccionario en el siguiente ejercicio:
# El diccionario N contiene la agenda telefónica de Andrés, sus amigos (claves) son: "Juan", "Monica",
# "Marta", cada amigo esta guardado con su número telefónico. Andres desea saber si el
# numero telefónico de Marta es un numero par. Si el numero de Marta es par, Andres añadirá otro
# contacto llamado "Madre" a su agenda y su número sera el doble del numero de Marta. Si el numero de
# su "Madre" es múltiplo de 5, Andres guardara el contacto de "Padre" con el doble del número de
# "Juan" y se imprimirá la agenda telefónica por pantalla. Si el numero de su madre no es múltiplo de
# 5, simplemente se imprimirá la agenda telefónica. Si el número telefónico de "Marta" no es par, se
# agregara el contacto "Marcos" y tendrá el triple del número de "Monica" e imprimirá la agenda por
# pantalla.
#
N=eval(input("Ingrese un diccionario \n"))
marta=N["Marta"]
juan=N["Juan"]
monica=N["Monica"]
if marta%2==0:
    N["Madre"]=marta*2
    if (marta*2)%5==0:
        N["Padre"]=juan*2
        print(N)
    else:
        print(N)
else:
    N["Marcos"]=monica*3
    print(N)
