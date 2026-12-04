# Ejercicio 67: Contraseña 2 (segura o no segura) (1 texto)
#
# Enunciado original:
# Cree un programa en python 3 que sea capaz de determinar si una contraseña es segura o no. Para que
# una contraseña sea segura, debe cumplir una serie de condiciones. Debe tener más de 6 caracteres. No
# debe contener la palabra "Colombia" o cualquier combinación de caracteres que formen dicha palabra
# como "CoLoMBia", "COLOMBIA", etc. Debe contener obligatoriamente un "*" seguido inmediatamente de un
# "!" o viceversa. No puede terminar en un número. Debe contener más de 3 números. La contraseña debe
# cumplir todas las condiciones para ser segura. En caso de ser segura, imprima por pantalla "Segura",
# en caso contrario, imprima por pantalla "No segura".
#
c=str(input("Ingrese una contrasena \n"))
c1=c[len(c)-1]
contador=0
for i in c:
    if i.isdigit()==True:
        contador=contador+1
if len(c)>6 and ("*!" in c or "!*" in c) and ("COLOMBIA" not  in  c) and (c1.isdigit()==False) and (contador>3):
    print("Segura")
else:
    print("No segura")
