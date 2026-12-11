# 00. Anonimización temprana

Esta etapa se ejecuta antes de `01_data_inicial`. Su objetivo es sustituir los identificadores personales en todas las fuentes usando una tabla maestra común.

## Regla de correspondencia

Una persona debe tener una sola clave sustituta estable en todas las fuentes. No se deben crear numeraciones independientes por archivo: el valor `EST_000001` debe representar a la misma persona únicamente mediante la tabla maestra privada.

## Orden obligatorio

1. Leer las fuentes originales desde una ubicación privada fuera del flujo publicable.
2. Normalizar únicamente las columnas necesarias para encontrar coincidencias.
3. Crear o consultar la tabla maestra privada de correspondencias.
4. Reemplazar los identificadores en cada fuente con `ID_ESTUDIANTE` u otra clave de entidad.
5. Eliminar DNI, nombres, apellidos, teléfonos, correos, direcciones, fechas exactas de nacimiento y claves originales.
6. Guardar las fuentes ya anonimizadas en `data/01_data_inicial`.
7. Validar que las uniones posteriores usan solamente las claves sustitutas.

La correspondencia real → sustituta se guarda localmente en `data/00_anonimizacion/` y está excluida por `.gitignore`. No debe aparecer en notebooks, salidas, logs ni commits.

El notebook principal es `02_anonimizar_con_puente_dni_codigo.ipynb`. Usa el padrón para construir el puente `DNI → CODIGO` y después enlaza `CODIGO → ID ESTUDIANTE`. No uses `01_ejecutar_anonimizacion.ipynb` para producir la versión final si las fuentes usan identificadores de tipos distintos.

Antes de anonimizar se puede ejecutar `scripts/00_auditar_privacidad.py`, que revisa encabezados sin mostrar datos. Después debe ejecutarse `03_validar_privacidad.ipynb`; las uniones no deben comenzar si detecta columnas identificables en las salidas.

## Validaciones mínimas

- No quedan columnas identificables directas en la salida.
- No existen claves sustitutas duplicadas dentro de la tabla maestra.
- La misma persona conserva la misma clave entre archivos.
- Las filas y vínculos esperados se conservan después de la sustitución.
- La tabla maestra no está rastreada por Git.
