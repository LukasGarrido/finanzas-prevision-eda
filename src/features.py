"""
/src/features.py: Prepara las variables para predecir savings_goal_met

Se usa solo información que se supone conocida al empezar el mes. Los gastos y el
ahorro del mes se excluyen porque revelan la respuesta (data leakage).
"""

import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.model_selection import StratifiedGroupKFold
from sklearn.preprocessing import OneHotEncoder, StandardScaler

OBJETIVO = "savings_goal_met"
GRUPO = "user_id"

NUMERICAS = [
    "monthly_income",
    "budget_goal",
    "credit_score",
    "debt_to_income_ratio",
    "loan_payment",
    "emergency_fund",
    "meta_sobre_ingreso",
    "cobertura_emergencia",
]
CATEGORICAS = ["income_type", "financial_scenario"]


def preparar_datos(data: pd.DataFrame) -> tuple[pd.DataFrame, pd.Series, pd.Series]:
    """Devuelve las variables (X), el objetivo (y) y el usuario de cada fila (grupos)."""
    data = data.copy()
    data["meta_sobre_ingreso"] = data["budget_goal"] / data["monthly_income"]
    # Ingresos mensuales que cubre el fondo de emergencia
    data["cobertura_emergencia"] = data["emergency_fund"] / data["monthly_income"]

    return data[NUMERICAS + CATEGORICAS], data[OBJETIVO], data[GRUPO]


def separar(X: pd.DataFrame, y: pd.Series, grupos: pd.Series, semilla: int = 42):
    """
    Separa en entrenamiento (80%) y prueba (20%) sin repetir usuarios entre ambos.

    Returns:
        X_train, X_test, y_train, y_test, grupos_train
    """
    cortes = StratifiedGroupKFold(n_splits=5, shuffle=True, random_state=semilla)
    train, test = next(cortes.split(X, y, grupos))
    return X.iloc[train], X.iloc[test], y.iloc[train], y.iloc[test], grupos.iloc[train]


def crear_preprocesador() -> ColumnTransformer:
    """Escala los números y codifica las categorías. Se ajusta dentro del Pipeline."""
    return ColumnTransformer([
        ("numericas", StandardScaler(), NUMERICAS),
        ("categoricas", OneHotEncoder(handle_unknown="ignore"), CATEGORICAS),
    ])
