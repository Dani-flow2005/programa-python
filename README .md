# programa-python

Fase 5 - Evaluación Final POA (UNAD) — **Problema 5: Horas trabajadas por un equipo**

Autor: Daniel Andrés Flórez Sanabria

## Descripción
El programa usa una matriz de 4 recursos con el formato
`[Nombre, Lunes, Martes, Miércoles, Jueves, Viernes]`, calcula el total de horas
semanales de cada uno y clasifica su jornada:

- **Sobretiempo**: más de 40 horas.
- **Horario estándar**: 40 horas o menos.

## Funciones
| Función | Qué hace |
|---|---|
| `calcular_total_horas(fila)` | Suma las horas de lunes a viernes |
| `clasificar_jornada(total)` | Devuelve la clasificación según el umbral de 40 horas |
| `mostrar_reporte(matriz)` | Muestra nombre, total y clasificación de cada recurso |

## Cómo ejecutarlo
```
python horas_trabajadas.py
```
