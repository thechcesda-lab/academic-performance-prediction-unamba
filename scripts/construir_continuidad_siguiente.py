"""Construye la etiqueta de continuidad académica en el semestre siguiente.

La unidad de observación es estudiante-semestre. Se excluye el último semestre
observado porque no existe un semestre posterior con el cual verificar continuidad.
"""

from pathlib import Path
import pandas as pd


ROOT = Path(__file__).resolve().parents[1]
ENTRADA = ROOT / "data/02_data_unificada/03_union_socioeconomica_academica/academica_semestres_consolidada.csv"
SALIDA = ROOT / "data/04_data_desercion/continuidad_estudiante_semestre.csv"

SEMESTRES = [
    "2020-1", "2020-2", "2021-1", "2021-2",
    "2022-1", "2022-2", "2023-1", "2023-2",
]


def normalizar_semestre(valor: str) -> str:
    valor = str(valor).strip().upper()
    valor = valor.replace("SEMESTRE ACADEMICO", "").strip()
    valor = valor.replace("–", "-").replace("—", "-")
    return valor


def main() -> None:
    columnas = ["SEMESTRE", "ID_ESTUDIANTE_SUSTITUTO"]
    df = pd.read_csv(ENTRADA, usecols=columnas, encoding="utf-8-sig", dtype="string")
    df["semestre"] = df["SEMESTRE"].map(normalizar_semestre)
    df = df[df["semestre"].isin(SEMESTRES)].copy()
    df = df.dropna(subset=["ID_ESTUDIANTE_SUSTITUTO", "semestre"])

    # Varias asignaturas generan varias filas por estudiante y semestre.
    panel = df[["ID_ESTUDIANTE_SUSTITUTO", "semestre"]].drop_duplicates()
    panel["orden_semestre"] = panel["semestre"].map({s: i for i, s in enumerate(SEMESTRES)})
    panel["semestre_siguiente"] = panel["orden_semestre"].map(
        {i: SEMESTRES[i + 1] for i in range(len(SEMESTRES) - 1)}
    )

    observados = set(zip(panel["ID_ESTUDIANTE_SUSTITUTO"], panel["semestre"]))
    panel["CONTINUA_SIGUIENTE"] = panel.apply(
        lambda r: (
            int((r["ID_ESTUDIANTE_SUSTITUTO"], r["semestre_siguiente"]) in observados)
            if pd.notna(r["semestre_siguiente"])
            else pd.NA
        ),
        axis=1,
    ).astype("Int64")
    panel["DESERCION_OBSERVADA"] = (1 - panel["CONTINUA_SIGUIENTE"]).astype("Int64")
    panel = panel.rename(columns={"ID_ESTUDIANTE_SUSTITUTO": "ID_ESTUDIANTE"})
    panel = panel.sort_values(["orden_semestre", "ID_ESTUDIANTE"]).drop(columns="orden_semestre")

    SALIDA.parent.mkdir(parents=True, exist_ok=True)
    panel.to_csv(SALIDA, index=False, encoding="utf-8-sig")
    evaluables = panel["CONTINUA_SIGUIENTE"].notna()
    print(f"Entrada: {ENTRADA}")
    print(f"Salida: {SALIDA}")
    print(f"Registros estudiante-semestre: {len(panel)}")
    print(f"Registros evaluables: {int(evaluables.sum())}")
    print(f"Continúan: {int((panel.loc[evaluables, 'CONTINUA_SIGUIENTE'] == 1).sum())}")
    print(f"No continúan: {int((panel.loc[evaluables, 'CONTINUA_SIGUIENTE'] == 0).sum())}")
    print(f"No evaluables (último semestre): {int((~evaluables).sum())}")


if __name__ == "__main__":
    main()
