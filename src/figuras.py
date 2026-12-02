"""
/src/figuras.py: Genera los gráficos del informe en docs/img/

Ejecutar desde la raíz del proyecto: python -m src.figuras
"""

import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns
from sklearn.inspection import permutation_importance
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import ConfusionMatrixDisplay
from sklearn.pipeline import Pipeline

from src.config import ROOT
from src.data_loader import load_clean_data
from src.features import crear_preprocesador, preparar_datos, separar

SALIDA = ROOT / "docs/img"
ESTRES = {"Low": "Bajo", "Medium": "Medio", "High": "Alto"}
INGRESOS = {"Salary": "Sueldo", "Freelance": "Independiente", "Mixed": "Mixto"}
ESCENARIOS = {"normal": "Normal", "inflation": "Inflación", "recession": "Recesión"}


def guardar(nombre: str) -> None:
    plt.tight_layout()
    plt.savefig(SALIDA / f"{nombre}.png", dpi=110)
    plt.close()


def figura_objetivos(data: pd.DataFrame) -> None:
    _, ejes = plt.subplots(1, 2, figsize=(10, 3.5))
    estres = data["financial_stress_level"].map(ESTRES).value_counts().loc[list(ESTRES.values())]
    metas = data["savings_goal_met"].map({0: "No", 1: "Sí"}).value_counts()
    for eje, serie, titulo in zip(ejes, [estres, metas], ["Nivel de estrés", "Meta de ahorro cumplida"]):
        eje.bar(serie.index, serie.values)
        eje.set_title(titulo)
        eje.set_ylabel("Registros")
    guardar("objetivos")


def figura_distribuciones(data: pd.DataFrame) -> None:
    columnas = {"monthly_income": "Ingreso mensual", "monthly_expense_total": "Gasto mensual",
                "actual_savings": "Ahorro real"}
    _, ejes = plt.subplots(1, 3, figsize=(12, 3.5))
    for eje, (columna, titulo) in zip(ejes, columnas.items()):
        sns.histplot(data[columna], bins=36, ax=eje)
        eje.set_title(titulo)
        eje.set_xlabel("")
        eje.set_ylabel("Registros")
    guardar("distribuciones")


def figura_estres(data: pd.DataFrame) -> None:
    _, ejes = plt.subplots(1, 2, figsize=(10, 4), sharey=True)
    grupos = [("income_type", INGRESOS, "Por tipo de ingreso"),
              ("financial_scenario", ESCENARIOS, "Por escenario económico")]
    for eje, (columna, nombres, titulo) in zip(ejes, grupos):
        tabla = pd.crosstab(data[columna].map(nombres), data["financial_stress_level"].map(ESTRES), normalize="index")
        (tabla[list(ESTRES.values())] * 100).plot(kind="bar", stacked=True, ax=eje, rot=0, legend=False)
        eje.set_title(titulo)
        eje.set_xlabel("")
        eje.set_ylabel("% de registros")
    ejes[1].legend(title="Estrés", bbox_to_anchor=(1, 1))
    guardar("estres")


def figura_tiempo(data: pd.DataFrame) -> None:
    alto = data.set_index("date")["financial_stress_level"].eq("High").resample("QS").mean() * 100
    plt.figure(figsize=(10, 3.5))
    plt.plot(alto.index, alto.values, marker="o")
    plt.ylim(0, 35)
    plt.title("Registros con estrés alto por trimestre (%)")
    guardar("tiempo")


def figuras_modelo(data: pd.DataFrame) -> pd.Series:
    """Genera la matriz de confusión y la importancia, y devuelve esta última."""
    X, y, grupos = preparar_datos(data)
    X_train, X_test, y_train, y_test, _ = separar(X, y, grupos)
    modelo = Pipeline([
        ("preparacion", crear_preprocesador()),
        ("modelo", LogisticRegression(class_weight="balanced", max_iter=1000)),
    ]).fit(X_train, y_train)

    _, eje = plt.subplots(figsize=(5, 4))
    ConfusionMatrixDisplay.from_estimator(modelo, X_test, y_test, ax=eje, cmap="Blues",
                                          display_labels=["No cumple", "Cumple"])
    eje.set_xlabel("Predicción")
    eje.set_ylabel("Real")
    guardar("matriz_confusion")

    nombres = {
        "monthly_income": "Ingreso mensual", "budget_goal": "Monto de la meta",
        "credit_score": "Puntaje crediticio", "debt_to_income_ratio": "Deuda / ingreso",
        "loan_payment": "Cuota de préstamo", "emergency_fund": "Fondo de emergencia",
        "meta_sobre_ingreso": "Meta / ingreso", "cobertura_emergencia": "Fondo / ingreso",
        "income_type": "Tipo de ingreso", "financial_scenario": "Escenario económico",
    }
    resultado = permutation_importance(modelo, X_test, y_test, scoring="average_precision",
                                       n_repeats=30, random_state=42)
    serie = pd.Series(resultado.importances_mean, index=X.columns).rename(nombres).sort_values()
    serie.plot(kind="barh", figsize=(8, 4))
    plt.xlabel("Caída de average precision")
    guardar("importancia")
    return serie


def figura_resumen(data: pd.DataFrame, importancia: pd.Series) -> None:
    """Los tres gráficos principales en una sola imagen, para el README."""
    figura, ejes = plt.subplot_mosaic([["meta", "estres"], ["importancia", "importancia"]], figsize=(10, 7))

    metas = data["savings_goal_met"].map({0: "No", 1: "Sí"}).value_counts(normalize=True) * 100
    barras = ejes["meta"].bar(metas.index, metas.values)
    ejes["meta"].bar_label(barras, fmt="%.0f%%")
    ejes["meta"].set_title("Pocos cumplen la meta de ahorro")
    ejes["meta"].set_ylabel("% de registros")
    ejes["meta"].set_ylim(0, 105)

    alto = data["financial_stress_level"].eq("High").groupby(data["financial_scenario"].map(ESCENARIOS)).mean() * 100
    barras = ejes["estres"].bar(alto.index, alto.values)
    ejes["estres"].bar_label(barras, fmt="%.1f%%")
    ejes["estres"].set_title("El estrés alto casi no cambia por escenario")
    ejes["estres"].set_ylabel("% con estrés alto")
    ejes["estres"].set_ylim(0, 30)

    principales = importancia.nlargest(4).sort_values()
    ejes["importancia"].barh(principales.index, principales.values)
    ejes["importancia"].set_title("El ingreso es lo que más pesa en la predicción de la meta")
    ejes["importancia"].set_xlabel("Caída de average precision")

    for eje in ejes.values():
        eje.spines[["top", "right"]].set_visible(False)
    figura.tight_layout(h_pad=3, w_pad=3)
    figura.savefig(SALIDA / "resumen.png", dpi=110)
    plt.close(figura)


def main() -> None:
    SALIDA.mkdir(exist_ok=True)
    data = load_clean_data()
    figura_objetivos(data)
    figura_distribuciones(data)
    figura_estres(data)
    figura_tiempo(data)
    importancia = figuras_modelo(data)
    figura_resumen(data, importancia)
    print(f"Gráficos guardados en {SALIDA}")


if __name__ == "__main__":
    main()
