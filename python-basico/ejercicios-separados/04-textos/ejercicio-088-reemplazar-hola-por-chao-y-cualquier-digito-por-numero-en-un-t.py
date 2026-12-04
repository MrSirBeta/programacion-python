# Ejercicio 88: Reemplazar hola por chao y cualquier digito por numero en un texto (1 texto) M
#
# Enunciado original:
# Cree un programa en python 3 que solicite por consola un texto M. En dicho texto busque todos los
# números y reemplacelo por el string "numero". También busque la palabra "hola" (Puede venir en
# cualquier presentación "HolA","HOLA","HOla"...etc) y reemplacela por "chao". Finalmente imprima todo
# el texto en mayúscula, excepto las palabras y números modificada/os.
# Cree un programa en python 3 que solicite por consola un texto M. En dicho texto busque todos los
# números y reemplacelo por el string "numero". También busque la palabra "hola" (Puede venir en
# cualquier presentación "HolA","HOLA","HOla"...etc) y reemplacela por "HOLA". Finalmente imprima todo
# el texto en minúscula, excepto las palabras y números modificada/os.
# Psdata(es el mismo solo reemplace upper por lower)
#
M=str(input("Ingrese un texto \n"))
m=M.upper()
m=m.replace("HOLA", "chao")
c=m.split()
c1=[]
for i in c:
    if i.isdigit()==True:
        i="numero"
        c1.append(i)
    else:
        c1.append(i)
print(" ".join(c1))
