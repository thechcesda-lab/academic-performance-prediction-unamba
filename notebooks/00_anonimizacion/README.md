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

Una persona debe tener una sola clave sustituta estable en todas las fuentes. No se deben crear numeraciones independientes por archivo: el valor `EST_000001` debe representar a la misma persona únicamente mediante la tabla maestra privada.

## Orden obligatorio

1. Leer las fuentes originales desde una ubicación privada fuera del flujo publicable.
2. Normalizar únicamente las columnas necesarias para encontrar coincidencias.
3. Crear o consultar la tabla maestra privada de correspondencias.
4. Reemplazar los identificadores en cada fuente con `ID_ESTUDIANTE_SUSTITUTO`.
5. Eliminar DNI, nombres, apellidos, teléfonos, correos, direcciones, fechas exactas de nacimiento y claves originales.
6. Guardar las fuentes ya anonimizadas en `data/01_data_inicial`.
7. Validar que las uniones posteriores usan solamente las claves sustitutas.

La correspondencia real → sustituta se guarda localmente en `data/00_anonimizacion/` y está excluida por `.gitignore`. No debe aparecer en notebooks, salidas, logs ni commits.

El puente privado `DNI → CODIGO → ID_ESTUDIANTE_SUSTITUTO` se genera en `data/00_anonimizacion/puente_privado_dni_codigo.csv`. Los notebooks por carpeta lo consultan; no se publica.

`02_anonimizar_con_puente_dni_codigo.ipynb`, `01_ejecutar_anonimizacion.ipynb` y `00_diagnostico_fuentes.ipynb` son auxiliares históricos. El diagnóstico general es opcional; para producir las salidas se deben usar los notebooks de cada subcarpeta.

Antes de anonimizar se puede ejecutar `scripts/00_auditar_privacidad.py`, que revisa encabezados sin mostrar datos. Después debe ejecutarse `03_validar_privacidad.ipynb`; las uniones no deben comenzar si detecta columnas identificables en las salidas.

## Validaciones mínimas

- No quedan columnas identificables directas en la salida.
- No existen claves sustitutas duplicadas dentro de la tabla maestra.
- La misma persona conserva la misma clave entre archivos.
- Las filas y vínculos esperados se conservan después de la sustitución.
- La tabla maestra no está rastreada por Git.
