# PROGRAMA PRINCIPAL - Sistema de Solicitud de Becas Tec (TC1038)

# Simula el registro y evaluación de solicitudes de beca de nivel profesional

# IMPORTANTE: el porcentaje que asigna el programa es solamente una simulación.

import random
from utilidades_becas import (pedir_entero, pedir_decimal, pedir_nombre,
                              cargar_catalogo, cargar_solicitudes,
                              guardar_solicitud, leer_seccion)

ARCHIVO_CATALOGO = "catalogo_becas.txt"
ARCHIVO_SOLICITUDES = "solicitudes.txt"
ARCHIVO_INFO = "info_becas_tec.txt"

# Columnas de la matriz del catálogo 
COL_NOMBRE = 0
COL_PROM_MIN = 1
COL_PAA_MIN = 2
COL_PORC_MIN = 3
COL_PORC_MAX = 4
COL_PROM_CONS = 5
COL_PRIMER_INGRESO = 6

ENCABEZADOS = ["Beca", "Promedio mínimo", "PAA mínimo (primer ingreso)",
               "Porcentaje mínimo", "Porcentaje máximo",
               "Promedio para conservarla", "Solo primer ingreso (S/N)"]

FOLIO_INICIAL = 1001

# OPCIÓN 1 - CONSULTAR BECAS

def mostrar_catalogo_becas(catalogo):
    
    print("\n Catalogo de becas")
    for i, beca in enumerate(catalogo, start=1):
        print(i, ".", beca[COL_NOMBRE],
              "- Promedio mínimo:", beca[COL_PROM_MIN],
              "- Hasta:", beca[COL_PORC_MAX], "%")


def p_tipo_beca(catalogo):
    
    mostrar_catalogo_becas(catalogo)
    opcion = pedir_entero("\nIngresa el número de la beca: ", 1, len(catalogo))
    return opcion - 1


def mostrar_detalle_beca(catalogo):
    
    indice = p_tipo_beca(catalogo)
    beca = catalogo[indice]

    print("\n DATOS DEL CATÁLOGO")
    for encabezado, dato in zip(ENCABEZADOS, beca):
        print(" ", encabezado, ":", dato)

    print("\n REQUISITOS Y OBLIGACIONES (fuente: reglamento oficial)")
    for linea in leer_seccion(ARCHIVO_INFO, beca[COL_NOMBRE]):
        print(linea)


def mostrar_obligaciones():
    
    print()
    for linea in leer_seccion(ARCHIVO_INFO, "Obligaciones del becario"):
        print(linea)
    for linea in leer_seccion(ARCHIVO_INFO, "Programa de Becarios"):
        print(linea)



# OPCIÓN 2 - REGISTRAR SOLICITUD

def evaluar_solicitud(beca, promedio, semestre, paa):
  
    if beca[COL_PRIMER_INGRESO] == "S" and semestre != 1:
        return [False, 0, "Esta beca solo es para alumnos de primer ingreso."]

    if promedio < beca[COL_PROM_MIN]:
        return [False, 0, "Tu promedio (" + str(promedio) + ") es menor al mínimo ("
                + str(beca[COL_PROM_MIN]) + ")."]

    if semestre == 1 and paa < beca[COL_PAA_MIN]:
        return [False, 0, "Tu puntaje PAA (" + str(paa) + ") es menor al mínimo ("
                + str(beca[COL_PAA_MIN]) + ")."]

    porcentaje = random.randint(beca[COL_PORC_MIN], beca[COL_PORC_MAX])
    return [True, porcentaje, "Cumples los requisitos."]


def registrar_solicitud(catalogo, solicitudes):

    nombre = pedir_nombre("Nombre completo del aspirante: ")
    indice = p_tipo_beca(catalogo)
    beca = catalogo[indice]

    semestre = pedir_entero("¿En qué semestre estás?,si eres de nuevo ingreso coloca 1: ", 1, 10)
    promedio = pedir_decimal("¿Cuál es tu promedio? (0-100): ", 0, 100)

    paa = 0
    
    if semestre == 1:
        paa = pedir_entero("¿Cuál es tu puntaje de la PAA? (400-1600): ", 400, 1600)

    resultado = evaluar_solicitud(beca, promedio, semestre, paa)
    aprobada = resultado[0]
    porcentaje = resultado[1]
    motivo = resultado[2]

    folio = FOLIO_INICIAL + len(solicitudes)

    if aprobada:
        estado = "APROBADA"
        print("\n¡FELICIDADES", nombre + "! Solicitud aprobada para",
              beca[COL_NOMBRE], "con", porcentaje, "%")
        print("Para conservarla necesitas promedio de", beca[COL_PROM_CONS],
              "o más cada semestre.")
    else:
        estado = "RECHAZADA"
        print("\nSolicitud rechazada:", motivo)

    print("Tu folio es:", folio)

    solicitud = [folio, nombre, beca[COL_NOMBRE], promedio, semestre, paa, porcentaje, estado]
    solicitudes.append(solicitud)
    guardar_solicitud(ARCHIVO_SOLICITUDES, solicitud)



# OPCIONES 3 y 4 - HISTORIAL Y BÚSQUEDA


def imprimir_solicitud(sol):
    
    print("Folio:", sol[0], "| Alumno:", sol[1], "| Beca:", sol[2],
          "| Promedio:", sol[3], "|", sol[7], "| Asignado:", str(sol[6]) + "%")


def mostrar_historial(solicitudes):
    
    if not solicitudes:
        print("\nNo hay solicitudes registradas todavía.")
        return

    print("\n1. Ordenar por folio")
    print("2. Ordenar por porcentaje asignado")
    orden = pedir_entero("Elige: ", 1, 2)

    match orden:
        case 1:
            lista = sorted(solicitudes, key=lambda sol: sol[0])
        case 2:
            lista = sorted(solicitudes, key=lambda sol: sol[6], reverse=True)

    print("\n HISTORIAL DE SOLICITUDES")
    for sol in lista:
        imprimir_solicitud(sol)


def buscar_por_nombre(solicitudes):
    
    texto = input("Escribe el nombre o parte del nombre a buscar: ").strip().lower()
    encontradas = [sol for sol in solicitudes if texto in sol[1].lower()]

    if not encontradas:
        print("\nNo se encontraron solicitudes con ese nombre.")
    else:
        print("\nSe encontraron", len(encontradas), "solicitud(es):")
        for sol in encontradas:
            imprimir_solicitud(sol)



# OPCIÓN 5 - ESTADÍSTICAS (USO DE MATRIZ)


def generar_matriz_resumen(catalogo, solicitudes):
    
    nombres = [beca[COL_NOMBRE] for beca in catalogo]
    matriz = [[0, 0] for beca in catalogo]

    for sol in solicitudes:
        if sol[2] in nombres:
            fila = nombres.index(sol[2])
            if sol[7] == "APROBADA":
                matriz[fila][0] = matriz[fila][0] + 1
            else:
                matriz[fila][1] = matriz[fila][1] + 1
    return matriz


def mostrar_estadisticas(catalogo, solicitudes):

    if not solicitudes:
        print("\nNo hay solicitudes registradas todavía.")
        return

    matriz = generar_matriz_resumen(catalogo, solicitudes)

    print("\n ESTADÍSTICAS POR BECA")
    print("Beca | Aprobadas | Rechazadas | Total")
    
    for f in range(len(matriz)):
        total_fila = matriz[f][0] + matriz[f][1]
        print(catalogo[f][COL_NOMBRE], "|", matriz[f][0], "|", matriz[f][1], "|", total_fila)

    
    nombres_columnas = ["aprobadas", "rechazadas"]
    for c in range(2):
        total_columna = 0
        for f in range(len(matriz)):
            total_columna = total_columna + matriz[f][c]
        print("Total de solicitudes", nombres_columnas[c], ":", total_columna)

    porcentajes = [sol[6] for sol in solicitudes if sol[7] == "APROBADA"]
    if porcentajes:
        promedio_porc = sum(porcentajes) / len(porcentajes)
        print("Porcentaje promedio asignado a aprobadas:", round(promedio_porc, 1), "%")



def main():
    print(" ████ ███  ████ █████ █████ █   █  ███     ████  █████    ████  █████  ███   ███   ████    ███ █████ █████  ████ █   █ ")
    print("█      █  █       █   █     ██ ██ █   █    █   █ █        █   █ █     █     █   █ █         █    █   █     █     ██ ██ ")
    print(" ███   █   ███    █   ████  █ █ █ █████    █   █ ████     ████  ████  █     █████  ███      █    █   ████   ███  █ █ █ ")
    print("    █  █      █   █   █     █   █ █   █    █   █ █        █   █ █     █     █   █     █     █    █   █         █ █   █ ")
    print("████  ███ ████    █   █████ █   █ █   █    ████  █████    ████  █████  ███  █   █ ████     ███   █   █████ ████  █   █ ")

    
    catalogo = cargar_catalogo(ARCHIVO_CATALOGO)
    solicitudes = cargar_solicitudes(ARCHIVO_SOLICITUDES)
    print("\nSe cargaron", len(catalogo), "becas y", len(solicitudes), "solicitudes guardadas.")

    flag = True
    while flag:
        print("\n1. Consultar catálogo y requisitos de becas")
        print("2. Registrar solicitud de beca")
        print("3. Ver historial de solicitudes")
        print("4. Buscar solicitud por nombre")
        print("5. Ver estadísticas")
        print("6. Ver obligaciones del becario")
        print("7. Salir")

        opcion = input("\nSelecciona una opción: ").strip()

        match opcion:
            case "1":
                mostrar_detalle_beca(catalogo)
            case "2":
                registrar_solicitud(catalogo, solicitudes)
            case "3":
                mostrar_historial(solicitudes)
            case "4":
                buscar_por_nombre(solicitudes)
            case "5":
                mostrar_estadisticas(catalogo, solicitudes)
            case "6":
                mostrar_obligaciones()
            case "7":
                print("\nGracias por usar el sistema de becas. ¡Hasta luego!")
                flag = False
            case _:
                print("\nOpción no válida. Ingresa un número del 1 al 7.")


main()
