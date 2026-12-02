<div align="center">

# Informe de resultados
**Personal Finance Tracker Dataset**

</div>

---

## 1. Resumen

Se analizaron 3,000 registros mensuales de 944 usuarios para estudiar el estrés financiero y anticipar el cumplimiento de metas de ahorro.

* Solo el **9%** de los registros cumple la meta de ahorro.
* Los **escenarios económicos** no muestran diferencias claras.
* No se identificaron factores numéricos que expliquen el **estrés financiero**.
* Una regresión logística anticipa la meta bastante mejor que la línea base (*average precision* 0.64 frente a 0.09).

Los datos son **sintéticos**: ningún resultado describe a personas reales.

## 2. Datos

El [dataset](02_datos.md) tiene 25 columnas sobre ingresos, gastos, ahorro, deuda y estrés, entre enero de 2019 y noviembre de 2023, con 60 fechas separadas por 30 días.

### Calidad

* Sin valores nulos ni filas duplicadas. No se encontraron montos negativos ni categorías mal escritas.
* Cada usuario tiene entre 1 y 11 registros (mediana 3). El 13.5% tiene solo uno.
* Hay 72 repeticiones de usuario y fecha con valores distintos.
* Solo el 34% de los usuarios con varios registros mantiene el mismo tipo de ingreso.

### Coherencia entre columnas

| Relación esperada | Registros que la cumplen |
| :--- | :--- |
| Ahorro real = ingreso − gasto (mínimo 0) | 100% |
| Meta cumplida = ahorro ≥ meta | 100% |
| Deuda/ingreso = cuota / ingreso | 2.8% |
| Tasa de ahorro = ahorro / ingreso | 2.7% |
| Gasto total = esencial + discrecional | 0% |

Además, `cash_flow_status` no refleja la diferencia entre ingresos y gastos. No se eliminó ni recalculó ningún valor: las inconsistencias quedan documentadas.

## 3. Análisis exploratorio

### Distribuciones

![Distribución de ingreso, gasto y ahorro](img/distribuciones.png)

El ingreso y el gasto son casi simétricos. El ahorro tiene una cola hacia la derecha y 651 registros (22%) en cero.

### Variables objetivo

![Balance del estrés y de la meta de ahorro](img/objetivos.png)

El estrés es bajo en el 51% de los registros, medio en el 30% y alto en el 20%. La meta de ahorro está muy desbalanceada, con solo un 9% de cumplimiento.

### Correlaciones

Las únicas correlaciones fuertes provienen de fórmulas: el ahorro con el ingreso (0.74) y con el gasto (−0.60), y la meta cumplida con el ahorro (0.61). El resto de las variables casi no se relaciona entre sí.

### Estrés financiero

![Estrés por tipo de ingreso y escenario](img/estres.png)

El estrés alto cambia según el tipo de ingreso: 13% en ingresos mixtos, 18% en independientes y 21% en sueldos (p = 0.008). Entre escenarios no hay diferencias claras (p = 0.564).

### Escenarios económicos

| Indicador (promedio) | Normal | Inflación | Recesión |
| :--- | :--- | :--- | :--- |
| Registros | 1,739 | 648 | 613 |
| Ingreso | 4,025 | 4,010 | 3,940 |
| Gasto | 3,003 | 3,021 | 3,026 |
| Ahorro | 1,176 | 1,140 | 1,117 |
| Deuda / ingreso | 0.351 | 0.354 | 0.346 |
| Estrés alto | 19.5% | 19.6% | 20.7% |
| Meta cumplida | 9.6% | 9.7% | 7.7% |
| Fraude | 2.4% | 2.3% | 2.4% |

Algunas diferencias van en la dirección esperada, como un menor ahorro en recesión, pero son pequeñas y compatibles con el azar.

### Evolución en el tiempo

![Estrés alto por trimestre](img/tiempo.png)

El estrés alto sube en la primera mitad de 2021 y a inicios de 2022, y luego vuelve a rondar el 20%. Ingreso, gasto y ahorro se mantienen estables.

## 4. Modelo predictivo

### Planteamiento

Se predice si se cumplirá la meta usando solo datos que se suponen conocidos al empezar el mes: ingreso, meta, puntaje crediticio, deuda, cuota, fondo de emergencia, tipo de ingreso y escenario. Se añadieron dos métricas: meta / ingreso y fondo / ingreso.

Se excluyeron el ahorro y los gastos del mes porque revelan la respuesta (*data leakage*). Los datos se separaron en 2,399 registros de entrenamiento y 601 de prueba, sin usuarios compartidos.

### Comparación (validación cruzada)

| Modelo | Average precision | Balanced accuracy | Recall | Precision |
| :--- | :--- | :--- | :--- | :--- |
| Línea base | 0.09 | 0.50 | 0.00 | 0.00 |
| **Regresión logística** | **0.65** | **0.85** | **0.85** | **0.36** |
| Bosque aleatorio | 0.62 | 0.83 | 0.81 | 0.36 |

### Resultado en prueba

La regresión logística obtiene *average precision* 0.64 y *balanced accuracy* 0.83.

![Matriz de confusión](img/matriz_confusion.png)

* Detecta 48 de las 56 metas cumplidas (86%).
* Marca además 102 casos que no cumplen, por lo que solo acierta el 32% de las veces que predice cumplimiento.
* Su *accuracy* (82%) es menor que la de responder siempre "no" (91%), razón por la que no se usa como criterio.

### Variables que más influyen

![Importancia de las variables](img/importancia.png)

El ingreso mensual domina, seguido de la meta en relación con el ingreso y del monto de la meta. El resto casi no aporta.

## 5. Conclusiones

1. La meta de ahorro se puede anticipar en parte. El modelo sirve como filtro inicial, no como confirmación.
2. Con estos datos no es posible explicar el estrés financiero a partir de las variables numéricas.
3. Los escenarios de inflación y recesión no se comportan de forma claramente distinta al normal.

## 6. Limitaciones

* El dataset es sintético y varias columnas no son coherentes entre sí.
* Se supone que ingreso, meta, deuda y fondo de emergencia se conocen al empezar el mes. Si el ingreso no se conociera, el resultado se debilitaría mucho.
* Los usuarios se repiten, así que las pruebas estadísticas son orientativas.
* No se ajustaron los hiperparámetros ni el umbral de decisión.

## 7. Cómo reproducirlo

Instalar según el [README](../README.md), ejecutar los notebooks en orden y generar los gráficos de este informe con:

```bash
python -m src.figuras
```
