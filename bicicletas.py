#crear una funcion en python para crear una lista de n estudiantes que son diccionarios


#crear una lista de 20 notas asociadas a la eficiencia
#crear una lista de 20 notas asociadas al parecido
#crear una lista de 20 notas asociadas a la estabilidad
#crear una rutina para obtener el promedio de esas notas
#crear una rutina para calcular el ganador

from funcionUno import crear_lista_estudiantes
from funcionDos import crear_lista_notas
from funcionTres import calcular_promedio_notas
from funcionCuatro import evaluar_bicicleta


#Paso1: creo el equipo
equipoUno=crear_lista_estudiantes(4)

#Paso2: evaluar los componentes
notasEficiencia=crear_lista_notas(4)
notasEstabilidad=crear_lista_notas(4)
notasParecido=crear_lista_notas(4)

#Paso3: calcular nota promedio de cada componente 
eficiencia=calcular_promedio_notas(notasEficiencia)
estabilidad=calcular_promedio_notas(notasEstabilidad)
parecido=calcular_promedio_notas(notasParecido)

#Paso4: evaluacion de la bicicleta

evaluacion=evaluar_bicicleta(eficiencia,estabilidad,parecido)

#Paso5: muestro el resultado
print(f"el resultado del equipo 1 fue {evaluacion}%f")