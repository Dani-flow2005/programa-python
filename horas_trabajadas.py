# ------------------------------------------------------------
# Fase 5 - Evaluación Final POA
# Problema 5: Registro de horas trabajadas por un equipo
# Lenguaje: Python
# ------------------------------------------------------------
# Cada fila de la matriz tiene el formato:
# [Nombre del recurso, Lunes, Martes, Miércoles, Jueves, Viernes]
# ------------------------------------------------------------

# Límite de horas semanales para considerar horario estándar
UMBRAL_HORAS = 40

# Matriz con 4 recursos y las horas trabajadas cada día
equipo = [
    ["Ana",    8, 8, 8, 8, 8],    # 40 horas
    ["Carlos", 9, 10, 8, 9, 9],   # 45 horas
    ["Laura",  7, 8, 6, 8, 7],    # 36 horas
    ["Pedro",  10, 9, 10, 8, 9],  # 46 horas
]


def calcular_total_horas(fila):
    """Recibe la fila de un recurso y devuelve la suma de sus horas
    de lunes a viernes (posiciones 1 a 5 de la fila)."""
    total = 0
    for i in range(1, len(fila)):
        total = total + fila[i]
    return total


def clasificar_jornada(total_horas):
    """Devuelve 'Sobretiempo' si el total supera el umbral,
    en caso contrario devuelve 'Horario estándar'."""
    if total_horas > UMBRAL_HORAS:
        return "Sobretiempo"
    else:
        return "Horario estándar"


def mostrar_reporte(matriz):
    """Recorre la matriz y muestra nombre, total y clasificación
    de cada recurso."""
    print("=" * 50)
    print("   REPORTE SEMANAL DE HORAS TRABAJADAS")
    print("=" * 50)
    print(f"{'Recurso':<12}{'Total horas':>12}   {'Clasificación'}")
    print("-" * 50)

    for fila in matriz:
        nombre = fila[0]
        total = calcular_total_horas(fila)
        clasificacion = clasificar_jornada(total)
        print(f"{nombre:<12}{total:>12}   {clasificacion}")

    print("=" * 50)


# Programa principal
mostrar_reporte(equipo)
