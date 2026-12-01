"""
/src/config.py: rutas y parámetros del proyecto, para definirlos una vez y reutilizarlos.
"""

from pathlib import Path

import pandas as pd

#Rutas

ROOT = Path(__file__).resolve().parents[1] 
RAW_DATA = ROOT / "data/raw"
PROCESSED_DATA = ROOT / "data/processed"