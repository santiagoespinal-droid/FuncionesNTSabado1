# def === funcion

def crear_lista_estudiantes(numeroEstudiantes):
    estudiantes=[]
    for _ in range (numeroEstudiantes):
        estudiante={}
        #las llaves se llaman en corchetes["llaves"]
        estudiante["id"]=input("Digita tu id: ")
        estudiante["nombres"]=input("Digita tus nombres: ")
        estudiante["documento"]=input("Digita tu documento de identidad: ")
        estudiante["semestre"]=input("Digita tu semestre: ")
        #POBLAR DICCIONARIO
        estudiantes.append(estudiante)
    return estudiantes


#Invocando la funcion 
crear_lista_estudiantes(5)