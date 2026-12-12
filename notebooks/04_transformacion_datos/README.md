# 04. Transformación de datos

Documenta la transformación final del dataset v2 de 151 203 registros y 44 variables, equivalente a la etapa de transformación de v1.

## Notebooks de esta etapa

1. `01_transformacion_dataset_final.ipynb`: copia pública sanitizada del notebook original que documenta la codificación de variables, la transformación de targets y la preparación de la data que recibe el modelo.

El cálculo de indicadores históricos pertenece a `03_union_datos`, porque se realiza antes de esta transformación final.

## Salida verificada

La ejecución v2 conserva las 151,203 filas y las 44 columnas recibidas, sin eliminar registros ni cambiar su orden:

```text
reproducibility_v2/data/03_data_transformada/01_transformacion_completa/dataset_transformado_44_variables.csv
Filas: 151203
Columnas: 44
```

## Validaciones

El notebook verifica:

- entrada de `151203 × 44`;
- transformación ordinal de `PCC`, `PCP`, `PCA` y `PF`;
- codificación determinista de variables categóricas;
- ausencia de columnas no numéricas al finalizar;
- conservación de filas, columnas y orden;
- muestra aleatoria fija de 100 filas contra la salida equivalente de v1 usando `random_state=42`.

La entrada del modelamiento se mantiene en el dataset final de 44 variables antes de volver a aplicar la categorización de targets. Esto evita transformar dos veces `PCC`, `PCP`, `PCA` y `PF`.
