#Sin terminar

from pprint import pprint
lista_alumnos = []

# print(lista_alumnos[0]) #lista completa
# print(lista_alumnos[0][1]) #alumno con sus materias y notas
# print(lista_alumnos[0][1][0]) #materia y nota



""" repetir = True

while(repetir):
    nombre_alumno = input("Nombre del alumno: ")
    materias_alumno=[]

    nombre_repetido = False
    for i in range(len(lista_alumnos)):
        print(lista_alumnos[i][0])
        if(lista_alumnos[i][0] == nombre_alumno):
            nombre_repetido = True

    if nombre_repetido:
        print("Alumno ya registrado")
        break

    añadir_materia= "y"
    while(añadir_materia == "y"):
        materia = input(f"Nombre de la materia: ")
        repetida = False
        for i in range(len(materias_alumno)):
            if materias_alumno[i][0] == materia:
                repetida = True
                
                
            
        if repetida:
            print(f"La materia {materia} ya fue registrada")
            continue

        nota= int(input(f"Nota de materia"))
        materias_alumno.append([materia, nota])
                
        añadir_materia = input("¿Añadir otra materia? y/n: ").lower()
        if(añadir_materia != "y" and añadir_materia != "n"):
            print("Opción invalida")
            añadir_materia = "n"

    lista_alumnos.append([nombre_alumno, materias_alumno])

    repetir = False

 """
def mostrar_informacion():
    pprint(lista_alumnos)

def modificar_materias(i):
    alumno = lista_alumnos[i]
    

    #for i in range(len(alumno[1]))


def agregar_alumno():
    materias_alumno=[]
    nombre_alumno = input("Nombre del alumno: ")
    
    #comprueba si el alumno ya existe
    for i in range(len(lista_alumnos)):
         print(lista_alumnos[i][0])
         if(lista_alumnos[i][0] == nombre_alumno):
             modificar_materias(i)
             break

    añadir_materia= "y"
    while(añadir_materia == "y"):
        materia = input(f"Nombre de la materia: ")
        nota= int(input(f"Nota de materia"))
        materias_alumno.append([materia, nota])

        añadir_materia = input("¿Añadir otra materia? y/n: ").lower()
        if(añadir_materia != "y" and añadir_materia != "n"):
            print("Opción invalida")
            añadir_materia = "n"

    lista_alumnos.append([nombre_alumno, materias_alumno])
    




salir = True

while(salir):

    opcion = int(input("Ingrese una opcion \n1. Iniciar \n2. Agregar alumno \n3.Agregar o modificar nota \n4. Salir \n"))

    match opcion:
        case 1: 
            mostrar_informacion()
        case 2:
            agregar_alumno()
        case 3:
            modificar_materias()
        case 4: 
            salir = False
    



