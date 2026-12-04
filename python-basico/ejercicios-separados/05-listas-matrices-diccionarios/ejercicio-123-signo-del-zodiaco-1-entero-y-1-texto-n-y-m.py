# Ejercicio 123: Signo del zodiaco (1 entero y 1 texto) (N y M)
#
# Enunciado original:
# Escriba un programa en python 3 que solicite por consola un número entero N y un mes M, luego
# utilice los datos ingresados en el siguiente ejercicio:
# La siguiente tabla indica el signo del zodiaco de acuerdo al mes y al día de nacimiento.
# Imprima el signo del zodiaco de una persona que nació el día N y el mes M.
#
N = int(input("Ingrese un numero entero \n"))
M = input("Ingrese un mes \n")
if ((N>=21 and N<=31) and M=="marzo") or ((N>=1 and N<=20) and M=="abril"):
    print("Aries")
elif ((N>=21 and N<=30) and M=="abril") or ((N>=1 and N<=20) and M=="mayo"):
    print("Tauro")
elif ((N>=21 and N<=31) and M=="mayo") or ((N>=1 and N<=21) and M=="junio"):
    print("Geminis")
elif ((N>=22 and N<=31) and M=="junio") or ((N>=1 and N<=22) and M=="julio"):
    print("Cancer")
elif ((N>=23 and N<=31) and M=="julio") or ((N>=1 and N<=23) and M=="agosto"):
    print("Leo")
elif ((N>=24 and N<=31) and M=="agosto") or ((N>=1 and N<=23) and M=="septiembre"):
    print("Virgo")
elif ((N>=24 and N<=31) and M=="septiembre") or ((N>=1 and N<=22) and M=="octubre"):
    print("Libra")
elif ((N>=23 and N<=31) and M=="octubre") or ((N>=1 and N<=22) and M=="noviembre"):
    print("Escorpio")
elif ((N>=23 and N<=31) and M=="noviembre") or ((N>=1 and N<=21) and M=="diciembre"):
    print("Sagitario")
elif ((N>=22 and N<=31) and M=="diciembre") or ((N>=1 and N<=19) and M=="enero"):
    print("Capricornio")
elif ((N>=20 and N<=31) and M=="enero") or ((N>=1 and N<=19) and M=="febrero"):
    print("Acuario")
else:
    print("Piscis")
