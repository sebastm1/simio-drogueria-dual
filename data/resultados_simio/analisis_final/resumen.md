# Resumen del backend

Archivo: `nifedipino_flujo_fisico.csv` · α = 0.05

## Validación (escenario actual vs real)

| Indicador           |   Real |   Media_Simio |    Desv |   IC_inf |   IC_sup |   Error_pct |      t |      p | Decision         |
|:--------------------|-------:|--------------:|--------:|---------:|---------:|------------:|-------:|-------:|:-----------------|
| Pct_dias_agotado    |   45.6 |       42.83   | 12.6131 |  38.1202 |  47.5398 |        6.07 | -1.203 | 0.2388 | No se rechaza H0 |
| Nivel_servicio_P1   |   48.8 |       46.0317 | 13.3716 |  41.0387 |  51.0248 |        5.67 | -1.134 | 0.2661 | No se rechaza H0 |
| Inventario_promedio |   42   |       42.1235 | 16.1236 |  36.1028 |  48.1441 |        0.29 |  0.042 | 0.9668 | No se rechaza H0 |
| Pedidos             |    6   |        5.5    |  1.5481 |   4.9219 |   6.0781 |        8.33 | -1.769 | 0.0874 | No se rechaza H0 |

## Actual vs propuesta

| Indicador           |   Actual |   Propuesta |   Cambio_pct |   t_Welch |      p | Diferencia_significativa   |
|:--------------------|---------:|------------:|-------------:|----------:|-------:|:---------------------------|
| Pct_dias_agotado    |  42.83   |      2.7293 |       -93.63 |    17.298 | 0      | Sí                         |
| Nivel_servicio_P1   |  46.0317 |     90.7937 |        97.24 |   -17.26  | 0      | Sí                         |
| Inventario_promedio |  42.1235 |     49.3074 |        17.05 |    -2.399 | 0.0226 | Sí                         |
| Pedidos             |   5.5    |     28.7667 |       423.03 |   -32.759 | 0      | Sí                         |
| Fill_rate           |  55.6907 |     94.8723 |        70.36 |   -16.695 | 0      | Sí                         |
| Ventas_perdidas     | 346.833  |     39.6667 |       -88.56 |    15.237 | 0      | Sí                         |

## Normalidad (Shapiro-Wilk)

| Indicador           | Escenario   |   n |      W |      p |
|:--------------------|:------------|----:|-------:|-------:|
| Pct_dias_agotado    | Actual      |  30 | 0.9438 | 0.1151 |
| Pct_dias_agotado    | Propuesta   |  30 | 0.9584 | 0.2812 |
| Nivel_servicio_P1   | Actual      |  30 | 0.9775 | 0.7562 |
| Nivel_servicio_P1   | Propuesta   |  30 | 0.9432 | 0.1107 |
| Inventario_promedio | Actual      |  30 | 0.9688 | 0.5078 |
| Inventario_promedio | Propuesta   |  30 | 0.9666 | 0.4497 |
| Pedidos             | Actual      |  30 | 0.9216 | 0.0296 |
| Pedidos             | Propuesta   |  30 | 0.9638 | 0.3858 |
| Fill_rate           | Actual      |  30 | 0.9422 | 0.1042 |
| Fill_rate           | Propuesta   |  30 | 0.9378 | 0.0793 |
| Ventas_perdidas     | Actual      |  30 | 0.9669 | 0.4594 |
| Ventas_perdidas     | Propuesta   |  30 | 0.8829 | 0.0033 |