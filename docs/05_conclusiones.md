<div align="center">

# Conclusiones
**Personal Finance Tracker Dataset**

</div>

---

## Estrés financiero

No se identificaron factores numéricos que lo expliquen: ingresos, gastos, ahorro, deuda y puntaje crediticio son similares en los tres niveles de estrés. Solo se observa una diferencia por tipo de ingreso, con estrés alto en el 13% de los ingresos mixtos, el 18% de los independientes y el 21% de los sueldos.

## Escenarios económicos

La inflación y la recesión no muestran diferencias claras frente al escenario normal en ingresos, gastos, ahorro, deuda, estrés ni fraude.

## Meta de ahorro

Solo el 9% de los registros cumple la meta. Una regresión logística permite anticiparlo, usando datos que se suponen conocidos al empezar el mes:

| Métrica (prueba) | Modelo | Línea base |
| :--- | :--- | :--- |
| Average precision | 0.64 | 0.09 |
| Balanced accuracy | 0.84 | 0.50 |

El modelo detecta al 86% de quienes cumplen la meta, pero solo acierta el 32% de las veces que predice que se cumplirá. Sirve como filtro inicial, no como confirmación. Las variables que más influyen son el ingreso mensual, la meta en relación con el ingreso y el monto de la meta.

## Limitaciones

* El dataset es sintético y varias de sus columnas no son coherentes entre sí, por lo que los resultados no se pueden extrapolar a personas reales.
* Se supone que ingreso, meta, deuda y fondo de emergencia se conocen al empezar el mes.
* Los usuarios se repiten, así que las pruebas estadísticas son orientativas.
* No se ajustaron los hiperparámetros ni el umbral de decisión.
