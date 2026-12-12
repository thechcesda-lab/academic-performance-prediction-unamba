# 03. Unión y preparación de datos v2

Esta carpeta conserva la secuencia de v1, adaptada para trabajar con datos anonimizados. Las uniones de persona utilizan `ID_ESTUDIANTE_SUSTITUTO` y las uniones académicas utilizan `ID_CODIGO_SUSTITUTO`; DNI, `CODIGO` e `ID ESTUDIANTE` no se publican.

Todos los notebooks siguen el mismo estándar editorial: **Propósito**, **Entradas**, **Claves y orden de procesamiento**, **Salidas** y **Notas de reproducibilidad**. Después de esa ficha se conserva el código organizado en secciones de carga, diagnóstico, limpieza, unión y verificación, según corresponda.

## Secuencia

1. **01_union_tres_fuentes.ipynb**
   Integra socioeconómica 2020-I, padrón y académica por las dos claves sustitutas. Resultado verificado: 146 filas.

2. **02_consolidacion_datos_semestrales.ipynb**
   Consolida siete semestres y filtra claves y targets obligatorios. Resultado verificado: 154,479 filas.

3. **03_union_docentes_cursos.ipynb**
   Consolida ocho semestres preparados, conserva la regla especial de 2020-I de v1 y mantiene las claves sustitutas. Resultado verificado: 174,834 filas.

4. **04_union_general_con_docentes.ipynb**
   Integra la base académica general con la información de cursos/docentes y conserva los registros con `PF` disponible. Resultado verificado: 174,817 registros.

5. **05_calculo_indicadores_academicos_historicos.ipynb**
   Calcula y documenta los indicadores históricos sobre la base final. La salida histórica se integra en el dataset final de 44 variables.

6. **06_union_final_modelamiento.ipynb**
   Genera y valida la salida final equivalente a v1: 151,203 filas y 44 variables.

## Relación con las etapas siguientes

La salida final pasa a `04_transformacion_datos`, donde se aplican los mapeos categóricos y se genera el dataset transformado. La secuencia verificada es:

```text
01 unión de tres fuentes: 146 filas
02 limpieza semestral:   154,479 filas
03 consolidación:        174,834 filas
04 filtro PF:             174,817 filas
06 dataset final:         151,203 filas × 44 columnas
```

Todas las salidas se guardan bajo `reproducibility_v2/data/02_data_unificada/` y cada notebook valida sus entradas, filas y columnas antes de continuar.
