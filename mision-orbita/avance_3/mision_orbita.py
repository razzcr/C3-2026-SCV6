# Curso: CENFOTEC - Programacion
# Archivo: mision_orbita.py
# Integrante: Carlos Esteban Monge Barquero
# Fecha: 2026-11-23
# Version: 3.0 (Avance 3 - entrega final)
# Descripcion: Sistema de consola "Mision Orbita" que permite planificar y
#   ejecutar misiones espaciales: calcular recursos requeridos, autorizar el
#   lanzamiento, simular el viaje de ida, realizar actividades de exploracion,
#   simular el regreso a la Tierra y generar reportes y un historial de
#   misiones. Trabajo individual, por lo que solo se implementan los
#   componentes A-F (sin busqueda ni estadisticas, exclusivos de grupos de 3).
# Repositorio: https://github.com/razzcr/C3-2026-SCV6/tree/main/mision-orbita

# ======== Constantes de datos fijos ========
# Tupla de tuplas (dato fijo): cada destino es (nombre, dias de viaje de ida)
DESTINOS = (("Luna", 3), ("Marte", 5), ("Europa", 7))

# Cada actividad: (nombre, combustible, energia, provisiones, puntos)
ACTIVIDADES = (("Analizar terreno", 0, 8, 0, 10),
               ("Recolectar muestra", 0, 12, 2, 20),
               ("Realizar observación", 0, 5, 0, 8),
               ("Sobrevolar la zona", 15, 3, 0, 25))

RECURSOS = ("combustible", "oxigeno", "energia", "provisiones")
# De estos depende sobrevivir si la nave queda varada (combustible no cuenta aqui)
RECURSOS_VITALES = ("oxigeno", "energia", "provisiones")
RESULTADOS = ("Regreso exitoso", "Regreso interrumpido", "Tripulación varada",
              "No autorizada", "No planificada")

# ===== Constantes de posicion para DESTINOS =====
DES_NOMBRE = 0
DES_DIAS = 1

# ===== Constantes de posicion para ACTIVIDADES =====
ACT_NOMBRE = 0
ACT_COMBUSTIBLE = 1
ACT_ENERGIA = 2
ACT_PROVISIONES = 3
ACT_PUNTOS = 4

# ===== Constantes de posicion para listas de recursos (recursos/requeridos/consumo) =====
COMBUSTIBLE = 0
OXIGENO = 1
ENERGIA = 2
PROVISIONES = 3

# ===== Constantes de posicion para filas de la bitacora =====
BIT_NUMERO = 0
BIT_ACTIVIDAD = 1
BIT_PUNTOS = 2

# ===== Constantes de posicion para filas de mision/historial =====
MIS_NUMERO = 0
MIS_NOMBRE = 1
MIS_DESTINO = 2
MIS_RESULTADO = 3
MIS_PUNTOS = 4

# ===== Constantes de consumo diario =====
CONSUMO_COMBUSTIBLE_DIARIO = 8
CONSUMO_OXIGENO_DIARIO_POR_TRIPULANTE = 2
CONSUMO_ENERGIA_DIARIO = 5
CONSUMO_PROVISIONES_DIARIO_POR_TRIPULANTE = 1

# Si el combustible baja de este margen, se avisa
MARGEN_MINIMO = 10

# ===== Constantes de la formula de requerimientos de ida y vuelta =====
# El viaje es de ida Y vuelta, por eso se duplica el consumo de la ida
FACTOR_IDA_VUELTA = 2
RESERVA_COMBUSTIBLE = 10
RESERVA_OXIGENO = 5
RESERVA_ENERGIA = 10
RESERVA_PROVISIONES = 3


# ===== Funciones de presentacion de destinos =====
def mostrar_destinos():
    print("Destinos disponibles:")
    for i in range(len(DESTINOS)):
        destino = DESTINOS[i]
        print(f"{i + 1}. {destino[DES_NOMBRE]} ({destino[DES_DIAS]} días)")
    # Alternativa "mas eficiente" que en realidad es una forma mas legible usando enumerate():
    # for i, destino in enumerate(DESTINOS):
    #     print(f"{i + 1}. {destino[DES_NOMBRE]} ({destino[DES_DIAS]} días)")
    return


# ===== Lectura de recursos disponibles =====
def leer_recursos():
    # Se construye en el mismo orden que RECURSOS para que todo lo demas sea consistente
    recursos = []
    for recurso in RECURSOS:
        cantidad = int(input(f"Cantidad disponible de {recurso}: "))
        recursos.append(cantidad)
    return recursos


# ===== Calculo de recursos requeridos para el viaje =====
def calcular_requeridos(dias_viaje, tripulantes):
    # Ida y vuelta (factor 2) mas una reserva de seguridad en cada recurso
    combustible_requerido = dias_viaje * CONSUMO_COMBUSTIBLE_DIARIO * FACTOR_IDA_VUELTA + RESERVA_COMBUSTIBLE
    oxigeno_requerido = dias_viaje * CONSUMO_OXIGENO_DIARIO_POR_TRIPULANTE * FACTOR_IDA_VUELTA * tripulantes + RESERVA_OXIGENO
    energia_requerida = dias_viaje * CONSUMO_ENERGIA_DIARIO * FACTOR_IDA_VUELTA + RESERVA_ENERGIA
    provisiones_requeridas = dias_viaje * tripulantes * FACTOR_IDA_VUELTA + RESERVA_PROVISIONES

    requeridos = [combustible_requerido, oxigeno_requerido, energia_requerida, provisiones_requeridas]
    return requeridos


# ===== Resumen de planificacion =====
def mostrar_resumen(nombre, destino, dias_viaje, tripulantes, recursos, requeridos):
    print(f"Misión: {nombre}")
    print(f"Destino: {destino}")
    print(f"Duración del viaje de ida: {dias_viaje} días")
    print(f"Tripulantes: {tripulantes}")

    for i in range(len(RECURSOS)):
        nombre_recurso = RECURSOS[i].capitalize()
        print(f"{nombre_recurso}: disponible {recursos[i]} | requerido {requeridos[i]}")
    # Alternativa "mas eficiente" que en realidad es una forma mas legible usando enumerate():
    # for i, recurso in enumerate(RECURSOS):
    #     nombre_recurso = recurso.capitalize()
    #     print(f"{nombre_recurso}: disponible {recursos[i]} | requerido {requeridos[i]}")

    # El margen de combustible es critico xq no hay como reabastecerse en el camino
    margen = recursos[COMBUSTIBLE] - requeridos[COMBUSTIBLE]
    print(f"Margen adicional de combustible: {margen} unidades")
    if margen < MARGEN_MINIMO:
        print("Advertencia: el margen adicional de combustible es bajo.")
    return


# ===== Autorizacion de lanzamiento =====
def autorizar_lanzamiento(disponibles, requeridos):
    # Bandera manual en vez de all(), pq el curso exige logica explicita
    autorizado = True
    for i in range(len(RECURSOS)):
        if disponibles[i] < requeridos[i]:
            autorizado = False

    if autorizado:
        print("Lanzamiento autorizado.")
    else:
        print("Lanzamiento no autorizado. La misión debe ser revisada.")
    return autorizado


# ===== Calculo de consumo diario =====
def calcular_consumo_diario(tripulantes):
    # Oxigeno y provisiones dependen de los tripulantes, combustible y energia no
    consumo = [CONSUMO_COMBUSTIBLE_DIARIO,
               CONSUMO_OXIGENO_DIARIO_POR_TRIPULANTE * tripulantes,
               CONSUMO_ENERGIA_DIARIO,
               CONSUMO_PROVISIONES_DIARIO_POR_TRIPULANTE * tripulantes]
    return consumo
