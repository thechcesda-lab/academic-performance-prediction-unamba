"""Punto de entrada reservado para la anonimización temprana.

La implementación debe configurarse con las columnas reales antes de ejecutarse.
No procesa archivos automáticamente para evitar una sustitución incorrecta.
"""

from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
PRIVATE_MAPPING = ROOT / "data" / "00_anonimizacion"
INITIAL_DATA = ROOT / "data" / "01_data_inicial"


def main() -> None:
    raise NotImplementedError(
        "Configura primero las fuentes y columnas de identidad; "
        "la tabla maestra debe permanecer en data/00_anonimizacion/ y "
        "las salidas anonimizadas en data/01_data_inicial/."
    )


if __name__ == "__main__":
    main()
