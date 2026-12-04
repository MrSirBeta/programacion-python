# Ejercicio 66: Contraseña (1 texto)
#
# Enunciado original:
# Escriba un programa en python 3 que solicite por consola un texto, que corresponde a una contraseña,
# y verifique que el texto es una contraseña válida. Si la contraseña es válida imprima "Segura", de
# no serlo imprima "Insegura".
# Para que una contraseña sea válida deberá tener, al menos 8 caracteres, entre los cuales deberá
# haber letras y números y debe tener un caracter especial que puede ser "#", "@" o "!" (Ningún otro
# adicional).
#
contrasena = str(input("Ingrese una contrasena: \n"))
if len(contrasena)>=8:
  if contrasena.find("#")!=-1:
    y = contrasena.replace("#","x")
    if y.isalpha()==False:
      print("Segura")
    else:
      print("Insegura")
  elif contrasena.find("@")!=-1:
    y = contrasena.replace("@","x")
    if y.isalpha()==False:
      print("Segura")
    else:
      print("Insegura")
  elif contrasena.find("!")!=-1:
    y = contrasena.replace("!","x")
    if y.isalpha()==False:
      print("Segura")
    else:
      print("Insegura")
  else:
    print("Insegura")
else:
  print("Insegura")
