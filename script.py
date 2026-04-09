from pprint import pprint

lista_alumnos = []

def mostrar_informacion():
    pprint(lista_alumnos)

def modificar_materias(i):
    alumno = lista_alumnos[i] #ej ["nombre", [["materia", nota], ["materia", nota]]]

    #listar materias

    print("Materias del alumno:")
    for i in range(len(alumno[1])):
        print(f"{i+1}. {alumno[1][i][0]}")
    
    #modificar materia
    materia_modificada = int(input("Ingrese el numero de la materia a modificar: "))
    nota = int(input("Ingrese la nueva nota: "))
    alumno[1][materia_modificada-1][1] = nota



def agregar_alumno():
    materias_alumno=[]
    nombre_alumno = input("Nombre del alumno: ")
    
    modificar =False
    #comprueba si el alumno ya existe
    for i in range(len(lista_alumnos)):
         print(lista_alumnos[i][0])
         if(lista_alumnos[i][0] == nombre_alumno):
             modificar_materias(i)
             modificar = True

    if modificar:
        return

    añadir_materia= "y"
    while(añadir_materia == "y"):
        materia = input(f"Nombre de la materia: ")
        nota= int(input(f"Nota de materia: "))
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
            for i in range(len(lista_alumnos)):
                print(f"{i+1}. {lista_alumnos[i][0]}")
            
            alumno = int(input("Ingrese el numero del alumno: "))
            modificar_materias(alumno-1)
        case 4: 
            salir = False
    



