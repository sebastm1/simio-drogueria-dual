# Resumen del backend

Archivo: `nifedipino_final_6esc.csv` · α = 0.05

## Validación (escenario actual vs real)

| Indicador           |   Real |   Media_Simio |    Desv |   IC_inf |   IC_sup |   Error_pct |      t |      p | Decision         |
|:--------------------|-------:|--------------:|--------:|---------:|---------:|------------:|-------:|-------:|:-----------------|
| Pct_dias_agotado    |   45.6 |       42.83   | 12.6131 |  38.1202 |  47.5398 |        6.07 | -1.203 | 0.2388 | No se rechaza H0 |
| Nivel_servicio_P1   |   48.8 |       46.0317 | 13.3716 |  41.0387 |  51.0248 |        5.67 | -1.134 | 0.2661 | No se rechaza H0 |
| Inventario_promedio |   42   |       42.0984 | 16.1201 |  36.079  |  48.1177 |        0.23 |  0.033 | 0.9736 | No se rechaza H0 |
| Pedidos             |    6   |        5.5    |  1.5481 |   4.9219 |   6.0781 |        8.33 | -1.769 | 0.0874 | No se rechaza H0 |

## Actual vs propuesta

| Indicador           |   Actual |   Propuesta |   Cambio_pct |   t_Welch |      p | Diferencia_significativa   |
|:--------------------|---------:|------------:|-------------:|----------:|-------:|:---------------------------|
| Pct_dias_agotado    |  42.83   |      2.6622 |       -93.78 |    17.335 | 0      | Sí                         |
| Nivel_servicio_P1   |  46.0317 |     90.9524 |        97.59 |   -17.378 | 0      | Sí                         |
| Inventario_promedio |  42.0984 |     49.417  |        17.38 |    -2.444 | 0.0204 | Sí                         |
| Pedidos             |   5.5    |     28.9333 |       426.06 |   -32.9   | 0      | Sí                         |
| Fill_rate           |  55.6907 |     94.8709 |        70.35 |   -16.637 | 0      | Sí                         |
| Ventas_perdidas     | 346.833  |     39.6667 |       -88.56 |    15.201 | 0      | Sí                         |

## Normalidad (Shapiro-Wilk)

| Indicador           | Escenario    |   n |      W |      p |
|:--------------------|:-------------|----:|-------:|-------:|
| Pct_dias_agotado    | Actual       |  30 | 0.9438 | 0.1151 |
| Pct_dias_agotado    | Actual_25    |  30 | 0.9829 | 0.8972 |
| Pct_dias_agotado    | Actual_50    |  30 | 0.9897 | 0.9897 |
| Pct_dias_agotado    | Propuesta    |  30 | 0.9545 | 0.2224 |
| Pct_dias_agotado    | Propuesta_25 |  30 | 0.9458 | 0.1304 |
| Pct_dias_agotado    | Propuesta_50 |  30 | 0.9326 | 0.0578 |
| Nivel_servicio_P1   | Actual       |  30 | 0.9775 | 0.7562 |
| Nivel_servicio_P1   | Actual_25    |  30 | 0.9824 | 0.8863 |
| Nivel_servicio_P1   | Actual_50    |  30 | 0.9771 | 0.7438 |
| Nivel_servicio_P1   | Propuesta    |  30 | 0.9368 | 0.0746 |
| Nivel_servicio_P1   | Propuesta_25 |  30 | 0.9421 | 0.1035 |
| Nivel_servicio_P1   | Propuesta_50 |  30 | 0.9268 | 0.0404 |
| Inventario_promedio | Actual       |  30 | 0.9688 | 0.5082 |
| Inventario_promedio | Actual_25    |  30 | 0.9872 | 0.9689 |
| Inventario_promedio | Actual_50    |  30 | 0.9681 | 0.4891 |
| Inventario_promedio | Propuesta    |  30 | 0.9584 | 0.2818 |
| Inventario_promedio | Propuesta_25 |  30 | 0.9623 | 0.3532 |
| Inventario_promedio | Propuesta_50 |  30 | 0.9708 | 0.5618 |
| Pedidos             | Actual       |  30 | 0.9216 | 0.0296 |
| Pedidos             | Actual_25    |  30 | 0.9036 | 0.0103 |
| Pedidos             | Actual_50    |  30 | 0.8956 | 0.0066 |
| Pedidos             | Propuesta    |  30 | 0.9619 | 0.3466 |
| Pedidos             | Propuesta_25 |  30 | 0.9478 | 0.1472 |
| Pedidos             | Propuesta_50 |  30 | 0.94   | 0.091  |
| Fill_rate           | Actual       |  30 | 0.9422 | 0.1042 |
| Fill_rate           | Actual_25    |  30 | 0.9782 | 0.776  |
| Fill_rate           | Actual_50    |  30 | 0.9887 | 0.9828 |
| Fill_rate           | Propuesta    |  30 | 0.9242 | 0.0345 |
| Fill_rate           | Propuesta_25 |  30 | 0.9441 | 0.1176 |
| Fill_rate           | Propuesta_50 |  30 | 0.9562 | 0.2476 |
| Ventas_perdidas     | Actual       |  30 | 0.9669 | 0.4594 |
| Ventas_perdidas     | Actual_25    |  30 | 0.9468 | 0.1389 |
| Ventas_perdidas     | Actual_50    |  30 | 0.9749 | 0.6792 |
| Ventas_perdidas     | Propuesta    |  30 | 0.8688 | 0.0016 |
| Ventas_perdidas     | Propuesta_25 |  30 | 0.9113 | 0.0161 |
| Ventas_perdidas     | Propuesta_50 |  30 | 0.9022 | 0.0095 |