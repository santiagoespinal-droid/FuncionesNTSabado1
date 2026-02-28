#funcion que calcula el promedio de una lista de notas

def calcular_promedio_notas(notas):
    # extraer los elementos de una lista (recorrer la lista)
    acomulador=0
    for nota in notas:
        acomulador+=nota
        return(acomulador/len(notas))

    return (sum(notas)/len(notas))

calcular_promedio_notas([1,2,3,4,5])