# 01. Exploración de variables anonimizadas

Esta etapa reproduce la exploración de v1 usando exclusivamente las fuentes anonimizadas de `reproducibility_v2/data/01_data_inicial`. Los cinco notebooks mantienen el análisis por fuente: tipos, faltantes, cardinalidad, duplicados y rangos numéricos.

## Notebooks

- `01_exploracion_socioeconomica.ipynb`
- `02_exploracion_academica.ipynb`
- `03_exploracion_padron_estudiantes.ipynb`
- `04_exploracion_becarios.ipynb`
- `05_exploracion_datos_ingreso.ipynb`

## Equivalencia con v1

La lógica exploratoria se conserva, pero las entradas son CSV anonimizados. Las claves públicas son `ID_ESTUDIANTE_SUSTITUTO` para personas y `ID_CODIGO_SUSTITUTO` para registros académicos; no se muestran DNI, nombres ni códigos originales.

La exploración debe producir resultados equivalentes en estructura, tipos, faltantes y rangos cuando se comparen variables que permanecen en ambas versiones. Las diferencias esperadas son las columnas eliminadas por privacidad y los identificadores sustituidos.

No se deben usar muestras aleatorias para validar equivalencia. Para comparar resultados se usan conteos completos, nombres/orden de columnas, tipos, nulos, cardinalidad y estadísticas agregadas.

## Resultado de la ejecución actual

- Socioeconómica 2020-I: 2 101 filas, 29 columnas anonimizadas.
- Académica 2019–2023: 23 074 filas, 11 columnas anonimizadas.
- Padrón: 7 729 filas por archivo, con las claves sustitutas necesarias para vinculación.
- Becarios: 477 registros reales por archivo, con la fila de encabezado descartada.
- Ingreso/postulantes: 21 243 filas en la fuente principal, 30 columnas anonimizadas.

La cardinalidad, faltantes y rangos se calculan sobre el total de registros. Las diferencias de columnas frente a v1 se explican por la eliminación de identificadores y por `ID_ESTUDIANTE_SUSTITUTO`.

La tabla `reproducibility_v2/data/00_diccionario_variables/diccionario_anonimizacion.csv` es la referencia para interpretar esos cambios.
