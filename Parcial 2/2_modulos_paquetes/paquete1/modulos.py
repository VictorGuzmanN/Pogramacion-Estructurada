# Un módulo es simplemente un archivo con extensión .py que contiene código de Python (funciones, clases, variables, etc.).

def borrarPantalla():
    print("\c033c")


def funcion1():
    nombre=input("Nombre: ").strip().upper()
    apellidos=input("Apellidos: ").strip().upper()
    print(f"El nombre del alumno es: {nombre} {apellidos}")


 #3.- Funcion que recibe parametros y no regresa valor 
def funcion3(nom,ape):
    funcion3("Juan","Martinez")


 #2.- Funcion que no recibe parametros y regresa valor
def funcion2():
    nombre=input("Nombre: ").strip().upper()
    apellidos=input("Apellidos: ").strip().upper()
    return nombre, apellidos
    nom,ape= funcion2()
    print(f"El nombre del alumno es: {nom} {ape}")
def funcion4(nom,ape):
    #  4.- Funcion que recibe parametros y regresa valor
    nombre=nom
    apellidos=ape
    return nombre, apellidos
    nom,ape=funcion4("Juan","Lopez")
    print(f"El nombre del alumno es: {nom} {ape}")


