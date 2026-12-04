# Ejercicio 91: Cual palabra tiene más letras (2 textos) N y M
#
# Enunciado original:
# Escriba un programa en python 3 que solicite por consola dos palabras N y M, luego utilice las
# palabras ingresadas en el siguiente ejercicio:
# Imprima el siguiente texto para indicar cuál de las dos palabras es la más larga y por cuántas
# letras lo es:
# En caso de que la palabra N sea la más larga: "La palabra N tiene # letras mas que M"
# En caso de que la palabra M sea la más larga: "La palabra M tiene # letras mas que N"
# En caso de que las dos palabras tengan el mismo largo: "Las dos palabras tienen el mismo largo"
# Para imprimir el texto, reemplace N, M y # según las dos palabras ingresadas.
#
N = input("Ingrese una palabra \n")
M = input("Ingrese una palabra \n")
n1=len(N)
n2=len(M)
if n1>n2:
    dif=n1-n2
    print("La palabra",N,"tiene",dif,"letras mas que",M)
elif n1<n2:
    dif=n2-n1
    print("La palabra",M,"tiene",dif,"letras mas que",N)
else:
    print("Las dos palabras tienen el mismo largo")
