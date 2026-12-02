<div align="center">

# Conjunto de Datos
**Personal Finance Tracker Dataset**

</div>

---

## Fuente y Descripción

* **Origen:** [Personal Finance Tracker Dataset (Kaggle)](https://www.kaggle.com/datasets/khushikyad001/personal-finance-tracker-dataset)
* **Naturaleza de los datos:** Sintético. Generado programáticamente en Python mediante distribuciones aleatorias para simular comportamientos financieros realistas bajo distintos escenarios económicos.
  > **Nota de privacidad:** No se utilizaron datos reales de usuarios, entidades bancarias ni transacciones reales en la creación de este dataset.
* **Formato:** `.csv`
* **Dimensiones:** 3,000 registros × 25 columnas

---

## Estructura de Variables (25 Columnas)

| Categoría | Columnas |
| :--- | :--- |
| **Identificación y Tiempo** | `date`, `user_id` |
| **Ingresos y Flujo de Caja** | `monthly_income`, `income_type`, `monthly_expense_total`, `cash_flow_status` |
| **Desglose de Gastos** | `essential_spending`, `discretionary_spending`, `rent_or_mortgage`, `subscription_services`, `category`, `transaction_count` |
| **Ahorro e Inversión** | `budget_goal`, `actual_savings`, `savings_rate`, `savings_goal_met`, `emergency_fund`, `investment_amount` |
| **Deuda, Riesgo y Salud** | `credit_score`, `debt_to_income_ratio`, `loan_payment`, `fraud_flag`, `financial_scenario`, `financial_advice_score`, `financial_stress_level` |

---

## Calidad de los datos

Resultados de `notebooks/01_data_audit.ipynb`:

* Sin nulos ni filas duplicadas.
* 944 usuarios únicos, con entre 1 y 11 registros cada uno. Hay 72 repeticiones de usuario y fecha con valores distintos.
* `actual_savings` y `savings_goal_met` son coherentes con ingresos, gastos y meta.
* `monthly_expense_total`, `savings_rate` y `debt_to_income_ratio` no se pueden reconstruir a partir de las otras columnas.
* `cash_flow_status` no refleja la diferencia entre ingresos y gastos.

El dataset limpio se guarda en `data/processed/finanzas_limpio.csv`.
