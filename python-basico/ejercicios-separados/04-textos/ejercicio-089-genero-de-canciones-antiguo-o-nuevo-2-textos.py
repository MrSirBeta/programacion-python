# Ejercicio 89: Genero de canciones (antiguo o nuevo) (2 textos)
#
# Enunciado original:
# Escriba un programa en python 3 que solicite por consola dos textos, el primero corresponde a un
# género musical y el segundo a si es nuevo o antiguo. Si el primer texto es "rock", y el segundo es
# "antiguo" imprima "Angie". Si el primer texto es "reggaeton" y el segundo es "antiguo", imprima
# "Martes de galeria". Si el primer texto es "metal" y el segundo "antiguo" imprima "One". Si el
# primer texto es "rock" y el segundo es "nuevo" imprima "Believer". Si el primer texto es "reggaeton"
# y el segundo es "nuevo" imprima "Ambiente". Si el primer texto es "metal" y el segundo es "nuevo"
# imprima "Edge of the blade"
#
genero=input("Ingrese un genero: \n")
x=input("Ingrese nuevo o antiguo (nuevo-antiguo)\n")

if genero=="rock":
  if x=="antiguo":
    print("Angie")
  elif x=="nuevo":
    print("Believer")
elif genero=="reggaeton":
  if x=="antiguo":
    print("Martes de galeria")
  elif x=="nuevo":
    print("Ambiente")
elif genero=="metal":
  if x=="antiguo":
    print("One")
  elif x=="nuevo":
    print("Edge of the blade")
