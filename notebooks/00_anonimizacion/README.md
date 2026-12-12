# 00. Anonimización temprana

Esta etapa se ejecuta antes de cualquier unión. Cada subcarpeta tiene su propio notebook de anonimización y validación; esos notebooks son el flujo operativo principal.

## Orden de ejecución

1. `01_socioeconomica/01_anonimizar_socioeconomica.ipynb` y su validación.
2. `02_ingreso_postulantes/01_anonimizar_ingreso.ipynb` y su validación.
3. `03_academica/01_anonimizar_academica.ipynb` y su validación.
4. `04_padron_estudiantes/01_anonimizar_padron.ipynb` y su validación.
5. `05_becarios/01_anonimizar_becarios.ipynb` y su validación.
6. `06_preparada_para_union/01_anonimizar_preparada.ipynb` y su validación.

## Regla de correspondencia

Una persona debe tener una sola clave sustituta estable en todas las fuentes. Además, cada código académico debe conservar una segunda clave estable: `ID_CODIGO_SUSTITUTO`. No se deben crear numeraciones independientes por archivo.

```text
DNI/persona  → ID_ESTUDIANTE_SUSTITUTO
CODIGO       → ID_CODIGO_SUSTITUTO
```

La primera clave se usa para unir información personal o socioeconómica. La segunda se usa para unir matrícula, cursos, notas y semestres. No se debe unir la académica únicamente por persona, porque una persona puede tener más de un código académico.

## Orden obligatorio

1. Leer las fuentes originales desde una ubicación privada fuera del flujo publicable.
2. Normalizar únicamente las columnas necesarias para encontrar coincidencias.
3. Crear o consultar la tabla maestra privada de correspondencias.
4. Reemplazar los identificadores en cada fuente con `ID_ESTUDIANTE_SUSTITUTO` y `ID_CODIGO_SUSTITUTO`, según corresponda.
5. Eliminar DNI, nombres, apellidos, teléfonos, correos, direcciones, fechas exactas de nacimiento y claves originales.
6. Guardar las fuentes ya anonimizadas en `data/01_data_inicial`.
7. Validar que las uniones posteriores usan solamente las claves sustitutas.

La correspondencia real → sustituta se guarda localmente en `data/00_anonimizacion/` y está excluida por `.gitignore`. No debe aparecer en notebooks, salidas, logs ni commits.

El puente privado `DNI → CODIGO → ID_ESTUDIANTE_SUSTITUTO` se genera en `data/00_anonimizacion/puente_privado_dni_codigo.csv`. Los notebooks por carpeta lo consultan; no se publica. `ID_CODIGO_SUSTITUTO` se deriva de forma determinista de `CODIGO` y permite conservar la granularidad de la clave original sin exponerla.

`02_anonimizar_con_puente_dni_codigo.ipynb`, `01_ejecutar_anonimizacion.ipynb` y `00_diagnostico_fuentes.ipynb` son auxiliares históricos. El diagnóstico general es opcional; para producir las salidas se deben usar los notebooks de cada subcarpeta.

Antes de anonimizar se puede ejecutar `scripts/00_auditar_privacidad.py`, que revisa encabezados sin mostrar datos. Después debe ejecutarse `03_validar_privacidad.ipynb`; las uniones no deben comenzar si detecta columnas identificables en las salidas.

## Validaciones mínimas

- No quedan columnas identificables directas en la salida.
- No existen claves sustitutas duplicadas dentro de la tabla maestra.
- La misma persona conserva la misma clave entre archivos.
- Las filas y vínculos esperados se conservan después de la sustitución.
- La tabla maestra no está rastreada por Git.

## Problemas detectados y solución

Durante la reproducción se detectaron cuatro errores que deben evitarse:

1. **Pérdida de 17 filas en 2021-I.** La salida antigua aplicaba `dropna(how='all')` a una fuente donde la v1 conservaba filas con al menos tres valores. La solución fue usar `count(axis=1) >= 3` y conservar la regla especial de v1 solo en la consolidación de `2020-I`.

2. **Columna sustituta rota por lectura automática.** `pd.read_csv(sep=None, engine='python')` interpretó los guiones bajos de `ID_ESTUDIANTE_SUSTITUTO` como separadores en el padrón. Las salidas deben leerse con `sep=','` explícito.

3. **Colapso de códigos académicos.** Se eliminó `CODIGO` sin crear `ID_CODIGO_SUSTITUTO`, y la unión produjo 196 filas en vez de las 146 de v1. La solución fue conservar ambas claves sustitutas y unir la académica por `ID_CODIGO_SUSTITUTO`.

4. **Fuentes duplicadas con nombres distintos.** En `06_preparada_para_union` coexistían archivos como `2021_I.xlsx` y `academica_20211.xlsx`. La fuente canónica debe ser `academica_20201.xlsx` a `academica_20232.xlsx`, con nombres de salida normalizados (`2020_I_anonimizado.csv`, etc.).

## Archivos involucrados

- `puente_privado_dni_codigo.csv`: tabla privada de correspondencias; nunca se publica.
- `03_academica/01_anonimizar_academica.ipynb`: conserva ambas claves en las fuentes académicas.
- `04_padron_estudiantes/01_anonimizar_padron.ipynb`: conserva ambas claves en el padrón.
- `06_preparada_para_union/01_anonimizar_preparada.ipynb`: genera los ocho semestres canónicos con ambas claves.
- Los notebooks de validación: comprueban filas, columnas, claves y ausencia de identificadores.

## Reglas para usar las salidas

- No mezclar archivos antiguos y nuevos dentro de `data/01_data_inicial`.
- No renombrar manualmente las salidas semestrales: los notebooks posteriores dependen de sus nombres canónicos.
- No leer CSV con `sep=None`; usar el separador explícito correspondiente.
- No eliminar `ID_CODIGO_SUSTITUTO` antes de terminar las uniones académicas.
- Validar primero `ID_ESTUDIANTE_SUSTITUTO` e `ID_CODIGO_SUSTITUTO`; después ejecutar las uniones.
- Si cambia el número de filas respecto de v1, detener el flujo y localizar el notebook que aplicó el filtro.
