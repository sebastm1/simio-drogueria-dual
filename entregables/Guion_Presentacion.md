# Guion de sustentación (≈15 minutos)

Configuración de resultados: commit del modelo + `data/resultados_simio/nifedipino_final_6esc.csv` (30 réplicas por escenario). Ambos integrantes deben poder explicar toda la metodología; el reparto es sugerido.

## 1. Portada (Integrante A, 0.5 min)


**Qué decir:** Presentación general: quiénes somos, qué empresa, qué pregunta. Una frase: comparamos por simulación cómo pide hoy la droguería frente a una política periódica (R,S).

## 2. El problema: agotados y capital quieto (Integrante A, 1.5 min)

- Pedidos por experiencia: lista semanal mirando el estante; sin mínimos ni máximos (Aliaddo los permite, nunca se usaron)
- Nifedipino 30 mg 24 h (antihipertensivo, uso crónico): 45,6 % de los días agotado; P1 = 48,8 % frente a meta de 95 %
- Causa raíz (árbol de problemas y 5 porqués): la decisión de pedir no depende de la demanda
- Pregunta: ¿cubre la política actual la demanda? ¿mejora una política (R,S)?

**Qué decir:** Contar el problema con datos de Aliaddo (7 ene–31 oct 2026). Explicar P1 = porcentaje de semanas sin ningún día agotado. Explicar por qué Nifedipino: es la familia clase A con más agotados. Las otras dos familias (Acetaminofén, Hioscina) están en tablas del artículo.

## 3. Objetivos (Integrante A, 1 min)

- General: evaluar en Simio si una política (R,S) mejora la cobertura de la demanda frente a la política empírica actual
- 1) Caracterizar el proceso y los datos de entrada
- 2) Construir y validar el modelo actual contra Aliaddo (diferencia de medias)
- 3) Simular (R,S), compararla con la actual y probar con +25 % y +50 % de demanda

**Qué decir:** Leer los tres objetivos específicos como la hoja de ruta de la presentación: datos, modelo y validación, comparación y sensibilidad.

## 4. Datos y caracterización (Integrante B, 1.5 min)

- Aliaddo: kardex, inventario y ventas, agrupados por familia (principio activo + concentración + forma)
- Llegadas de clientes: exponencial, media 97,89 h (22 intervalos; K-S p = 0,543, χ² p = 0,042: evidencia mixta)
- Tamaño de compra y lote de pedido: distribuciones empíricas del kardex (lotes 30–180 tabletas)
- Revisión R = 112 h (7 días); entrega proveedor L = 32 h (2 días)
- Registro en Aliaddo: 15 min/lote (encuesta); traslado 20 s (supuesto del cursograma)

**Qué decir:** Mostrar que no se inventó nada: cada parámetro sale de Aliaddo, de la entrevista o de la encuesta. Aclarar los dos que son supuestos: traslado de 20 s (cursograma) y recepción/mostrador en 0 por falta de estudio de tiempos. Bondad de ajuste (SciPy 1.17.1, MLE, n = 22): K-S paramétrico con 9.999 réplicas, D = 0,139, p = 0,5428, no rechaza; chi-cuadrado con 4 clases equiprobables (6, 2, 10, 4; 2 gl), χ² = 6,364, p = 0,0415, rechaza al 5 %. Decir con franqueza que la evidencia es mixta y la muestra pequeña; se conserva la exponencial. Falta el extracto original de Aliaddo y el tiempo exacto de recepción; hay 20 lecturas de atención verificadas (entregables/Datos_brutos_Drogueria.xlsx; una de 1 s por confirmar), aún no incorporadas al modelo.

## 5. El modelo en Simio: del pedido a la venta (Integrante B, 1.5 min)


**Qué decir:** Mostrar la Figura 1 (Facility de nifedipino). Recorrer: clientes → mostrador → salida (venta); y el flujo de reposición: revisión semanal → proveedor (32 h) → recepción → registro en Aliaddo (15 min, aquí sube el inventario) → almacén/mostrador. Dos Workers para el traslado (aún sin lógica). Límites de Simio SPE: 30 objetos y 45 pasos, por eso una familia.

## 6. Dos políticas de reposición (Integrante A, 1.5 min)

- Actual (escenario 0): si inventario ≤ umbral y el faltante se detecta (probabilidad 0,29 calibrada), pide un lote empírico
- Propuesta (escenario 1): cada R = 112 h pide lo necesario para llevar la posición de inventario a S = 60 tabletas (unidad de compra 15)
- Misma demanda, mismo proveedor, mismas condiciones iniciales: solo cambia la regla de decisión
- 30 réplicas por escenario, 4.768 h (298 días × 16 h)

**Qué decir:** Explicar la diferencia de regla. La probabilidad 0,29 fue el único parámetro calibrado (para reproducir % días agotado e inventario); P1 y pedidos NO se usaron para calibrar y por eso son una validación real. S sale del pronóstico SES α = 0,258 del artículo previo.

## 7. Validación: el modelo actual reproduce a Aliaddo (Integrante B, 1.5 min)


**Qué decir:** Prueba t de una muestra, H0: media simulada = valor real, α = 0,05. Los cuatro indicadores dan p > 0,05: no hay evidencia de diferencia. Concluimos que el modelo es válido para comparar políticas. Fill rate y ventas perdidas no se validan porque Aliaddo no los registra.

## 8. Actual vs Propuesta (demanda actual) (Integrante A, 1.5 min)


**Qué decir:** Comparación con t de Welch: todas las diferencias son significativas. Días agotados de 42,8 % a 2,7 %; P1 de 46 % a 91 %; fill rate de 56 % a 95 %; ventas perdidas −89 %. Costo: 29 pedidos en lugar de 5,5 (sin costo por orden con el mayorista) y +17 % de inventario promedio. Honestidad: P1 = 91 % no llega a la meta de 95 %.

## 9. ¿Y si la demanda sube 25 % o 50 %? (Integrante B, 1.5 min)


**Qué decir:** Aumentamos la frecuencia de llegadas (factordemanda 1,25 y 1,5) sin cambiar la política. La actual se hunde: P1 de 46 a 35 % y ventas perdidas +77 %. La propuesta se degrada menos (91 → 82 %) y sigue siendo muy superior; para sostener 95 % con más demanda habría que recalcular S. Esto responde a la pregunta del docente sobre robustez.

## 10. Decisión (Integrante A, 1.5 min)

- Con su política actual la droguería cubre solo ~46 % de los ciclos semanales sin agotado y atiende 56 % de la demanda
- La política (R,S) con R = 7 días mejora todos los indicadores de forma significativa, también con +25 % y +50 % de demanda
- Recomendación: adoptar revisión semanal con nivel S por familia (configurar mínimos/máximos en Aliaddo)
- Pendiente: ajustar S para llegar a P1 = 95 %

**Qué decir:** Responder la pregunta del trabajo: no, la política actual no suple la demanda de Nifedipino; la propuesta sí lo hace mucho mejor, aunque con S = 60 no llega todavía al 95 %. Recomendación práctica: usar Aliaddo para fijar niveles.

## 11. Limitaciones y trabajo futuro (Integrante B, 1 min)

- Ajuste de llegadas con evidencia mixta (n = 22); recepción y mostrador en 0 h (falta tiempo exacto de recepción; 20 lecturas de atención sin incorporar); traslado 20 s es un supuesto
- Workers conectados pero sin lógica de traslado; una sola familia en Simio (límite de 45 pasos / 30 objetos)
- Probabilidad de detección calibrada con un solo dato real; Fill rate y ventas perdidas sin valor real
- Futuro: estudio de tiempos y colas en hora pico, sensibilidad de S, Acetaminofén e Hioscina en Simio

**Qué decir:** Ser transparentes: qué es dato, qué es supuesto y qué falta. Los resultados son válidos para comparar políticas con los indicadores disponibles.

## 12. Referencias (APA) (Ambos, 0.5 min)

- Law, A. M. (2015). Simulation modeling and analysis (5.ª ed.). McGraw-Hill.
- Silver, E. A., Pyke, D. F., y Thomas, D. J. (2017). Inventory and production management in supply chains (4.ª ed.). CRC Press.
- Chen, C.-N. et al. (2022). Applying simulation optimization to minimize drug inventory costs. Healthcare, 10(3), 556.
- Srizongkhram, S. et al. (2021). Optimal medical inventory policies for medical storage. Science & Technology Asia, 26(1).
- Antić, S. et al. (2022). Dynamic discrete inventory control model… Applied Sciences, 12(3), 1536.
- Lista completa en el artículo. Elaboración propia con asistencia de ChatGPT (OpenAI) y Claude (Anthropic).

**Qué decir:** Cierre y preguntas. Ambos integrantes deben poder explicar todo: ver Guion_Presentacion.md (preguntas frecuentes).

## Preguntas probables del docente
- **¿Por qué un solo producto?** Simio edición personal limita a 45 pasos y 30 objetos por modelo; Nifedipino es la familia con más agotados. Las otras dos se reportan con el estudio previo.
- **¿Cómo se validó?** Prueba t de una muestra: media de 30 réplicas contra el valor real de Aliaddo (H0: igual), α = 0,05; p entre 0,087 y 0,974.
- **¿Qué se calibró?** Solo la probabilidad de detección del faltante (0,29). P1 y pedidos no se usaron para calibrar.
- **¿Por qué la propuesta no llega a 95 %?** S = 60 tabletas con L = 32 h; hay que subir S o bajar L. Está documentado como trabajo futuro.
- **¿Qué es P1?** Porcentaje de semanas (ciclos) sin ningún día agotado. **Fill rate:** porcentaje de unidades demandadas atendidas.
- **¿Por qué Welch?** Las varianzas de los escenarios son distintas; Shapiro-Wilk apoya la normalidad en la mayoría de indicadores.
- **¿Qué es dato y qué supuesto?** Dato: llegadas, tamaños, lotes, R, L, 15 min de registro. Supuesto: 20 s de traslado; en 0: recepción y mostrador.
