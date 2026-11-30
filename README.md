# Sistema de Solicitud de Becas Tec (TC1038)

Programa en Python que simula el registro y evaluación de solicitudes de beca de nivel
profesional del Tec de Monterrey, con requisitos tomados del Reglamento de Becas y
Préstamos Educativos 2025.

## Archivos
| Archivo | Para qué sirve |
|---|---|
| `becas_tec.py` | Programa principal (menú y lógica). |
| `utilidades_becas.py` | Biblioteca propia: validación de entradas y lectura/escritura de archivos. |
| `catalogo_becas.txt` | Catálogo de becas. Lo **lee** el programa al iniciar. |
| `solicitudes.txt` | Historial de solicitudes. Se **lee** al iniciar y se **escribe** (modo `a`) al registrar. Incluye datos de ejemplo. |
| `info_becas_tec.txt` | Información investigada: requisitos, conservación y obligaciones de cada beca. |

### Formato de los archivos
- `catalogo_becas.txt`: `nombre|promedio_min|paa_min|porc_min|porc_max|promedio_conservacion|solo_primer_ingreso(S/N)` (las líneas con `#` son comentarios).
- `solicitudes.txt`: `folio|nombre|beca|promedio|semestre|paa|porcentaje|estado`
- `info_becas_tec.txt`: secciones que empiezan con `=== Nombre ===`.

## Cómo ejecutarlo
1. Tener Python 3.10 o superior (se usa `match`). No necesita instalar paquetes.
2. Dejar todos los archivos en la misma carpeta.
3. Ejecutar: `python becas_tec.py`

## Menú
1. Consultar catálogo y requisitos de una beca
2. Registrar solicitud (se guarda en `solicitudes.txt`)
3. Ver historial (ordenado por folio o por porcentaje)
4. Buscar solicitud por nombre
5. Ver estadísticas (matriz becas × aprobadas/rechazadas)
6. Ver obligaciones del becario
7. Salir

## Ejemplo de uso
```
Selecciona una opción: 2
Nombre completo del aspirante: ana lópez ruiz
Ingresa el número de la beca: 8
¿En qué semestre estás? (1 = primer ingreso): 1
¿Cuál es tu promedio? (0-100): 95
¿Cuál es tu puntaje de la PAA? (400-1600): 1400

¡FELICIDADES Ana López Ruiz! Solicitud aprobada para Líderes del Mañana con 100 %
Tu folio es: 5001
```

**Nota:** el porcentaje asignado es una simulación (número al azar dentro del rango real
de la beca). En la realidad lo decide el Comité de Becas del Tec.
