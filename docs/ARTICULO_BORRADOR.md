# BORRADOR – Artículo de Simulación Discreta (Simio)

> Estado: **borrador v1 (backend)**. Formato: estructura oficial de la plantilla (título, autores y docente, programa, resumen ≤250 palabras, ≤5 palabras clave, introducción ≤400, planteamiento y justificación, objetivos, referente teórico, metodología, resultados, conclusiones, bibliografía APA ≥5). No pude leer la plantilla `.docx` oficial en este PC (la ruta indicada no existe en el disco); Codex maqueta.
> Configuración congelada de los resultados: commit `fb25e3e` (modelo) + `data/resultados_simio/nifedipino_flujo_fisico.csv`, Experiment1, 30 réplicas por escenario, 4.768 h, `prob_deteccion` Actual = 0,29 (fila Actual del Experiment1). Análisis: `data/resultados_simio/analisis_final/`.
> **Provisional vs definitivo**: DEFINITIVO = validación Simio vs Aliaddo de Nifedipino (4 indicadores), comparación Actual vs Propuesta y sensibilidad de demanda (+25 %/+50 %) con `nifedipino_final_6esc.csv`. PROVISIONAL = tiempos de recepción y mostrador (0 h, sin estudio de tiempos) y el supuesto de 20 s de traslado, Workers sin lógica de traslado, Hioscina y Acetaminofén (no reconfiguradas; ver tablas del artículo de dinámica de sistemas), Fill rate y ventas perdidas (sin valor real en Aliaddo).
> Figuras 2–5 generadas con `scripts/generar_figuras.py` a partir de salidas publicadas; la Figura 2 es un diagrama, no una captura.

---

**Título:** Evaluación mediante simulación de eventos discretos de una política de reposición periódica (R,S) frente a la política empírica de la Droguería El Bosque, sucursal Prado

**Autores:** Jhon Jairo Pantoja Álvarez (2355359), Jhon Sebastián Valencia Urbano (2456780), Frank Gonzalo Vallejo Narváez (2456810). **Docente acompañante:** Álvaro José Torres Penagos. Ingeniería Industrial, Seccional Palmira, Universidad del Valle.

## Resumen
La Droguería El Bosque, sucursal Prado, decide cuándo y cuánto pedir por experiencia y no con niveles definidos a partir de la demanda. Con los registros de Aliaddo (7 de enero al 31 de octubre de 2026) se identificó que las familias clase A presentan agotados frecuentes junto con inventario excesivo. Este trabajo construye en Simio un modelo de eventos discretos del proceso completo de una familia representativa, Nifedipino 30 mg 24 h: llegada de clientes con tamaño de compra empírico, revisión semanal del inventario, pedido al proveedor, recepción, registro en Aliaddo y reparto entre almacén y mostrador. Se comparan dos escenarios: el actual, que repone cuando el inventario está bajo y el faltante se detecta con una probabilidad calibrada de 0,29, y la propuesta, una política de revisión periódica (R,S) con R = 112 h (7 días) y tiempo de entrega de 32 h. En 30 réplicas de 4.768 h por escenario, el modelo actual no difiere significativamente de Aliaddo en los cuatro indicadores disponibles (p > 0,05: días agotado 42,8 % frente a 45,6 %; P1 46,0 % frente a 48,8 %; inventario promedio 42,1 frente a 42 tabletas; pedidos 5,5 frente a 6). La propuesta reduce los días agotados a 2,7 %, eleva el nivel de servicio por ciclo P1 de 46,0 % a 91,0 % y el fill rate de 55,7 % a 94,9 %, con diferencias significativas en todos los indicadores. Con demanda 25 % y 50 % mayor, la propuesta mantiene P1 de 87,7 % y 81,5 % frente a 41,2 % y 34,8 % del sistema actual. Sin embargo, no alcanza la meta de P1 = 95 %.

**Palabras clave:** simulación de eventos discretos, Simio, gestión de inventarios, política (R,S), droguería.

## 1. Introducción
Quien entra a una droguería pide un medicamento por su principio activo y concentración. Si no está, la venta se pierde o el cliente espera; en tratamientos crónicos, como los antihipertensivos, eso interrumpe el tratamiento. A la vez, cada caja detenida en el estante inmoviliza capital que podría comprar lo que sí falta (Golić Jelić et al., 2026).

La Droguería El Bosque, sucursal Prado, maneja más de dos mil referencias en el software Aliaddo. El pedido se arma cada semana con una lista hecha mirando el estante y la cantidad se decide por experiencia; el software permite mínimos y máximos por producto, pero nunca se han usado. El resultado es desabastecimiento en unos productos y exceso en otros.

En una etapa previa se modeló el problema con dinámica de sistemas en Stella. Este trabajo lo retoma con simulación de eventos discretos en Simio, que permite representar cada cliente, cada pedido y cada paso físico de la mercancía (proveedor, recepción, registro en el sistema, almacén y mostrador) como entidades que consumen tiempo y recursos (Law, 2015). Así se puede probar la política antes de implementarla, sin arriesgar el servicio ni el capital del negocio.

## 2. Planteamiento del problema y justificación
**Caracterización de la empresa y del proceso.** La Droguería El Bosque, sucursal Prado, es una droguería de venta al detal que atiende de 7:00 a 23:00 (16 horas de atención al día) y maneja más de dos mil referencias en el software Aliaddo. Ofrece medicamentos de venta con y sin fórmula; para este estudio se toman tres familias clase A (Acetaminofén 500 mg, Nifedipino 30 mg 24 h e Hioscina 10 mg). El área estudiada es la reposición y venta de medicamentos: el personal de bodega y de mostrador recibe y registra el pedido en Aliaddo (15 min por lote), traslada la mercancía al estante y atiende a los clientes. El proceso de reposición es el siguiente: cada semana se arma la lista de pedido mirando el estante, se pide al mayorista Coopidrogas, que entrega en dos días; la mercancía se verifica, se registra en Aliaddo y solo entonces queda disponible para la venta. Recursos: personal de bodega y de mostrador, estantería, el software Aliaddo y la propietaria, que decide los pedidos. **Pendiente (datos de la propietaria, no inventados):** historia y año de fundación, misión, visión, valores, número de empleados y sus funciones, y organigrama.

**Problema.** Para las familias clase A, el desajuste entre inventario y demanda genera agotados y capital inmovilizado. En Nifedipino 30 mg 24 h, Aliaddo muestra 45,6 % de los días con la familia agotada y un nivel de servicio por ciclo semanal P1 de 48,8 %, frente a una meta de 95 %. La causa raíz, hallada con árbol de problemas y cinco porqués (artículo previo, Figuras 1 y 2), es que la decisión de pedir se toma por experiencia, sin nivel mínimo ni máximo definido por la demanda.

**Pregunta.** ¿Puede la droguería, con su política actual de reposición, atender la demanda de Nifedipino? ¿Mejora una política periódica (R,S) esa cobertura?

**Delimitación.** Sucursal Prado, proceso de reposición y venta de una familia representativa (Nifedipino); las otras dos familias de la muestra (Acetaminofén e Hioscina) se reportan como tablas del estudio previo. Periodo de datos: 7 de enero–31 de octubre de 2026.

**Justificación.** La simulación convierte una decisión intuitiva en una regla medible y repetible, evaluable sin costo operativo. Beneficia a los clientes (disponibilidad) y a la propietaria (capital de trabajo). El pedido al mayorista no tiene costo por orden, por lo que pedir cada semana no genera costos adicionales.

## 3. Objetivos
**General.** Evaluar mediante simulación de eventos discretos en Simio si una política de reposición periódica (R,S) mejora la cobertura de la demanda de Nifedipino 30 mg 24 h frente a la política empírica actual de la Droguería El Bosque, sucursal Prado.

**Específicos.**
1. Caracterizar el proceso de reposición y venta y los datos de entrada (llegadas, tamaño de compra, lotes, tiempos de entrega) a partir de Aliaddo y la entrevista a la propietaria.
2. Construir y validar en Simio el modelo del sistema actual frente a los indicadores reales de Aliaddo (prueba t de diferencia de medias).
3. Simular la política (R,S) y compararla con la actual en agotados, nivel de servicio, inventario, pedidos, fill rate y ventas perdidas (t de Welch).

## 4. Referente teórico
**Simulación de eventos discretos.** El estado del sistema cambia solo en instantes en que ocurren eventos (llegada de un cliente, revisión de inventario, recepción de un pedido). Un modelo estocástico se replica varias veces con semillas independientes y se resume con medias e intervalos de confianza (Law, 2015). Simio modela con objetos (Source, Server, Sink, Worker) y procesos que se disparan por eventos.

**Validación.** Se contrasta el comportamiento del modelo con el sistema real. Con observaciones reales de un indicador, se aplica una prueba t de una muestra o de diferencia de medias (H0: media simulada = valor real; α = 0,05): si p > 0,05 no hay evidencia de diferencia y el modelo se considera válido para ese indicador (Law, 2015).

**Política (R,S).** Cada R unidades de tiempo se revisa la posición de inventario y se pide lo necesario para llevarla al nivel S, que cubre la demanda durante R + L más un inventario de seguridad, S = D̂(R+L) + k·σ·√(R+L) (Silver et al., 2017). Es adecuada cuando los pedidos se hacen en fechas fijas y conjuntas (Izar Landeta et al., 2016a); Antić et al. (2022) la evalúan en distribución farmacéutica con demanda estocástica.

**Antecedentes.** Chen et al. (2022) y Srizongkhram et al. (2021) usan simulación para fijar políticas de inventario de ítems representativos de la clase A en servicios farmacéuticos; Tavakol et al. (2023) modelan la cadena farmacéutica con dinámica de sistemas. En Colombia, el servicio farmacéutico se rige por el Decreto 780 de 2016 y la Resolución 1403 de 2007, que incluye la adquisición y el almacenamiento de medicamentos (Ministerio de Salud y Protección Social, 2016; Ministerio de la Protección Social, 2007).

## 5. Metodología
**5.1 Tipo de estudio.** Aplicado, cuantitativo, de modelación por simulación; datos retrospectivos de Aliaddo sin intervenir el sistema.

**5.2 Datos y caracterización.** Kardex, inventario y ventas de Aliaddo, agrupados por familia (principio activo + concentración + forma). La unidad base es la tableta. La demanda censurada en días agotados se corrigió con el promedio de ±30 días sin agotado. Los parámetros de Nifedipino que alimentan el modelo son:

| Parámetro | Valor | Fuente |
|---|---|---|
| Llegada de clientes | Exponencial, media 97,89 h entre clientes (unidades: horas de atención, 16 h/día) | Ajuste exponencial con 22 intervalos (K-S p = 0,5428; χ² p = 0,04151: evidencia mixta, ver Bondad de ajuste) |
| Tamaño de compra | Discreta empírica (distribución de ventas por cliente) | Aliaddo |
| Lote de pedido, escenario Actual | Discreta empírica: 30, 60, 150 y 180 tabletas (probabilidades acumuladas 0,1667; 0,3333; 0,5; 0,6667; 0,8333; 1, con lotes 30/60/30/60/150/180) | Kardex |
| Periodo de revisión R | 112 h (7 días × 16 h) | Práctica de la droguería |
| Tiempo de entrega proveedor L | 32 h (2 días × 16 h) | Coopidrogas |
| Inventario inicial | 135 tabletas | Aliaddo |
| Prob. de detectar faltante (Actual) | 0,29 | **Calibrada** (ver 5.4); el estudio previo estimó 0,16 con otras unidades |
| Umbral de reposición (Actual) | 0 | Kardex |
| Nivel S (Propuesta) / unidad de compra | 60 tabletas / 15 | Estudio previo, pronóstico SES α = 0,258 |
| Registro del lote en Aliaddo | 15 min por lote (constante) | Encuesta al personal |
| Traslado/almacenamiento (`almacen`) | 20 s (**supuesto**: tiempo de ida del cursograma) | Cursograma analítico; confirmar |
| Recepción/verificación y atención en mostrador | 0 h (**provisional**) | Pendiente de estudio de tiempos |

*Bondad de ajuste.* Los 22 intervalos entre llegadas de Nifedipino (hoja `IAT Nifedipino`, B4:B25 de `Bondad_ajuste_Simio.xlsx`, en horas) se ajustaron con Python (SciPy 1.17.1) a una exponencial por máxima verosimilitud con localización 0; la media estimada es 97,89254 h. La prueba de Kolmogorov-Smirnov paramétrica (9.999 réplicas con reajuste en cada una, semilla 20261209) dio D = 0,13939 y p = 0,5428: no se rechaza el ajuste. La prueba chi-cuadrado asintótica con cuatro clases equiprobables (frecuencias observadas 6, 2, 10 y 4; 2 grados de libertad) dio χ² = 6,36364 y p = 0,04151: se rechaza al nivel de 5 %. La evidencia es por tanto mixta y la muestra es pequeña (n = 22; cuatro clases dejan frecuencias esperadas de 5,5), por lo que ninguna de las dos pruebas es concluyente. Se conserva la exponencial como modelo de trabajo, con esta limitación declarada. Las réplicas las ejecutó Simio. **Pendiente:** el extracto original de Aliaddo para repetir el ajuste sobre el kardex completo y el tiempo exacto de recepción/verificación de pedidos. Del tiempo de atención en mostrador se verificaron en Excel 20 lecturas (`ORIGINAL!C15:V15` de `Proyeto_final..xlsx`, sin cálculos; archivo `entregables/Datos_brutos_Drogueria.xlsx`, con unidades mixtas min y s; la observación 5 registra 1 s tal como consta en la fuente y debe confirmarse antes de parametrizar el mostrador); aún no se ajusta una distribución ni se incorpora al modelo, que mantiene 0 h (provisional). El registro en Aliaddo conserva la constante de 15 min de la encuesta.

**5.3 Modelo en Simio.** Un modelo (`nifedipino`) con el flujo completo (Figura 1):
![Figura 1. Facility del modelo nifedipino en Simio (vista 3D).](frontend/capturas/Figura_1_Facility_Nifedipino.png)
- *Flujo de clientes:* `clientes` (Source) → `mostrador` (Server) → `salida` (Sink). Al salir, la venta es `min(inventario, tamaño)`; lo demás es venta perdida; el inventario baja.
- *Flujo de reposición:* el proceso `revision`, disparado por un evento cada 112 h, decide el pedido. En el escenario Actual pide solo si `inventario ≤ umbral` y un número aleatorio es menor que la probabilidad de detección, con lote empírico; en el escenario Propuesta pide siempre la cantidad que lleva la posición de inventario a S. El pedido crea una entidad que recorre `proveedor` (32 h) → `recepcion` → `registro_aliaddo` → `almacen`/`mostrador` (Figura 2). El inventario aumenta cuando el lote se registra en Aliaddo (After Processing de `registro_aliaddo`), porque solo desde ese momento la mercancía puede venderse.
- *Personal:* dos Workers (`worker_bodega`, `worker_mostrador`) para el traslado almacén→mostrador y mostrador→cliente; **en esta versión están conectados pero sin lógica de traslado**.
- Límites de Simio SPE: ≤30 objetos y ≤45 pasos por modelo.

![Figura 2. Diagrama del proceso `revision` (elaboración propia a partir del contrato del modelo; no es una captura de Simio).](docs/figuras/Figura_2_proceso_revision.png)

**5.4 Validación y calibración.** Una réplica dura 4.768 h (298 días × 16 h). Se hicieron 30 réplicas por escenario. Para validar el escenario Actual se compara la media de cada indicador con el valor real de Aliaddo mediante prueba t de una muestra (H0: μ = real; α = 0,05). El único parámetro calibrado fue la probabilidad de detección del faltante (0,16 → 0,29), elegido para reproducir el porcentaje de días agotado y el inventario promedio; los demás indicadores (P1, pedidos) no se usaron para calibrar.

**5.5 Escenarios y comparación.** Actual (`escenario` = 0) y Propuesta (`escenario` = 1). Se comparan con t de Welch (varianzas desiguales) en seis indicadores: % días agotado, P1 (porcentaje de semanas sin agotado), inventario promedio, pedidos, fill rate y ventas perdidas. Se verificó normalidad con Shapiro-Wilk.

## 6. Resultados
**6.1 Validación del modelo actual (DEFINITIVO).** Media de 30 réplicas frente al valor real de Aliaddo:

| Indicador | Real | Simio (media) | IC 95 % | Error % | t | p | Decisión |
|---|---|---|---|---|---|---|---|
| % días agotado | 45,6 | 42,83 | 38,12–47,54 | 6,07 | −1,203 | 0,239 | No se rechaza H0 |
| P1 (%) | 48,8 | 46,03 | 41,04–51,02 | 5,67 | −1,134 | 0,266 | No se rechaza H0 |
| Inventario promedio (tab) | 42 | 42,10 | 36,08–48,12 | 0,23 | 0,033 | 0,974 | No se rechaza H0 |
| Pedidos | 6 | 5,50 | 4,92–6,08 | 8,33 | −1,769 | 0,087 | No se rechaza H0 |

Los cuatro indicadores reales caen dentro del intervalo de confianza del modelo, por lo que no hay evidencia de diferencia entre el sistema simulado y el real. El modelo es válido para comparar políticas. Fill rate y ventas perdidas no se validan porque Aliaddo no los registra. El inventario promedio por réplica se muestra en la Figura 3; el modelo no exportó una serie temporal de inventario, por lo que se presenta la métrica `InventarioProm` de cada réplica.

![Figura 3. Inventario promedio por réplica (tabletas), escenario Actual, 30 réplicas (`InventarioProm`, `nifedipino_final_6esc.csv`); la línea punteada es el valor real de Aliaddo (42) y la continua la media simulada (42,1).](docs/figuras/Figura_3_inventario_actual_replicas.png)

**6.2 Comparación Actual vs Propuesta (DEFINITIVO).**

| Indicador | Actual | Propuesta | Cambio % | t Welch | p |
|---|---|---|---|---|---|
| % días agotado | 42,83 | 2,66 | −93,8 | 17,34 | <0,001 |
| P1 (%) | 46,03 | 90,95 | +97,6 | −17,38 | <0,001 |
| Inventario promedio (tab) | 42,10 | 49,42 | +17,4 | −2,44 | 0,020 |
| Pedidos por corrida | 5,50 | 28,93 | +426 | −32,90 | <0,001 |
| Fill rate (%) | 55,69 | 94,87 | +70,4 | −16,64 | <0,001 |
| Ventas perdidas (tab) | 346,8 | 39,7 | −88,6 | 15,20 | <0,001 |

![Figura 4. P1 y porcentaje de días agotado, Actual vs Propuesta (media de 30 réplicas; datos: `analisis_final_v2/comparacion.csv`).](docs/figuras/Figura_4_P1_y_agotado.png)

![Figura 5. Inventario promedio, Actual (42,1) vs Propuesta (49,4), media ± desviación estándar de 30 réplicas (`InventarioProm`).](docs/figuras/Figura_5_inventario_promedio.png)

La política (R,S) casi elimina los agotados y reduce 89 % las ventas perdidas, con un aumento moderado del inventario promedio (+7 tabletas). Los pedidos pasan de 5,5 a 28,8 por periodo; no generan costo adicional porque el pedido semanal a Coopidrogas no cobra por orden. El P1 de la propuesta (91,0 %) **no alcanza la meta de 95 %**: con L = 32 h y R = 112 h el nivel S = 60 tabletas deja un 9 % de semanas con agotado. Alcanzar la meta exige subir S o bajar L; es un análisis de sensibilidad pendiente (no se hizo para no extender las corridas sin necesidad).

**6.3 Sensibilidad a un aumento de la demanda (DEFINITIVO).** Se repitió el experimento con llegadas de clientes 25 % y 50 % más frecuentes (propiedad `factordemanda` = 1,25 y 1,5), 30 réplicas por escenario, sin cambiar la política ni sus parámetros.

| Demanda | Indicador | Actual | Propuesta | p (Welch) |
|---|---|---|---|---|
| x1 | P1 (%) | 46,0 | 91,0 | <0,001 |
| x1,25 | P1 (%) | 41,2 | 87,7 | <0,001 |
| x1,5 | P1 (%) | 34,8 | 81,5 | <0,001 |
| x1 | % días agotado | 42,8 | 2,7 | <0,001 |
| x1,25 | % días agotado | 46,2 | 3,9 | <0,001 |
| x1,5 | % días agotado | 50,9 | 6,2 | <0,001 |
| x1 | Fill rate (%) | 55,7 | 94,9 | <0,001 |
| x1,25 | Fill rate (%) | 51,6 | 93,6 | <0,001 |
| x1,5 | Fill rate (%) | 47,2 | 91,3 | <0,001 |
| x1 | Ventas perdidas (tab) | 346,8 | 39,7 | <0,001 |
| x1,25 | Ventas perdidas (tab) | 466,8 | 60,7 | <0,001 |
| x1,5 | Ventas perdidas (tab) | 613,5 | 100,2 | <0,001 |

La política actual se deteriora rápidamente con más demanda (P1 baja 11 puntos con +50 %) y pierde 77 % más ventas; la propuesta se degrada menos (P1 baja 9 puntos) pero con S = 60 tabletas fija pierde cobertura. La conclusión de que (R,S) supera a la política actual se mantiene en los tres niveles; para sostener P1 con demanda creciente habría que recalcular S. Detalle: `data/resultados_simio/analisis_6esc/`.

**6.4 Otras familias.** Acetaminofén 500 mg e Hioscina 10 mg se reportan con los resultados del estudio previo (dinámica de sistemas, Stella): la propuesta redujo 78 % el inventario de Acetaminofén sin deteriorar el servicio y bajó los días agotados de Hioscina de 11,0 % a 1,9 %. **No se reconfiguraron en Simio** por el límite de 45 pasos y 30 objetos de la edición personal.

## 7. Conclusiones
1. El modelo de eventos discretos de Nifedipino reproduce la política actual: los cuatro indicadores de Aliaddo no difieren significativamente del modelo (p entre 0,087 y 0,974). La droguería, con su política actual, atiende solo cerca de la mitad de los ciclos semanales sin agotado (P1 ≈ 46 %) y un fill rate de 56 %.
2. La política (R,S) con R = 7 días mejora de forma significativa todos los indicadores: días agotados −94 %, ventas perdidas −89 %, P1 de 46 % a 91 %, a cambio de pedidos más frecuentes y +17 % de inventario.
3. La propuesta no cumple la meta de P1 = 95 % (91,0 %); con demanda +25 % y +50 % cae a 87,7 % y 81,5 %, aunque sigue siendo muy superior a la política actual (41,2 % y 34,8 %). Falta ajustar S (o reducir el tiempo de entrega).
4. Limitaciones: el registro en Aliaddo (15 min) viene de una encuesta y el traslado (20 s) es un supuesto del cursograma; recepción y atención en mostrador siguen en 0 h (aún sin tiempo exacto de recepción ni ajuste de las 20 lecturas de atención); Workers sin lógica de traslado; una sola familia en Simio; probabilidad de detección calibrada con un único dato real; Fill rate y ventas perdidas sin referencia real.
5. Trabajo futuro: estudio de tiempos en mostrador (colas en hora pico), uso de los Workers en el traslado, sensibilidad de S y replicar el modelo en las otras dos familias.

## Bibliografía (APA)

Elaboración propia con asistencia de ChatGPT (OpenAI) y Claude (Anthropic).
Agudelo Serna, D. A., y López Rivera, J. A. (2018). Dinámica de sistemas en la gestión de inventarios. *Ingenierías USBMed, 9*(1), 75–85. https://doi.org/10.21500/20275846.3305

Antić, S., Djordjevic Milutinović, L., y Lisec, A. (2022). Dynamic discrete inventory control model with deterministic and stochastic demand in pharmaceutical distribution. *Applied Sciences, 12*(3), 1536. https://doi.org/10.3390/app12031536

Chen, C.-N., Lai, C.-H., Lu, G.-W., Huang, C.-C., Wu, L.-J., Lin, H.-C., y Chen, P.-S. (2022). Applying simulation optimization to minimize drug inventory costs: A study of a case outpatient pharmacy. *Healthcare, 10*(3), 556. https://doi.org/10.3390/healthcare10030556

Golić Jelić, A., Topić Vučenović, V., Vučenović, S., Marković-Peković, V., Kurdi, A., Godman, B., Meyer, J. C., y Škrbić, R. (2026). Balancing public health needs and economic sustainability: A dual-matrix model for community pharmacy inventory management. *Exploratory Research in Clinical and Social Pharmacy, 22*, 100727. https://doi.org/10.1016/j.rcsop.2026.100727

Izar Landeta, J. M., Ynzunza Cortés, C. B., Castillo Ramírez, A., y Hernández Molinar, R. (2016a). Estudio comparativo del impacto de la variabilidad en el costo total del inventario. *Contaduría y Administración, 61*(3), 499–513. https://doi.org/10.1016/j.cya.2015.11.008

Law, A. M. (2015). *Simulation modeling and analysis* (5.ª ed.). McGraw-Hill.

Ministerio de la Protección Social. (2007). *Resolución 1403 de 2007, por la cual se determina el Modelo de Gestión del Servicio Farmacéutico*. Diario Oficial.

Ministerio de Salud y Protección Social. (2016). *Decreto 780 de 2016, por medio del cual se expide el Decreto Único Reglamentario del Sector Salud y Protección Social*. Diario Oficial.

Silver, E. A., Pyke, D. F., y Thomas, D. J. (2017). *Inventory and production management in supply chains* (4.ª ed.). CRC Press.

Srizongkhram, S., Chiadamrong, N., y Shirahada, K. (2021). Optimal medical inventory policies for medical storage: A case study of a medium-sized hospital in Thailand. *Science & Technology Asia, 26*(1), 107–126.

Tavakol, P., Nahavandi, B., y Homayounfar, M. (2023). A dynamics approach for modeling inventory fluctuations of the pharmaceutical supply chain in COVID 19 pandemic. *Journal of Optimization in Industrial Engineering, 16*(1), 105–118. https://doi.org/10.22094/JOIE.2023.1966193.1981

---
## Para Codex: dónde van las figuras
- Figura 1 (5.3): Facility final de `nifedipino` (vista 2D/3D).
- Figura 2 (5.3): proceso `revision` (Processes).
- Figura 3 (6.1): Status Plot de inventario, escenario Actual.
- Figura 4 (6.2): barras de P1 y % agotado Actual vs Propuesta (datos en `analisis_final/comparacion.csv`).
- Figura 5 (6.2): inventario en el tiempo Actual vs Propuesta.
Datos por réplica: `data/resultados_simio/nifedipino_flujo_fisico.csv`.
