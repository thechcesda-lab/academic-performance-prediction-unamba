# Predicción del Rendimiento Académico en la UNAMBA

Flujo reproducible para predecir el rendimiento académico de estudiantes de la Universidad Nacional Micaela Bastidas de Apurímac (UNAMBA), utilizando datos anonimizados y modelos de aprendizaje automático.

Este repositorio contiene la versión `reproducibility_v2` del proyecto: anonimización, exploración, limpieza, integración, transformación, entrenamiento y validación.

> **Estado del proyecto:** el pipeline de datos está documentado y sus principales hitos están validados. Los notebooks de modelamiento están preparados; la generación de nuevas métricas queda pendiente.

## Repositorio

Repositorio independiente:

```text
https://github.com/thechcesda-lab/academic-performance-prediction-unamba
```

## Instalación

Se recomienda Python 3.10 o superior y un entorno virtual:

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

En Windows, la activación del entorno puede realizarse con:

```powershell
.venv\Scripts\Activate.ps1
```

## Ejecución general

Los notebooks deben ejecutarse en el siguiente orden:

```text
00_anonimizacion
01_exploracion_variables
02_limpieza_datos
03_union_datos
04_transformacion_datos
05_modelamiento
```

Antes de continuar con la siguiente etapa, se deben verificar las filas, columnas, claves, nulos y ausencia de identificadores personales.

## Descripción del proyecto

Este proyecto desarrolla un modelo de predicción del rendimiento académico de estudiantes de la Universidad Nacional Micaela Bastidas de Apurímac (UNAMBA). El flujo comienza con la recolección de información desde distintas fuentes institucionales, continúa con la exploración, limpieza, anonimización e integración de los datos, y termina con la transformación, el entrenamiento y la validación de modelos predictivos.

La versión `reproducibility_v2` presenta el proceso completo utilizando datos anonimizados. De esta manera, se documenta cómo reproducir el análisis sin exponer la identidad de los estudiantes ni los identificadores institucionales originales.

Integra información socioeconómica, postulaciones, matrícula, cursos, notas, pesos de evaluación e indicadores históricos para predecir cuatro dimensiones del rendimiento:

- desempeño conceptual (`PCC`);
- desempeño procedimental (`PCP`);
- desempeño actitudinal (`PCA`);
- promedio final (`PF`).

El objetivo de v2 es reproducir la lógica analítica de la versión de referencia conservando las mismas filas, variables, filtros y reglas de transformación, pero aplicando anonimización antes de cualquier unión. El resultado final es un dataset de `151,203` registros y `44` variables, listo para entrenar y validar modelos.

La versión pública no expone la identidad de los estudiantes. Los identificadores personales y las claves institucionales originales se sustituyen por claves estables que permiten reproducir las uniones sin revelar a quién corresponde cada registro.

## Periodo y alcance de la información

El flujo reúne información institucional correspondiente, según la fuente, al periodo comprendido entre `2019-II` y `2024-II`:

- registros académicos y de matrícula por semestre entre `2019-II` y `2024-II`;
- información socioeconómica de procesos de ingreso entre `2020-I` y `2024-II`;
- información de postulantes, inscripción y admisión de los procesos disponibles;
- padrón de estudiantes matriculados entre `2019-II` y `2024-I`;
- información académica semestral hasta `2024-I` para las fuentes preparadas para unión.

La cobertura exacta puede variar por fuente y semestre. Cada notebook conserva el conteo de registros, columnas, nulos y claves para identificar esas diferencias.

## Qué se logra al final

Al completar el flujo se obtiene:

1. un conjunto de fuentes anonimizadas y auditadas;
2. una base integrada con información académica y socioeconómica;
3. variables históricas calculadas únicamente con información disponible antes del semestre actual;
4. un dataset final de `151,203 × 44`;
5. una versión transformada numéricamente para modelamiento;
6. notebooks de entrenamiento y validación para los cuatro objetivos académicos.

Los modelos convierten las notas en seis categorías ordinales:

```text
−1 (NSP)  → 0
0–7       → 1
8–10      → 2
11–14     → 3
15–17     → 4
18–20     → 5
```

La transformación no elimina filas ni cambia el orden de los registros.

## Arquitectura

```text
data/00_anonimizacion/       Puente privado, excluido de Git
             │
             ▼
notebooks/00_anonimizacion/  Sustitución de claves y validación de privacidad
             │
             ▼
data/01_data_inicial/        Fuentes anonimizadas, sin DNI/nombres/códigos reales
             │
             ▼
notebooks/01_exploracion_variables/
             │
             ▼
notebooks/02_limpieza_datos/ → data/02_data_unificada/
             │
             ▼
notebooks/03_union_datos/    Uniones y dataset final
             │
             ▼
data/03_data_transformada/   Variables numéricas y targets categorizados
             │
             ▼
notebooks/05_modelamiento/   Entrenamiento y validación
```

## Secuencia de ejecución

```mermaid
sequenceDiagram
    participant P as Fuentes privadas
    participant A as 00 Anonimización
    participant I as 01 Datos iniciales
    participant L as 02 Limpieza
    participant U as 03 Unión
    participant T as 04 Transformación
    participant M as 05 Modelamiento

    P->>A: Leer fuentes y crear puente privado
    A->>I: Guardar fuentes anonimizadas
    I->>L: Explorar y limpiar sin exponer identidad
    L->>U: Entregar fuentes con claves sustitutas
    U->>U: Validar filas, claves y columnas
    U->>T: Dataset final 151203 × 44
    T->>T: Transformar valores sin cambiar filas
    T->>M: Datos listos para modelos
    M->>M: Entrenar y validar PCC, PCP, PCA y PF
```

## Claves y privacidad

Se utilizan dos claves estables:

| Clave | Propósito |
|---|---|
| `ID_ESTUDIANTE_SUSTITUTO` | Identificar consistentemente a una persona sin exponer su identidad. |
| `ID_CODIGO_SUSTITUTO` | Mantener la granularidad del código académico para unir matrícula, cursos y notas. |

El puente privado debe mantenerse únicamente en el entorno local autorizado y no forma parte de este repositorio. La ruta esperada durante la ejecución es:

```text
data/00_anonimizacion/puente_privado_dni_codigo.csv
```

No debe publicarse, versionarse ni aparecer en logs. Las fuentes públicas de v2 no deben contener DNI, nombres, apellidos, teléfonos, correos, direcciones ni códigos originales.

### Modelo de anonimización

La anonimización conserva la capacidad de vincular registros sin conservar los identificadores originales:

```text
DNI/persona  → ID_ESTUDIANTE_SUSTITUTO
CODIGO       → ID_CODIGO_SUSTITUTO
```

`ID_ESTUDIANTE_SUSTITUTO` representa a una persona de forma estable. `ID_CODIGO_SUSTITUTO` representa cada código académico y evita mezclar códigos distintos que pertenecen a una misma persona. Esta separación es necesaria para conservar la misma granularidad de las uniones de la fuente original.

La tabla privada de correspondencias está excluida por `.gitignore`, al igual que los archivos Excel, Parquet, salidas temporales y entornos virtuales. Sin esa tabla no es posible reconstruir la identidad real a partir de las salidas públicas.

## Fuentes y cobertura

El flujo utiliza las siguientes familias de información:

| Fuente | Contenido | Uso |
|---|---|---|
| Socioeconómica | vivienda, trabajo, ingresos, composición familiar y educación de los padres | variables explicativas |
| Ingreso/postulantes | modalidad, carrera, estado de inscripción y características de postulación | variables explicativas |
| Padrón | matrícula, sexo, escuela y relación estudiante-código | claves y variables académicas |
| Académica | semestre, asignaturas, notas, grupos y pesos | objetivos y trayectoria |
| Becarios | información complementaria de cobertura parcial | fuente auxiliar |

Las fuentes se exploran, limpian y validan antes de integrarse. Las salidas intermedias se mantienen separadas para poder localizar cualquier cambio de filas o columnas.

## Variables y estructura del dataset final

El dataset final contiene 44 variables organizadas en cuatro grupos:

1. **Características socioeconómicas y familiares:** modalidad de preparación, elección de carrera, número de postulaciones, vivienda, trabajo, financiamiento, condición económica, tamaño del hogar, actividad y condición de los padres, ingresos, gastos y nivel educativo de los padres.
2. **Características de postulación e inscripción:** sexo, tipo de colegio, estado de inscripción, estado civil, modalidad, escuela e información asociada al ingreso.
3. **Matrícula y trayectoria académica:** escuela, sexo, grupo, matrícula, número de grupos, semestre, semestres anteriores, tipo de semestre, estudiantes matriculados y promedios históricos.
4. **Evaluación académica:** pesos conceptual, procedimental y actitudinal, además de `PCC`, `PCP`, `PCA` y `PF`.

Las variables de identidad originales no forman parte del dataset público. Las claves sustitutas se utilizan durante la integración y se excluyen de las variables predictoras cuando corresponde.

## Metodología del flujo

El procesamiento se divide en seis etapas:

1. **Anonimización temprana.** Se sustituyen DNI, códigos y datos personales antes de cualquier unión.
2. **Exploración.** Se revisan tipos, nulos, duplicados, cardinalidad, rangos y cobertura.
3. **Limpieza.** Se homologan nombres, tipos, categorías y encabezados, conservando los registros válidos.
4. **Unión.** Se integran las fuentes con las claves sustitutas y se aplican los mismos filtros de la referencia.
5. **Transformación.** Se codifican variables categóricas y se convierten los objetivos en categorías ordinales.
6. **Modelamiento.** Se separan variables predictoras y objetivos, se entrenan modelos y se calculan métricas.

## Modelamiento y validación

Se construyen cuatro modelos, uno para cada dimensión del rendimiento académico:

| Modelo | Variable objetivo | Salida categórica |
|---|---|---|
| Conceptual | `PCC` | `PCC_CAT` |
| Procedimental | `PCP` | `PCP_CAT` |
| Actitudinal | `PCA` | `PCA_CAT` |
| Promedio final | `PF` | `PF_CAT` |

Para cada objetivo se ejecutan notebooks de entrenamiento y notebooks de validación. El flujo incluye selección de variables predictoras, separación de entrenamiento y prueba, estratificación cuando corresponde, entrenamiento de clasificadores, distribución de clases, exactitud, reporte de clasificación, matrices de confusión y curvas de aprendizaje.

La división documentada utiliza una proporción de prueba de `25%` y semillas aleatorias definidas en los notebooks. Los modelos de referencia incluyen `RandomForestClassifier` y `ExtraTreesClassifier`. Las métricas deben interpretarse junto con la distribución de clases y la cobertura de cada fuente.

Los indicadores históricos —por ejemplo, materias aprobadas, cantidad de NSP y promedio de desaprobadas— se calculan usando solamente semestres anteriores. Esto evita utilizar información futura del estudiante para explicar un resultado actual.

## Controles de reproducibilidad

La trazabilidad detallada de registros iniciales, duplicados, incompletos, eliminados y finales está documentada en [`docs/trazabilidad_depuracion.md`](docs/trazabilidad_depuracion.md). El documento también identifica la etapa de cada mapa de faltantes y explica por qué la fuente de becarios no se incorpora al dataset final.

Cada etapa debe verificar:

- cantidad de filas antes y después;
- nombres y orden de columnas;
- presencia de las claves sustitutas;
- ausencia de identificadores personales;
- nulos en claves y objetivos;
- duplicados esperados;
- consistencia de los filtros respecto a v1;
- conservación del orden de filas durante transformaciones.

Si una etapa cambia inesperadamente la cantidad de registros, el flujo debe detenerse antes de continuar. Las diferencias de columnas entre una fuente original y v2 solo son válidas cuando corresponden a la eliminación de información identificable o a la sustitución explícita de claves.

## Productos principales

```text
data/01_data_inicial/
    Fuentes anonimizadas por familia y periodo

data/02_data_unificada/
    Salidas intermedias de limpieza y unión

data/03_data_transformada/
    Dataset numérico de 151203 × 44

notebooks/05_modelamiento/
    Entrenamiento y validación de PCC, PCP, PCA y PF
```

El producto analítico principal es el dataset transformado de `151,203` filas y `44` variables, acompañado por los notebooks que documentan cómo se llegó a esa salida y cómo se entrenan los modelos.

## Alcance y límites

Este repositorio documenta un pipeline reproducible; no publica identidades, datos personales ni resultados que permitan identificar estudiantes. La calidad y cobertura de cada variable dependen de las fuentes institucionales disponibles. La información de becarios tiene cobertura parcial y no debe interpretarse como un padrón completo.

Los modelos y sus métricas deben interpretarse como resultados del conjunto de datos y de la partición documentada. No implican causalidad ni sustituyen una evaluación institucional, pedagógica o administrativa.

## Estructura de carpetas

```text
reproducibility_v2/
├── data/
│   ├── 00_anonimizacion/       # privado, gitignored
│   ├── 00_diccionario_variables/
│   ├── 01_data_inicial/
│   ├── 02_data_unificada/
│   ├── 03_data_transformada/
│   └── 04_data_modelamiento/
├── notebooks/
│   ├── 00_anonimizacion/
│   ├── 01_exploracion_variables/
│   ├── 02_limpieza_datos/
│   ├── 03_union_datos/
│   ├── 04_transformacion_datos/
│   └── 05_modelamiento/
├── requirements.txt
└── README.md
```

## Hitos de validación

| Etapa | Resultado esperado |
|---|---:|
| Unión inicial de tres fuentes | 146 filas |
| Consolidación semestral | 154,479 filas |
| Consolidación académica | 174,834 filas |
| Filtro de `PF` | 174,817 filas |
| Dataset final | 151,203 filas × 44 columnas |
| Dataset transformado | 151,203 filas × 44 columnas |

Cada etapa debe detenerse si cambia inesperadamente la cantidad de registros, el orden de columnas o las claves de vinculación.

## Ejecución

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

Los notebooks deben ejecutarse en orden y desde un kernel reiniciado cuando se cambien rutas o fuentes. La v1 no debe modificarse durante la ejecución de v2.
