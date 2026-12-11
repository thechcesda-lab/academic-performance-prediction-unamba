# 05. Modelamiento

Documenta la separación de variables independientes y dependientes, la categorización de `PCC`, `PCP`, `PCA` y `PF`, la división de entrenamiento/prueba y las métricas.

La versión pública debe entrenarse con datos sintéticos o anonimizados y no debe incluir identificadores personales como características.

## Organización de notebooks

### `01_entrenamiento/`

- `01_entrenamiento_conceptual.ipynb`
- `02_entrenamiento_procedimental.ipynb`
- `03_entrenamiento_actitudinal.ipynb`
- `04_entrenamiento_promedio_final.ipynb`

### `02_validacion/`

- `01_validacion_conceptual.ipynb`
- `02_validacion_procedimental.ipynb`
- `03_validacion_actitudinal.ipynb`
- `04_validacion_promedio_final.ipynb`

Son copias públicas sanitizadas de los notebooks originales: se conservaron las celdas de código, se eliminaron las salidas ejecutadas y se actualizaron las rutas para usar el dataset público de `reproducibility/data/03_data_transformada/03_dataset_modelamiento`.

El dataset público ya contiene `NSP` transformado a `-1` en `PCC`, `PCP`, `PCA` y `PF`. Por eso se eliminaron de estos notebooks las celdas que repetían `replace("NSP", -1)`. Se conserva únicamente la conversión posterior de notas a clases `0–5`.

## Metodología de modelamiento

El dataset de entrada es `reproducibility/data/03_data_transformada/03_dataset_modelamiento/dataset_final_modelamiento_cpa_historico.csv`, con 151 203 registros y 44 columnas.

Para cada modelo se realiza este flujo:

1. Se carga el dataset transformado.
2. Se renombran variables al inglés para el modelamiento.
3. Se seleccionan las variables independientes.
4. Se convierte el target de nota a clases `0–5`.
5. Se elimina el target original de `X`.
6. Se separan `X_train`, `X_test`, `y_train` y `y_test`.
7. Se entrenan clasificadores multicategoría.
8. Se calculan exactitud, reporte de clasificación y, en validación, matrices y curvas.

## Variables independientes

Las entradas incluyen variables socioeconómicas, escuela, sexo, grupo, matrícula, indicadores históricos, semestre, matriculados y pesos conceptual/procedimental/actitudinal. Las variables históricas son:

- `approved_subjects_count`;
- `nsp_count`;
- `failed_grades_average`;
- `previous_semester_average`;
- `previous_semesters_general_average`.

Las variables objetivo no se incluyen como entradas del mismo modelo.

## Targets

| Notebook | Target original | Target de clasificación |
|---|---|---|
| Conceptual | `PCC` | `PCC_CAT` |
| Procedimental | `PCP` | `PCP_CAT` |
| Actitudinal | `PCA` | `PCA_CAT` |
| Promedio final | `PF` | `PF_CAT` |

La función de clases usa:

```text
-1       -> 0 NSP
0–7      -> 1 REPROBADO
8–10     -> 2 DESAPROBADO
11–14    -> 3 APROBADO BUENO
15–17    -> 4 APROBADO MUY BUENO
18–20   -> 5 APROBADO EXCELENTE
```

## Modelos utilizados

Los notebooks de entrenamiento implementan dos clasificadores:

```python
RandomForestClassifier(
    n_estimators=1000,
    random_state=42,
    n_jobs=-1
)
```

y:

```python
ExtraTreesClassifier(
    n_estimators=100,
    random_state=42,
    max_depth=None,
    min_samples_split=2,
    min_samples_leaf=1,
    bootstrap=False,
    n_jobs=-1
)
```

La evaluación utiliza `accuracy_score` y `classification_report`. Los notebooks de validación agregan análisis de desempeño, matrices de confusión y curvas de aprendizaje.

## Nota sobre la partición

Los notebooks originales contienen dos bloques de `train_test_split`. El primer bloque usa `test_size=0.25`, `random_state=42` y `stratify=y`; posteriormente aparece otro bloque con `test_size=0.25` y `random_state=0`, que sobrescribe las variables de entrenamiento y prueba. Esta particularidad debe conservarse como parte del registro histórico o corregirse en una versión metodológica futura, documentando el cambio.
