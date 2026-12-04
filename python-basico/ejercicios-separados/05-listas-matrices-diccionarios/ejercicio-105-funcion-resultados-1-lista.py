# Ejercicio 105: Funcion Resultados (1 Lista)
#
# Enunciado original:
# Un analista de datos quiere conocer los resultados de un equipo de fútbol durante una temporada.
# Para esto tiene una lista con los resultados obtenidos por el equipo en la temporada "G"-> Ganador,
# "P"-> perdedor, "E"->Empate. ejemplo: ["G","E","P"]. El analista de datos debe obtener la cantidad
# de puntos que hizo el equipo en la temporada, considerando que por partido ganado recibe 3 puntos y
# por partido empatado recibe 1 punto. Finalmente, si un equipo hace menos de 12 puntos en una
# temporada, desciende, en caso contrario permanece. Cree una función en python 3 llamada Resultados,
# que reciba como parámetro una lista con los resultados de la temporada de un equipo. La función debe
# calcular los resultados y finalmente imprimir una lista compuesta por la cantidad de puntos que hizo
# el equipo y en segunda posición debe contener un texto "Desciende" o "Permanece" según el caso.
#
def Resultados(l):
    e=[]
    for i in l:
        x=l.count("P")
        tx=0*x
        y=l.count("G")
        ty=y*3
        z=l.count("E")
        tz=z*1
    t=tx+ty+tz
    if t < 12:
        e=[t, "Desciende"]
        print(e)
    else:
        e=[t, "Permanece"]
        print(e)
