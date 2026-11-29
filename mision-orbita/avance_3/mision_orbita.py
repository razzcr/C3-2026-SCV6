# Curso: CENFOTEC - Programacion
# Archivo: mision_orbita.py
# Integrante: Carlos Esteban Monge Barquero
# Fecha: 2026-11-23
# Version: 5.0 (Avance 3 - entrega final)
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

# ===== Calculo de consumo diario =====
def calcular_consumo_diario(tripulantes):
    # Oxigeno y provisiones dependen de los tripulantes, combustible y energia no
    consumo = [CONSUMO_COMBUSTIBLE_DIARIO,
               CONSUMO_OXIGENO_DIARIO_POR_TRIPULANTE * tripulantes,
               CONSUMO_ENERGIA_DIARIO,
               CONSUMO_PROVISIONES_DIARIO_POR_TRIPULANTE * tripulantes]
    return consumo


# ===== Viaje de ida =====
def viajar_al_destino(recursos, dias_viaje, tripulantes):
    # El lanzamiento ya fue autorizado, asi que aqui se resta el consumo de toda
    # la ida de una vez, sin simular dia por dia (eso queda para el regreso)
    print("=== VIAJE DE IDA ===")
    consumo = calcular_consumo_diario(tripulantes)

    nuevos_recursos = []
    for i in range(len(RECURSOS)):
        nuevos_recursos.append(recursos[i] - consumo[i] * dias_viaje)

    print(f"La nave llegó a su destino en {dias_viaje} días.")
    mostrar_recursos(nuevos_recursos)
    return nuevos_recursos


# ===== Verificacion de recursos suficientes para un dia mas =====
def recursos_alcanzan(recursos, consumo):
    alcanzan = True
    for i in range(len(RECURSOS)):
        if recursos[i] < consumo[i]:
            alcanzan = False

    return alcanzan


# ===== Simulacion del trayecto dia por dia =====
def simular_trayecto(recursos, dias, tripulantes):
    # Modifica "recursos" in place (listas se pasan por referencia), asi quien
    # llama a esta funcion ve el estado final sin tener que reasignar nada
    consumo = calcular_consumo_diario(tripulantes)
    dias_completados = 0
    puede_continuar = True

    while dias_completados < dias and puede_continuar:
        if recursos_alcanzan(recursos, consumo):
            for i in range(len(RECURSOS)):
                recursos[i] = recursos[i] - consumo[i]
            dias_completados = dias_completados + 1
            print(f"Día {dias_completados} | Combustible: {recursos[COMBUSTIBLE]} | "
                  f"Oxígeno: {recursos[OXIGENO]} | Energía: {recursos[ENERGIA]} | "
                  f"Provisiones: {recursos[PROVISIONES]}")
        else:
            puede_continuar = False

    return dias_completados


# ===== Presentacion de recursos restantes =====
def mostrar_recursos(recursos):
    print("Recursos restantes:")
    for i in range(len(RECURSOS)):
        nombre_recurso = RECURSOS[i].capitalize()
        print(f"- {nombre_recurso}: {recursos[i]} unidades")
    # Alternativa "mas eficiente" que en realidad es una forma mas legible usando enumerate():
    # for i, recurso in enumerate(RECURSOS):
    #     nombre_recurso = recurso.capitalize()
    #     print(f"- {nombre_recurso}: {recursos[i]} unidades")
    return


# ===== Menu de actividades de exploracion =====
def mostrar_menu_actividades():
    # Generado a partir de ACTIVIDADES: agregar una actividad nueva no requiere tocar esto
    for i in range(len(ACTIVIDADES)):
        actividad = ACTIVIDADES[i]
        print(f"{i + 1}. {actividad[ACT_NOMBRE]}")
    print(f"{len(ACTIVIDADES) + 1}. Finalizar exploración")
    # Alternativa "mas eficiente" que en realidad es una forma mas legible usando enumerate():
    # for i, actividad in enumerate(ACTIVIDADES):
    #     print(f"{i + 1}. {actividad[ACT_NOMBRE]}")
    # print(f"{len(ACTIVIDADES) + 1}. Finalizar exploración")
    return


# ===== Exploracion del destino =====
def explorar(recursos):
    # "recursos" se modifica in place para que el costo de cada actividad se
    # refleje de una vez en la siguiente vuelta del menu
    bitacora = []
    continuar = True

    while continuar:
        mostrar_menu_actividades()
        opcion = int(input("Seleccione una actividad: "))

        if 1 <= opcion <= len(ACTIVIDADES):
            actividad = ACTIVIDADES[opcion - 1]
            hay_recursos = (recursos[COMBUSTIBLE] >= actividad[ACT_COMBUSTIBLE] and
                             recursos[ENERGIA] >= actividad[ACT_ENERGIA] and
                             recursos[PROVISIONES] >= actividad[ACT_PROVISIONES])

            if hay_recursos:
                recursos[COMBUSTIBLE] = recursos[COMBUSTIBLE] - actividad[ACT_COMBUSTIBLE]
                recursos[ENERGIA] = recursos[ENERGIA] - actividad[ACT_ENERGIA]
                recursos[PROVISIONES] = recursos[PROVISIONES] - actividad[ACT_PROVISIONES]
                bitacora.append([len(bitacora) + 1, actividad[ACT_NOMBRE], actividad[ACT_PUNTOS]])
                print(f"Actividad realizada: {actividad[ACT_NOMBRE]}. Puntos obtenidos: {actividad[ACT_PUNTOS]}")
            else:
                print("Recursos insuficientes para realizar la actividad. La exploración finaliza.")
                continuar = False
        elif opcion == len(ACTIVIDADES) + 1:
            print("Exploración finalizada por la tripulación.")
            continuar = False
        else:
            print("Opción no válida.")

    return bitacora


# ===== Conteo de una actividad especifica en la bitacora =====
def contar_actividad(bitacora, nombre_actividad):
    # Conteo manual en vez de list.count(), xq el curso no lo permite
    contador = 0
    for fila in bitacora:
        if fila[BIT_ACTIVIDAD] == nombre_actividad:
            contador = contador + 1

    return contador


# ===== Suma de puntos obtenidos en la bitacora =====
def calcular_puntos(bitacora):
    # Acumulador manual en vez de sum(), misma restriccion del curso
    total = 0
    for fila in bitacora:
        total = total + fila[BIT_PUNTOS]

    return total


# ===== Resumen de la exploracion =====
def mostrar_resumen_exploracion(bitacora, recursos):
    print(f"Actividades realizadas: {len(bitacora)}")
    print(f"Muestras recolectadas: {contar_actividad(bitacora, 'Recolectar muestra')}")
    print(f"Puntos científicos: {calcular_puntos(bitacora)}")
    mostrar_recursos(recursos)
    return


















# ===== Punto de entrada del programa =====
def main():
    # El historial vive solo en memoria mientras el programa esta abierto
    historial = []
    continuar = True

    while continuar:
        mostrar_menu_principal()
        opcion = int(input("Seleccione una opción: "))

        if opcion == 1:
            mision = ejecutar_mision(len(historial) + 1)
            historial.append(mision)
        elif opcion == 2:
            mostrar_historial(historial)
        elif opcion == 3:
            continuar = False
            print("Fin del sistema Misión Órbita.")
        else:
            print("Opción no válida.")

    return


main()
