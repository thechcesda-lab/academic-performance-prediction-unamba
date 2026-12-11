# Flujo reproducible anonimizado

Esta carpeta reconstruirá el flujo de datos y modelamiento usando una clave sustituta estable por estudiante. La tabla que relaciona la identidad real con esa clave debe permanecer fuera de esta carpeta y de cualquier versión publicable.

## Flujo

`notebooks/00_anonimizacion` → `data/01_data_inicial` → `data/02_data_unificada` → `data/03_data_transformada` → `data/04_data_modelamiento`

La carpeta privada `data/00_anonimizacion` contiene localmente la tabla maestra de correspondencias, pero está excluida por `.gitignore`. La etapa `00` elimina los identificadores personales antes de que los datos ingresen a `data/01_data_inicial`.

## Reglas principales

- Anonimizar las claves antes de cualquier unión o transformación.
- No incluir DNI, nombres, teléfonos, correos, direcciones ni fechas exactas de nacimiento.
- Reutilizar la misma clave sustituta en todas las fuentes.
- Validar filas, columnas, orden e identidad de las uniones.
- Mantener los targets `PCC`, `PCP`, `PCA` y `PF` conforme a la codificación original validada.

## Entorno

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

La tabla maestra de correspondencia real → sustituta no forma parte del repositorio.
