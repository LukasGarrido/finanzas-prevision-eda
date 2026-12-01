"""
/src/data_loader.py: Carga los datos
"""

from pathlib import Path
import pandas as pd

from src.config import RAW_DATA, PROCESSED_DATA

RAW_DATA_PATH = RAW_DATA / "personal_finance_tracker_dataset.csv"

# Carga de datos
def load_data(path: Path = RAW_DATA_PATH) -> pd.DataFrame:
    """
    Carga los datos desde un archivo CSV y devuelve un DataFrame de pandas.

    Args:
        path (Path): Ruta al archivo CSV. Por defecto, se utiliza RAW_DATA_PATH.

    Returns:
        pd.DataFrame: DataFrame que contiene los datos cargados.
    """
    try:
        data = pd.read_csv(path)
        return data
    except FileNotFoundError:
        print(f"El archivo {path} no se encontró.")
        return pd.DataFrame()  # Devuelve un DataFrame vacío si no se encuentra el archivo