# Misión Órbita — Proyecto Final

Sistema de consola en Python para planificar y ejecutar misiones espaciales de ida y vuelta. El usuario elige un destino y registra la tripulación y los recursos disponibles (combustible, oxígeno, energía y provisiones). Con eso el sistema calcula los recursos requeridos, autoriza o rechaza el lanzamiento, simula el viaje de ida, permite hacer actividades de exploración científica, simula el regreso día por día (o la supervivencia si la tripulación queda varada) y al final muestra un reporte ordenado y el historial de todas las misiones.

## Información del curso

- **Curso:** SOFT-01 Principios de Programación 1 — sección SCV6
- **Universidad:** CENFOTEC
- **Periodo:** C3-2026
- **Docente:** Verónica Mora Lezcano
- **Integrante:** Carlos Esteban Monge Barquero (trabajo individual)
- **Repositorio:** https://github.com/razzcr/C3-2026-SCV6/tree/main/mision-orbita
- **Rama a revisar:** `main`

## Estructura del repositorio

```
mision-orbita/
├── avance_1/
│   ├── ejercicio1_recursos.py
│   ├── ejercicio2_combustible.py
│   ├── ejercicio3_soporte_tripulacion.py
│   └── ejercicio4_autorizacion.py
├── avance_2/
│   ├── ejercicio7_exploracion.py
│   └── ejercicio8_regreso.py
├── avance_3/
│   └── mision_orbita.py
├── documentacion/
│   ├── avance1_documentacion.pdf
│   ├── avance2_documentacion.pdf
│   └── avance3_documentacion.pdf
└── README.md
```

## Avance 3 — Sistema integrado (entrega final, 1 de diciembre de 2026)

`avance_3/mision_orbita.py` integra en un solo programa los ejercicios de los avances 1 y 2, reorganizados en 28 funciones más `main()`. Como el trabajo es individual, incluye los componentes A a F (los componentes G, búsqueda, y H, estadísticas, son solo para grupos de 3 personas).

| Componente | Qué hace | Funciones principales |
| --- | --- | --- |
| A. Preparación y autorización | Pide el nombre de la misión, los tripulantes, el destino y los recursos; calcula los requeridos, muestra el resumen y autoriza o rechaza el lanzamiento. | `mostrar_destinos`, `leer_recursos`, `calcular_requeridos`, `mostrar_resumen`, `autorizar_lanzamiento` |
| B. Viaje de ida | Resta el consumo de todos los días de ida y muestra los recursos al llegar. | `calcular_consumo_diario`, `viajar_al_destino`, `recursos_alcanzan`, `simular_trayecto`, `mostrar_recursos` |
| C. Exploración con bitácora | Menú de actividades que consumen recursos y suman puntos; cada actividad se registra en una bitácora (matriz). | `mostrar_menu_actividades`, `explorar`, `contar_actividad`, `calcular_puntos`, `mostrar_resumen_exploracion` |
| D. Regreso y supervivencia | Si el combustible alcanza, simula el regreso día por día; si no, calcula los días de supervivencia y los recursos limitantes. | `puede_regresar`, `calcular_supervivencia`, `obtener_limitantes`, `regresar` |
| E. Reporte final ordenado | Muestra el resultado de la misión y la bitácora de mayor a menor puntaje. | `obtener_puntos_actividad`, `ordenar_bitacora`, `mostrar_reporte`, `ejecutar_mision` |
| F. Menú principal e historial | Menú para planificar misiones, ver el historial ordenado por puntos o salir. | `mostrar_menu_principal`, `obtener_puntos_mision`, `ordenar_historial`, `linea_mision`, `mostrar_historial`, `main` |

Cada misión termina con uno de cinco resultados: **Regreso exitoso**, **Regreso interrumpido**, **Tripulación varada**, **No autorizada** o **No planificada**.

## Avances anteriores

### Avance 1 — Entregado el 14 de octubre de 2026

- **`ejercicio1_recursos.py` — Reporte de recursos de la misión.** Calcula el combustible (ida, regreso y reserva), el oxígeno, la energía y las provisiones para el recorrido de ida y vuelta, e imprime un reporte.
- **`ejercicio2_combustible.py` — Verificación de combustible.** Calcula el combustible total necesario (con reserva de emergencia) y el margen adicional, y advierte si el margen es menor al mínimo recomendado.
- **`ejercicio3_soporte_tripulacion.py` — Soporte a la tripulación.** Determina si el oxígeno y las provisiones alcanzan para sostener a la tripulación.
- **`ejercicio4_autorizacion.py` — Autorización de lanzamiento.** Evalúa si los cuatro recursos son suficientes para autorizar el lanzamiento.

### Avance 2 — Entregado el 8 de noviembre de 2026

- **`ejercicio7_exploracion.py` — Exploración científica.** Menú repetitivo de actividades que consumen energía y provisiones y otorgan puntos; al terminar muestra un resumen de la exploración.
- **`ejercicio8_regreso.py` — Regreso y supervivencia.** Simula el regreso día por día si el combustible alcanza; si no, calcula los días de supervivencia de la tripulación varada y el recurso (o recursos) limitante.

## Cómo ejecutar

Se necesita Python 3 (sin librerías adicionales).

**Sistema integrado (Avance 3):**

```bash
cd avance_3
python mision_orbita.py
```

El programa muestra el menú principal:

1. Planificar y ejecutar una misión
2. Ver historial de misiones
3. Salir

Todas las entradas se digitan por consola y se asume que son números enteros positivos (excepto el nombre de la misión). El historial vive solo en memoria mientras el programa está abierto.

**Ejercicios de los avances anteriores:**

```bash
cd avance_1
python ejercicio1_recursos.py
python ejercicio2_combustible.py
python ejercicio3_soporte_tripulacion.py
python ejercicio4_autorizacion.py

cd ../avance_2
python ejercicio7_exploracion.py
python ejercicio8_regreso.py
```

## Convenciones y estilos de programación

- Variables y funciones en minúscula con `snake_case`; las funciones auxiliares empiezan con un verbo (`calcular_`, `mostrar_`, `ordenar_`, `obtener_`).
- Constantes en MAYÚSCULAS al inicio del archivo, sin números mágicos en las fórmulas. Las posiciones de listas, tuplas y matrices se leen con constantes de posición (por ejemplo, `recursos[OXIGENO]` y `fila[BIT_PUNTOS]`).
- Indentación de 4 espacios, espacios alrededor de los operadores y líneas en blanco entre bloques lógicos.
- Encabezado con archivo, curso, integrante, fecha, versión y descripción; comentarios que explican el porqué de las decisiones, sin comentar cada línea.
- Cada función tiene un solo `return`, al final. Los ciclos terminan por su condición, sin `break`, `continue`, `exit()` ni `quit()`.
- Estructuras permitidas: listas, tuplas y matrices. No se usan diccionarios, conjuntos, `global`, `lambda`, clases, archivos, JSON ni `import`. Para ordenar se usa `sorted()` con una función propia como `key`.
- Contadores y acumuladores manuales en lugar de `count()` y `sum()`.

## Documentación

La documentación del Avance 3 está en `documentacion/avance3_documentacion.pdf` (código en su versión 5.3). Incluye la tabla de variables organizada por función, los 9 diagramas de flujo requeridos, el código fuente, la tabla de 23 casos de prueba, las capturas de la terminal de las 16 ejecuciones (E1 a E16) y la tabla de cambios. La documentación de los avances 1 y 2 está en la misma carpeta.
