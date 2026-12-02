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

## Diccionario de Datos

Las descripciones se interpretan a partir del nombre y los valores de cada columna. Los montos no indican moneda.

| Columna | Traducción | Qué es |
| :--- | :--- | :--- |
| `date` | Fecha | Fecha de la observación |
| `user_id` | ID de usuario | Identificador del usuario; se repite entre filas |
| `monthly_income` | Ingreso mensual | Dinero que recibe el usuario en el mes |
| `monthly_expense_total` | Gasto mensual total | Total gastado en el mes |
| `savings_rate` | Tasa de ahorro | Proporción de ahorro (0.05 a 0.40); no coincide con ahorro / ingreso |
| `budget_goal` | Meta de presupuesto | Monto objetivo; se compara con el ahorro real para saber si se cumplió la meta |
| `financial_scenario` | Escenario económico | `normal`, `inflation` (inflación) o `recession` (recesión) |
| `credit_score` | Puntaje crediticio | Calificación de crédito; más alto suele indicar menor riesgo |
| `debt_to_income_ratio` | Relación deuda/ingreso | Proporción del ingreso comprometida en deudas (0.10 a 0.60) |
| `loan_payment` | Cuota de préstamo | Monto pagado por préstamos |
| `investment_amount` | Monto invertido | Dinero destinado a inversiones |
| `subscription_services` | Servicios de suscripción | Cantidad de suscripciones (1 a 9) |
| `emergency_fund` | Fondo de emergencia | Dinero reservado para imprevistos |
| `transaction_count` | Número de transacciones | Cantidad de movimientos registrados |
| `fraud_flag` | Indicador de fraude | 1 si hay fraude marcado, 0 si no |
| `discretionary_spending` | Gasto discrecional | Gasto no indispensable |
| `essential_spending` | Gasto esencial | Gasto en necesidades básicas |
| `income_type` | Tipo de ingreso | `Salary` (sueldo), `Freelance` (independiente) o `Mixed` (mixto) |
| `rent_or_mortgage` | Arriendo o hipoteca | Pago de vivienda |
| `category` | Categoría | Categoría de gasto asociada al registro |
| `cash_flow_status` | Estado del flujo de caja | `Positive` (positivo), `Neutral` o `Negative` (negativo); no refleja ingresos menos gastos |
| `financial_advice_score` | Puntaje de asesoría financiera | Puntuación de 0 a 100; el dataset no define cómo se calcula |
| `financial_stress_level` | Nivel de estrés financiero | `Low` (bajo), `Medium` (medio) o `High` (alto) |
| `actual_savings` | Ahorro real | Ingreso menos gasto total, con mínimo 0 |
| `savings_goal_met` | Meta de ahorro cumplida | 1 si el ahorro real alcanza `budget_goal`, 0 si no |

---

## Calidad de los datos

Resultados de `notebooks/01_data_audit.ipynb`:

* Sin nulos ni filas duplicadas.
* 944 usuarios únicos, con entre 1 y 11 registros cada uno. Hay 72 repeticiones de usuario y fecha con valores distintos.
* `actual_savings` y `savings_goal_met` son coherentes con ingresos, gastos y meta.
* `monthly_expense_total`, `savings_rate` y `debt_to_income_ratio` no se pueden reconstruir a partir de las otras columnas.
* `cash_flow_status` no refleja la diferencia entre ingresos y gastos.

El dataset limpio se guarda en `data/processed/finanzas_limpio.csv`.
