"""Audita encabezados de las fuentes sin imprimir valores personales."""
from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
BASE = ROOT.parent / "reproducibility" / "data" / "01_data_inicial"

SENSIBLES = {
    "dni", "documento", "nro_documento", "nombre", "nombres", "apellido",
    "apellidos", "telefono", "celular", "email", "correo", "direccion",
    "fecha_nacimiento", "nacimiento", "ubigeo", "distrito", "codigo_modular",
    "id estudiante", "codigo", "cod estudiante",
}

def leer_columnas(path: Path) -> list[str]:
    if path.suffix.lower() == ".csv":
        return [str(c) for c in pd.read_csv(path, nrows=0, sep=None, engine="python").columns]
    return [str(c) for c in pd.read_excel(path, nrows=0, dtype="string", engine="calamine").columns]

def sospechosa(columna: str) -> bool:
    texto = columna.strip().lower().replace("_", " ")
    return any(token in texto for token in SENSIBLES)

def main() -> None:
    archivos = sorted(p for p in BASE.rglob("*") if p.suffix.lower() in {".xls", ".xlsx", ".csv"})
    if not archivos:
        raise FileNotFoundError(f"No hay fuentes en {BASE}")
    for path in archivos:
        columnas = leer_columnas(path)
        halladas = [c for c in columnas if sospechosa(c)]
        print(f"\n{path.relative_to(BASE)}")
        print(f"  columnas={len(columnas)}")
        print(f"  revisar={halladas or 'ninguna detectada'}")

if __name__ == "__main__":
    main()
