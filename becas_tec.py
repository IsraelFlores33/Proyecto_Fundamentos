# Guarda las solicitudes en solicitudes.txt 

import random
import os

ARCHIVO = "solicitudes.txt"


def pedir_numero(mensaje, minimo, maximo):
  
    while True:
        texto = input(mensaje).strip()
        if texto.replace(".", "", 1).isdigit():
            numero = float(texto)
            if minimo <= numero <= maximo:
                return numero
        print("Dato no válido. Escribe un número entre", minimo, "y", maximo)


def pedir_nombre():
  
    while True:
        nombre = input("Nombre completo del aspirante: ").strip()
        if len(nombre.split()) >= 2 and nombre.replace(" ", "").isalpha():
            return nombre.title()
        print("Nombre no válido. Escribe nombre y apellido, solo con letras.")


def guardar_solicitud(ruta, solicitud):
  
    archivo = open(ruta, "a", encoding="utf-8")
    archivo.write("|".join([str(dato) for dato in solicitud]) + "\n")
    archivo.close()


def cargar_solicitudes(ruta):

    solicitudes = []
    if os.path.exists(ruta):
        archivo = open(ruta, "r", encoding="utf-8")
        for linea in archivo:
            if linea.strip() != "":
                solicitudes.append(linea.strip().split("|"))
        archivo.close()
    return solicitudes

# Matriz de becas: [nombre, promedio mínimo, porcentaje mínimo, porcentaje máximo]

catalogo_becas = [
    ["Beca socioeconómica", 85, 10, 80],
    ["Beca al Talento académico", 90, 70, 70],
    ["Prestamo educativo", 70, 5, 25],
    ["Beca al talento estudiantil", 80, 10, 100],
    ["Beca al talento emprendedor", 80, 70, 70],
    ["Beca al talento creativo", 80, 70, 70],
    ["Beca al Talento transformador", 80, 70, 70],
    ["Lideres del mañana", 90, 100, 100]
]


historial_solicitudes = cargar_solicitudes(ARCHIVO)


def mostrar_catalogo_becas():
    print("\n CATÁLOGO DE BECAS")
    for i, beca in enumerate(catalogo_becas, start=1):
        print(i, ".", beca[0], "- Promedio mínimo:", beca[1], "- Máx:", beca[3], "%")

#Función para mostrar las becas y seleccionar una de interes
def p_tipo_beca():
    mostrar_catalogo_becas()
    opcion = int(pedir_numero("\nIngresa el número de la beca: ", 1, len(catalogo_becas)))
    return opcion - 1

#Evalua al aspirante, le da un porcentaje al azar y guarda la solicitud
def evaluar_solicitud(indice_beca, promedio, semestre, nombre_aspirante):
    beca = catalogo_becas[indice_beca]
    nombre = beca[0]
    prom_min = beca[1]

    if nombre == "Lideres del mañana" and semestre != 1:
        print("\n Lideres del mañana solo es para alumnos de primer ingreso.")
    elif promedio < prom_min:
        print("\n Tu promedio (", promedio, ") es menor al mínimo requerido (", prom_min, ").")
    else:
        porcentaje = random.randint(beca[2], beca[3])
        folio = 5001 + len(historial_solicitudes)
        print("\n¡FELICIDADES", nombre_aspirante, "! Solicitud aprobada para", nombre, "con", porcentaje, "%")
        print("Tu folio es:", folio)

        solicitud = [folio, nombre_aspirante, nombre, promedio, semestre, porcentaje]
        historial_solicitudes.append([str(dato) for dato in solicitud])
        guardar_solicitud(ARCHIVO, solicitud)

#Función para mostrar el historial ordenado por porcentaje 
def mostrar_historial():
    if not historial_solicitudes:
        print("\nNo hay solicitudes registradas todavía.")
        return

    print("\n Historial de solicitudes")
    ordenadas = sorted(historial_solicitudes, key=lambda sol: int(sol[5]), reverse=True)
    for sol in ordenadas:
        print("Folio:", sol[0], "| Alumno:", sol[1], "| Beca:", sol[2], "| Asignado:", sol[5], "%")

#Función para buscar solicitudes por nombre
def buscar_solicitud():
    texto = input("Nombre a buscar: ").strip().lower()
    encontradas = [sol for sol in historial_solicitudes if texto in sol[1].lower()]
    if not encontradas:
        print("\nNo se encontró ninguna solicitud con ese nombre.")
    for sol in encontradas:
        print("Folio:", sol[0], "| Alumno:", sol[1], "| Beca:", sol[2], "| Asignado:", sol[5], "%")

#Función que arma una matriz [beca, cantidad de solicitudes] y la recorre
def mostrar_estadisticas():
    matriz = []
    for beca in catalogo_becas:
        cantidad = 0
        for sol in historial_solicitudes:
            if sol[2] == beca[0]:
                cantidad = cantidad + 1
        matriz.append([beca[0], cantidad])

    print("\n Solicitudes aprobadas por beca")
    total = 0
    for fila in matriz:
        print(fila[0], ":", fila[1])
        total = total + fila[1]
    print("Total:", total)

def main():

    print (" ████ ███  ████ █████ █████ █   █  ███     ████  █████    ████  █████  ███   ███   ████    ███ █████ █████  ████ █   █ ")
    print ("█      █  █       █   █     ██ ██ █   █    █   █ █        █   █ █     █     █   █ █         █    █   █     █     ██ ██ ")
    print (" ███   █   ███    █   ████  █ █ █ █████    █   █ ████     ████  ████  █     █████  ███      █    █   ████   ███  █ █ █ ")
    print ("    █  █      █   █   █     █   █ █   █    █   █ █        █   █ █     █     █   █     █     █    █   █         █ █   █ ")
    print ("████  ███ ████    █   █████ █   █ █   █    ████  █████    ████  █████  ███  █   █ ████     ███   █   █████ ████  █   █ ")

    flag = True
    while flag:
        print("\n1. Consultar requisitos de becas")
        print("2. Registrar solicitud de beca")
        print("3. Ver historial de solicitudes")
        print("4. Buscar solicitud por nombre")
        print("5. Ver estadísticas")
        print("6. Salir")

        opcion = input("\nSelecciona una opción: ")

        match opcion:
            case "1":
                mostrar_catalogo_becas()

            case "2":
                nombre_usr = pedir_nombre()
                indice_beca = p_tipo_beca()
                semestre = int(pedir_numero("¿Cuál es tu semestre? ", 1, 10))
                promedio = pedir_numero("¿Cuál es tu promedio? ", 0, 100)
                evaluar_solicitud(indice_beca, promedio, semestre, nombre_usr)

            case "3":
                mostrar_historial()

            case "4":
                buscar_solicitud()

            case "5":
                mostrar_estadisticas()

            case "6":
                print("\nGracias por usar el sistema de becas. ¡Hasta luego!")
                flag = False

            case _:
                print("\nOpción no válida. Ingresa un número del 1 al 6.")


main()

