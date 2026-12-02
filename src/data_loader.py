"""
/src/data_loader.py: Carga los datos
"""

from pathlib import Path
import pandas as pd

from src.config import RAW_DATA, PROCESSED_DATA

RAW_DATA_PATH = RAW_DATA / "personal_finance_tracker_dataset.csv"
CLEAN_DATA_PATH = PROCESSED_DATA / "finanzas_limpio.csv"

# Carga de datos
def load_data(path: Path | str = RAW_DATA_PATH, parse_dates: list[str] | None = None) -> pd.DataFrame:
    """
    Carga los datos desde un archivo CSV y devuelve un DataFrame de pandas.

    Args:
        path (Path | str): Ruta al archivo CSV. Por defecto, RAW_DATA_PATH.
        parse_dates (list[str] | None): Columnas a convertir a tipo datetime. Si es None, se convierte "date".

    Returns:
        pd.DataFrame: DataFrame con los datos cargados.

    Raises:
        FileNotFoundError: Si el archivo no existe en la ruta especificada.
    """
    file_path = Path(path)
    if not file_path.exists():
        raise FileNotFoundError(f"No se encontró el archivo de datos en: {file_path}")
    
    if parse_dates is None:
        parse_dates = ["date"]

    return pd.read_csv(file_path, parse_dates=parse_dates)


def load_clean_data() -> pd.DataFrame:
    """Carga el dataset limpio generado en la fase 1 (notebooks/01_data_audit.ipynb)."""
    return load_data(CLEAN_DATA_PATH)

