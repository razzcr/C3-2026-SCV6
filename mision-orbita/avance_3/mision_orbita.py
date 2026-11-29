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

# Nombres de los recursos en el orden que se usara en todas las listas de recursos
RECURSOS = ("combustible", "oxigeno", "energia", "provisiones")
# Subconjunto de recursos que determinan la supervivencia si la nave queda varada
RECURSOS_VITALES = ("oxigeno", "energia", "provisiones")
# Posibles resultados finales de una mision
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

