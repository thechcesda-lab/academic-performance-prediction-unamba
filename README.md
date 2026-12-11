# Reproducibility v2

Flujo reproducible de preparación, anonimización, integración, transformación y modelamiento de datos académicos. Esta versión trabaja únicamente con salidas anonimizadas y mantiene la lógica de procesamiento validada contra la versión de referencia.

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

El puente privado se encuentra en:

```text
data/00_anonimizacion/puente_privado_dni_codigo.csv
```

No debe publicarse, versionarse ni aparecer en logs. Las fuentes públicas de v2 no deben contener DNI, nombres, apellidos, teléfonos, correos, direcciones ni códigos originales.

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
