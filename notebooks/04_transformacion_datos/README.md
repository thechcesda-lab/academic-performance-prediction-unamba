# 04. Transformación de datos

Documenta la transformación final de la data unificada para preparar el archivo que recibe el modelo.

## Notebooks de esta etapa

1. `01_transformacion_dataset_final.ipynb`: copia pública sanitizada del notebook original que documenta la codificación de variables, la transformación de targets y la preparación de la data que recibe el modelo.

El cálculo de indicadores históricos pertenece a `03_union_datos`, porque se realiza antes de esta transformación final.

## Salida verificada

La ejecución v2 conserva las 174,817 filas recibidas y transforma los valores sin eliminar registros ni cambiar su orden:

```text
reproducibility_v2/data/03_data_transformada/01_transformacion_completa/dataset_transformado_academica.csv
Filas: 174817
Columnas: 17
```

Las variables `PCC`, `PCP`, `PCA` y `PF` se convierten a categorías ordinales; las variables categóricas restantes se codifican con mapas deterministas ordenados. Se verifica que no haya columnas no numéricas, que se conserve el orden de filas y que la cantidad de registros sea idéntica antes y después.
