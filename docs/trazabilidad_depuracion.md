# Trazabilidad de la depuración y valores faltantes

Este documento registra la cantidad de filas al inicio y al final de cada etapa, los duplicados detectados, los registros incompletos y las filas eliminadas. Los conteos se calcularon sobre los CSV anonimizados y las salidas versionadas de `reproducibility_v2`.

## Criterios de conteo

- **Iniciales:** filas presentes en el archivo de entrada, sin contar el encabezado.
- **Duplicados:** filas completamente iguales detectadas con `DataFrame.duplicated()`.
- **Incompletos:** filas con al menos un valor nulo. En la etapa académica de unión se reportan además los registros que carecen de alguna clave u objetivo obligatorio.
- **Eliminados:** filas retiradas explícitamente por una regla del notebook. Detectar un duplicado no implica eliminarlo.
- **Finales:** filas guardadas por la etapa.

## Fuentes anonimizadas

| Fuente | Iniciales | Duplicados detectados | Filas incompletas | Eliminadas en anonimización/limpieza | Finales | Tratamiento |
|---|---:|---:|---:|---:|---:|---|
| Socioeconómica, 10 periodos | 21,243 | 0 | 21,233 | 0 | 21,243 | Se conservan las filas; los faltantes se describen y las variables identificables se retiran. |
| Ingreso/postulantes, 3 archivos | 69,363 | 0 | 21,243 | 0 | 69,363 | Se retienen las filas y se eliminan columnas no utilizables o sensibles. |
| Académica 2019–2023 | 23,074 | 1,181 | 0 | 0 | 23,074 | Los duplicados se reportan; no se eliminan automáticamente porque la granularidad académica puede representar registros válidos. |
| Padrón estudiantil | 7,729 | 224 | 0 | 0 | 7,729 | Se conserva la granularidad del padrón y se normalizan nombres de columnas. |
| Becarios, 8 archivos | 3,816 | 0 | 0 | 0 | 3,816 | Se estandarizan categorías y se eliminan datos personales. No se usa como predictor por cobertura parcial. |

Los archivos de becarios contienen `477` filas cada uno, para un total de `3,816`. La decisión de no incorporarlos al dataset final no se debe a una cantidad insuficiente de filas faltantes: se debe a que representan coberturas parciales y no un padrón completo comparable para todos los estudiantes y periodos.

## Depuración académica por semestre

La consolidación aplica estas reglas: eliminar filas completamente vacías, conservar filas con al menos tres valores no nulos y exigir `ID_CODIGO_SUSTITUTO`, `PCC`, `PCP`, `PCA` y `PF`. Para `2020_I`, además, se aplica `dropna()` completo porque la fuente contiene dos registros incompletos.

| Semestre | Iniciales | Duplicados detectados | Incompletos retirados | Finales |
|---|---:|---:|---:|---:|
| 2020-I | 20,340 | 1 | 2 | 20,338 |
| 2020-II | 15,299 | 45 | 0 | 15,299 |
| 2021-I | 22,754 | 13 | 17 | 22,737 |
| 2021-II | 21,377 | 0 | 0 | 21,377 |
| 2022-I | 20,846 | 25 | 0 | 20,846 |
| 2022-II | 21,399 | 0 | 0 | 21,399 |
| 2023-I | 22,358 | 0 | 0 | 22,358 |
| 2023-II | 30,463 | 8,065 | 0 | 30,463 |
| **Total** | **174,836** | **8,149** | **19** | **174,817** |

Los duplicados anteriores son un diagnóstico de filas completas repetidas; no se restan del total porque el pipeline conserva la observación académica y aplica los filtros definidos por claves y objetivos.

## Hitos de integración

| Etapa | Filas | Columnas | Duplicados completos | Incompletas | Filas eliminadas en la etapa |
|---|---:|---:|---:|---:|---:|
| Consolidación académica para unión | 154,479 | 14 | 8,135 | 0 | 17 |
| Unión inicial de tres fuentes | 146 | 41 | 12 | 146 | 0 |
| Consolidación académica por semestres | 174,834 | 15 | 8,148 | 17 | 2 |
| Filtro de `PF` | 174,817 | 15 | 8,135 | 0 | 17 |
| Dataset final | 151,203 | 44 | 1,863 | 0 | 0 |
| Dataset transformado | 151,203 | 44 | — | 0 | 0 |

La consolidación de `154,479` parte de los siete semestres usados por el notebook (`154,496` filas) y excluye `17` registros de `2021-I` que no tienen todos los campos obligatorios. La consolidación amplia de ocho semestres conserva `174,834` filas después de retirar únicamente los dos registros incompletos de `2020-I`; posteriormente el filtro de `PF` retira otros `17` registros.

## Etapas de los mapas de faltantes

Los mapas de faltantes deben leerse según el título y la ubicación del notebook:

1. `notebooks/01_exploracion_variables/`: diagnóstico de las fuentes anonimizadas antes de limpiar. Los faltantes observados aquí son parte de la fuente y no significan que ya exista una imputación pendiente.
2. `notebooks/02_limpieza_datos/`: comparación antes/después de normalizar nombres, categorías y columnas. La limpieza no imputa valores faltantes; conserva los faltantes cuando no existe una regla institucional para reemplazarlos.
3. `notebooks/03_union_datos/`: faltantes usados como criterio de exclusión para las claves y objetivos necesarios para unir o modelar. Aquí sí se eliminan los 19 registros académicos incompletos y los 17 registros sin `PF` que están documentados arriba.
4. `notebooks/04_transformacion_datos/`: transformación de variables y objetivos. No elimina filas; el resultado conserva `151,203` registros.

Por tanto, cualquier texto que diga que existen “tratamientos pendientes” debe sustituirse por: **los valores faltantes fueron diagnosticados y conservados cuando no impedían el objetivo de la etapa; los registros sin claves u objetivos obligatorios fueron excluidos durante la consolidación académica. La fuente de becarios se excluyó por cobertura parcial, no por falta de tratamiento de valores faltantes.**

