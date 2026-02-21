#funcion que cree lista de notas
import random

def crearListaNombres(numeroNotas):
    notas=[]
    for _ in range(numeroNotas):
        nota=random.randint(1,5)
        notas.append(nota)
    return notas 
