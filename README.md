<div align="center">

# finanzas-prevision-eda
**Personal Finance Tracker Dataset**

</div>

---

Análisis exploratorio y predictivo basado en el **Personal Finance Tracker Dataset**, una simulación multianual de finanzas personales con 3,000 registros de 944 usuarios.

Cada fila es una observación financiera de un usuario en una fecha, incluyendo ingresos, desglose de gastos, hábitos de ahorro, historial crediticio y nivel de estrés económico. El estudio evalúa cómo varían estos indicadores bajo tres escenarios: **normal**, **inflación** y **recesión**.

![Resumen: cumplimiento de la meta de ahorro, estrés alto por escenario y variables más influyentes](docs/img/resumen.png)

## Hallazgos del análisis exploratorio

* Solo el 9% de los registros cumple la meta de ahorro.
* Los escenarios económicos no muestran diferencias claras.
* El estrés financiero casi no se relaciona con las variables numéricas.
* El dataset es sintético y varias de sus columnas no son coherentes entre sí.

## Modelo

Una regresión logística predice si se cumplirá la meta de ahorro: *average precision* de 0.64 en prueba, frente a 0.09 de la línea base. Detecta al 86% de quienes cumplen, con 32% de precisión.

## Cómo ejecutar

1. Descargar el [dataset](https://www.kaggle.com/datasets/khushikyad001/personal-finance-tracker-dataset) en `data/raw/`.
2. Con Python 3.12 o superior, instalar las dependencias con `pip install -r requirements.txt` y el proyecto con `pip install -e .`
3. Ejecutar los notebooks en orden: el `01` genera los datos limpios que usan el `02` y el `03`.

Ver el [informe de resultados](docs/06_informe.md), las [conclusiones](docs/05_conclusiones.md) y el resto de la [documentación](docs/).