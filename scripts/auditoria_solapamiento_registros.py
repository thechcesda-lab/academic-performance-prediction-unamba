from pathlib import Path

import pandas as pd
from sklearn.model_selection import train_test_split


ROOT = Path(__file__).resolve().parents[1]
INPUT = ROOT / "data/02_data_unificada/05_union_final/03_bases_unificadas/dataset_unificado_final.csv"
SOURCE_WITH_ID = ROOT.parent / "reproducibility/data/03_data_transformada/01_transformacion_completa/dataset_transformado_completo.csv"
BRIDGE = ROOT / "data/00_anonimizacion/puente_privado_dni_codigo.csv"
OUTPUT = ROOT / "data/04_data_auditoria/dataset_modelamiento_con_id_registro.csv"

df = pd.read_csv(INPUT, encoding="utf-8-sig")
df.columns = df.columns.astype(str).str.replace("\ufeff", "", regex=False).str.strip()
source = pd.read_csv(SOURCE_WITH_ID, sep=None, engine="python", dtype="string")
source.columns = source.columns.astype(str).str.replace("\ufeff", "", regex=False).str.strip()
bridge = pd.read_csv(BRIDGE, dtype="string")
bridge.columns = bridge.columns.astype(str).str.replace("\ufeff", "", regex=False).str.strip()
if len(source) != len(df):
    raise ValueError(f"Filas incompatibles: fuente={len(source)}, final={len(df)}")
id_map = bridge.drop_duplicates("CODIGO").set_index("CODIGO")["ID_ESTUDIANTE_SUSTITUTO"]
id_col = "ID_ESTUDIANTE_SUSTITUTO"
student_ids = source["CODIGO"].map(id_map)
if student_ids.isna().any():
    raise ValueError(f"IDs sustitutos faltantes: {int(student_ids.isna().sum())}")
df.insert(0, id_col, student_ids.to_numpy())
OUTPUT.parent.mkdir(parents=True, exist_ok=True)
df.to_csv(OUTPUT, index=False, encoding="utf-8-sig")

def convertir_pf(valor):
    if valor == -1:
        return 0
    if 0 <= valor <= 7:
        return 1
    if 8 <= valor <= 10:
        return 2
    if 11 <= valor <= 14:
        return 3
    if 15 <= valor <= 17:
        return 4
    if 18 <= valor <= 20:
        return 5
    return pd.NA


# Replica el split de validación del notebook de modelamiento.
work = df.copy()
work["PF_CAT"] = pd.to_numeric(work["PF"], errors="coerce").map(convertir_pf)
work = work.dropna(subset=["PF_CAT"])
X = work.drop(columns=["PF_CAT"])
y = work["PF_CAT"]
X_train, X_test, _, _ = train_test_split(
    X, y, test_size=0.25, random_state=42, stratify=y
)

train_ids = set(work.loc[X_train.index, id_col])
test_ids = set(work.loc[X_test.index, id_col])
coincidentes = train_ids.intersection(test_ids)

print("Entrada:", INPUT)
print("Salida:", OUTPUT)
print("Filas:", len(df), "| Columnas originales:", len(df.columns) - 1, "| Columnas auditoría:", len(df.columns))
print("Estudiantes en entrenamiento:", len(train_ids))
print("Estudiantes en prueba:", len(test_ids))
print("Estudiantes en ambos conjuntos:", len(coincidentes))
print("Porcentaje de coincidencia:", round(len(coincidentes) / len(test_ids) * 100, 2))
