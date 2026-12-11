# 02. Limpieza de datos v2

La limpieza está separada por fuente. Cada carpeta contiene notebooks Jupyter ejecutables celda por celda y consume datos anonimizados.

La limpieza modifica columnas, tipos y categorías documentadas, pero conserva los registros de datos.

## Verificación v1 frente a v2

| Salida | Filas v1 | Filas v2 | Estado |
|---|---:|---:|---|
| Socioeconómica unificada | 21 243 | 21 243 | Igual |
| Socioeconómica limpia | 21 243 | 21 243 | Igual |
| Ingreso limpio | 21 243 | 21 243 | Igual |
| Académica limpia | 228 954 | 228 954 | Igual |
| Padrón limpio | 7 729 | 7 729 | Igual |
| Becarios limpios | 478 | 477 | Diferencia justificada: v1 conserva una fila de encabezado como registro |

Las columnas personales se eliminan. El vínculo de persona es `ID_ESTUDIANTE_SUSTITUTO` y el vínculo académico por código es `ID_CODIGO_SUSTITUTO`.

## Estructura

- `01_socioeconomica/`: unión semestral y limpieza de variables socioeconómicas.
- `02_ingreso_postulantes/`: limpieza de datos de ingreso y postulantes.
- `03_academica/`: limpieza y homologación de notas por semestre, conservando las claves sustitutas necesarias para la unión.
- `04_padron_estudiantes/`: limpieza del padrón de estudiantes y matrículas.
- `05_becarios/`: limpieza de archivos de becarios.

## Qué fuentes se utilizan

| Fuente | Uso en el flujo | Motivo o condición |
|---|---|---|
| Socioeconómica | Sí | Aporta características socioeconómicas y se vincula mediante claves institucionales disponibles. |
| Académica | Sí | Aporta notas, asignaturas, matrícula y trayectoria temporal. |
| Padrón de estudiantes | Sí | Apoya la identificación y validación de estudiantes y periodos. |
| Ingreso/postulantes | Condicional | Solo se incorpora cuando la clave coincide y la información no es redundante. |
| Becarios | No automáticamente | La cobertura disponible es parcial, principalmente de Administración; no representa a todos los becarios. |

## Proceso

1. Leer la fuente anonimizada sin modificarla.
2. Diagnosticar estructura, tipos, nulos, duplicados, categorías y cobertura.
3. Aplicar únicamente reglas justificadas por la exploración.
4. Verificar filas, columnas, ambas claves sustitutas y distribuciones antes y después.
5. Guardar una salida limpia por fuente.
6. En la etapa de unión, incorporar solo las fuentes que tengan una clave compatible y cobertura suficiente.

La exploración y la limpieza son etapas de preparación; la decisión final de inclusión ocurre en `03_union_datos`. No se debe interpretar la existencia de un archivo limpio como prueba de que será utilizado en el modelo.

## Regla de ejecución

Los notebooks leen desde `reproducibility_v2/data/01_data_inicial` y escriben únicamente en `reproducibility_v2/data/02_data_unificada` o en una subcarpeta de salida documentada. No se sobreescriben los archivos originales. Las salidas de limpieza son insumos intermedios; la secuencia final de unión se valida en `03_union_datos`.

## Correspondencia con el material original

- `DATA DE DATOS SOCIOECONOMICOS.../2. Limpieza de datos.ipynb` → `01_socioeconomica/01_unir_socioeconomica.ipynb`.
- `.../3. Limpieza de datos consideraciones variable.ipynb` → `01_socioeconomica/02_limpiar_variables_socioeconomicas.ipynb`.
- `DATA DE NOTAS Y MATRICULAS.../0.1.Limpieza de datos.ipynb` → `02_ingreso_postulantes/01_limpiar_ingreso.ipynb`.
- `.../0.2` y `.../0.3` → `03_academica/01_limpiar_academica.ipynb`.
- `.../0.4` → `04_padron_estudiantes/01_limpiar_padron.ipynb`.

Los notebooks conservan trazabilidad: informan filas, columnas, faltantes y duplicados antes y después de cada transformación.
