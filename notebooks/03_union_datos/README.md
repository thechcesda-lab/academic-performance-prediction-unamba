# 03. Unión y preparación de datos v2

Esta carpeta conserva la secuencia de v1, adaptada para trabajar únicamente con datos anonimizados. Las uniones deben utilizar `ID_ESTUDIANTE_SUSTITUTO`; no se vuelven a usar DNI, `CODIGO` ni `ID ESTUDIANTE` como claves públicas.

Todos los notebooks siguen el mismo estándar editorial: **Propósito**, **Entradas**, **Claves y orden de procesamiento**, **Salidas** y **Notas de reproducibilidad**. Después de esa ficha se conserva el código organizado en secciones de carga, diagnóstico, limpieza, unión y verificación, según corresponda.

## Secuencia

1. **01_union_tres_fuentes.ipynb**
   Integra las tres fuentes iniciales mediante las claves institucionales disponibles.

2. **02_consolidacion_datos_semestrales.ipynb**
   Concatena los archivos semestrales, revisa valores faltantes y aplica la limpieza básica de filas incompletas.

3. **03_union_docentes_cursos.ipynb**
   Consolida los semestres y prepara la relación entre cursos, docentes y registros académicos.

4. **04_union_general_con_docentes.ipynb**
   Integra la base académica general con la información de cursos/docentes y conserva los registros con `PF` disponible, que es el criterio que conduce al conjunto final de 151,203 registros.

5. **05_calculo_indicadores_academicos_historicos.ipynb**
   Calcula `N_materias_aprobadas`, `N_NSP` y `pro_nt_desaprovadas` recorriendo los semestres anteriores de cada estudiante. Para cada semestre actual, solo utiliza información previa; no usa `PCC`, `PCP`, `PCA` ni `PF` como entradas de esos conteos. El ejemplo usa datos sintéticos y no expone identificadores reales.

## Relación con las etapas siguientes

La salida preparada aquí pasa a `04_transformacion_datos`, donde se aplican los mapeos categóricos y se genera el dataset listo para modelamiento. El cálculo histórico conserva 151 203 registros y alimenta la salida final de 44 columnas.

> Nota: los notebooks fueron trasladados como base de trabajo. Antes de ejecutar la secuencia completa se deben revisar las rutas y sustituir las claves originales de unión por `ID_ESTUDIANTE_SUSTITUTO` en cada etapa.
