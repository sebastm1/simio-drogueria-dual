"""Genera entregables/Presentacion_Simio.pptx (con guion en notas) y entregables/Guion_Presentacion.md.
Datos: data/resultados_simio/analisis_final_v2 y analisis_6esc (configuracion fb25e3e + cierre de tiempos)."""
import pandas as pd
from pptx import Presentation
from pptx.chart.data import CategoryChartData
from pptx.dml.color import RGBColor
from pptx.enum.chart import XL_CHART_TYPE, XL_LEGEND_POSITION
from pptx.util import Inches, Pt

AZUL, GRIS, VERDE, ROJO = RGBColor(0x2F, 0x54, 0x96), RGBColor(0x40, 0x40, 0x40), RGBColor(0x2E, 0x7D, 0x32), RGBColor(0xC6, 0x28, 0x28)
S = pd.read_csv("data/resultados_simio/analisis_6esc/sensibilidad_demanda.csv")
V = pd.read_csv("data/resultados_simio/analisis_final_v2/validacion.csv")


def g(dem, ind, col):
    return float(S[(S.Demanda == dem) & (S.Indicador == ind)][col].iloc[0])


prs = Presentation()
prs.slide_width, prs.slide_height = Inches(13.333), Inches(7.5)
blank = prs.slide_layouts[6]
guion = []


def texto(slide, x, y, w, h, t, size=18, bold=False, color=GRIS):
    tb = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = tb.text_frame
    tf.word_wrap = True
    for i, linea in enumerate(t if isinstance(t, list) else [t]):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.text = linea
        p.font.size, p.font.bold, p.font.color.rgb, p.font.name = Pt(size), bold, color, "Arial"
        p.space_after = Pt(6)
    return tb


def slide(titulo, puntos, notas, quien, minutos):
    s = prs.slides.add_slide(blank)
    texto(s, 0.6, 0.35, 12, 1, titulo, 30, True, AZUL)
    if puntos:
        texto(s, 0.6, 1.5, 12, 5, ["• " + p for p in puntos], 20)
    s.notes_slide.notes_text_frame.text = f"[{quien} · {minutos} min]\n" + notas
    guion.append((titulo, quien, minutos, puntos, notas))
    return s


def tabla(s, filas, x, y, w, h, size=14):
    t = s.shapes.add_table(len(filas), len(filas[0]), Inches(x), Inches(y), Inches(w), Inches(h)).table
    for i, f in enumerate(filas):
        for j, c in enumerate(f):
            cell = t.cell(i, j)
            cell.text = str(c)
            for p in cell.text_frame.paragraphs:
                p.font.size, p.font.name, p.font.bold = Pt(size), "Arial", i == 0


# 1 Titulo
s = prs.slides.add_slide(blank)
texto(s, 0.8, 2.0, 11.7, 2, "¿Puede la droguería atender la demanda con su política actual? Simulación de eventos discretos en Simio", 34, True, AZUL)
texto(s, 0.8, 4.4, 11.7, 1.5, ["Droguería El Bosque, sucursal Prado · Nifedipino 30 mg 24 h",
                             "Jhon Jairo Pantoja Álvarez · Jhon Sebastián Valencia Urbano · Frank Gonzalo Vallejo Narváez",
                             "Docente: Álvaro José Torres Penagos · Ingeniería Industrial, Univalle Palmira"], 16)
nota = "Presentación general: quiénes somos, qué empresa, qué pregunta. Una frase: comparamos por simulación cómo pide hoy la droguería frente a una política periódica (R,S)."
s.notes_slide.notes_text_frame.text = "[Integrante A · 0,5 min]\n" + nota
guion.append(("Portada", "Integrante A", 0.5, [], nota))

slide("El problema: agotados y capital quieto",
      ["Pedidos por experiencia: lista semanal mirando el estante; sin mínimos ni máximos (Aliaddo los permite, nunca se usaron)",
       "Nifedipino 30 mg 24 h (antihipertensivo, uso crónico): 45,6 % de los días agotado; P1 = 48,8 % frente a meta de 95 %",
       "Causa raíz (árbol de problemas y 5 porqués): la decisión de pedir no depende de la demanda",
       "Pregunta: ¿cubre la política actual la demanda? ¿mejora una política (R,S)?"],
      "Contar el problema con datos de Aliaddo (7 ene–31 oct 2026). Explicar P1 = porcentaje de semanas sin ningún día agotado. Explicar por qué Nifedipino: es la familia clase A con más agotados. Las otras dos familias (Acetaminofén, Hioscina) están en tablas del artículo.",
      "Integrante A", 1.5)

slide("Objetivos",
      ["General: evaluar en Simio si una política (R,S) mejora la cobertura de la demanda frente a la política empírica actual",
       "1) Caracterizar el proceso y los datos de entrada",
       "2) Construir y validar el modelo actual contra Aliaddo (diferencia de medias)",
       "3) Simular (R,S), compararla con la actual y probar con +25 % y +50 % de demanda"],
      "Leer los tres objetivos específicos como la hoja de ruta de la presentación: datos, modelo y validación, comparación y sensibilidad.",
      "Integrante A", 1)

slide("Datos y caracterización",
      ["Aliaddo: kardex, inventario y ventas, agrupados por familia (principio activo + concentración + forma)",
       "Llegadas de clientes: exponencial, media 97,89 h (22 intervalos; K-S p = 0,543, χ² p = 0,042: evidencia mixta)",
       "Tamaño de compra y lote de pedido: distribuciones empíricas del kardex (lotes 30–180 tabletas)",
       "Revisión R = 112 h (7 días); entrega proveedor L = 32 h (2 días)",
       "Registro en Aliaddo: 15 min/lote (encuesta); traslado 20 s (supuesto del cursograma)"],
      "Mostrar que no se inventó nada: cada parámetro sale de Aliaddo, de la entrevista o de la encuesta. Aclarar los dos que son supuestos: traslado de 20 s (cursograma) y recepción/mostrador en 0 por falta de estudio de tiempos. Bondad de ajuste (SciPy 1.17.1, MLE, n = 22): K-S paramétrico con 9.999 réplicas, D = 0,139, p = 0,5428, no rechaza; chi-cuadrado con 4 clases equiprobables (6, 2, 10, 4; 2 gl), χ² = 6,364, p = 0,0415, rechaza al 5 %. Decir con franqueza que la evidencia es mixta y la muestra pequeña; se conserva la exponencial. Falta el extracto original de Aliaddo y el tiempo exacto de recepción; hay 20 lecturas de atención verificadas (entregables/Datos_brutos_Drogueria.xlsx; una de 1 s por confirmar), aún no incorporadas al modelo.",
      "Integrante B", 1.5)

s = slide("El modelo en Simio: del pedido a la venta", [],
          "Mostrar la Figura 1 (Facility de nifedipino). Recorrer: clientes → mostrador → salida (venta); y el flujo de reposición: revisión semanal → proveedor (32 h) → recepción → registro en Aliaddo (15 min, aquí sube el inventario) → almacén/mostrador. Dos Workers para el traslado (aún sin lógica). Límites de Simio SPE: 30 objetos y 45 pasos, por eso una familia.",
          "Integrante B", 1.5)
texto(s, 0.6, 1.4, 5.2, 5, ["Flujo de clientes: clientes → mostrador → salida",
                           "Flujo de reposición: proceso `revision` (cada 112 h) → proveedor (32 h) → recepción → registro_aliaddo (15 min) → almacén / mostrador",
                           "Venta = mín(inventario, tamaño); lo demás es venta perdida"], 18)
s.shapes.add_picture("frontend/capturas/Figura_1_Facility_Nifedipino.png", Inches(6.2), Inches(1.4), height=Inches(4.9))
texto(s, 6.2, 6.35, 6.5, 0.5, "Figura 1. Facility del modelo nifedipino en Simio (vista 3D)", 12)

slide("Dos políticas de reposición",
      ["Actual (escenario 0): si inventario ≤ umbral y el faltante se detecta (probabilidad 0,29 calibrada), pide un lote empírico",
       "Propuesta (escenario 1): cada R = 112 h pide lo necesario para llevar la posición de inventario a S = 60 tabletas (unidad de compra 15)",
       "Misma demanda, mismo proveedor, mismas condiciones iniciales: solo cambia la regla de decisión",
       "30 réplicas por escenario, 4.768 h (298 días × 16 h)"],
      "Explicar la diferencia de regla. La probabilidad 0,29 fue el único parámetro calibrado (para reproducir % días agotado e inventario); P1 y pedidos NO se usaron para calibrar y por eso son una validación real. S sale del pronóstico SES α = 0,258 del artículo previo.",
      "Integrante A", 1.5)

s = slide("Validación: el modelo actual reproduce a Aliaddo", [],
          "Prueba t de una muestra, H0: media simulada = valor real, α = 0,05. Los cuatro indicadores dan p > 0,05: no hay evidencia de diferencia. Concluimos que el modelo es válido para comparar políticas. Fill rate y ventas perdidas no se validan porque Aliaddo no los registra.",
          "Integrante B", 1.5)
filas = [["Indicador", "Real", "Simio", "IC 95 %", "p", "Decisión"]]
for _, r in V.iterrows():
    filas.append([r.Indicador.replace("_", " "), f"{r.Real:g}", f"{r.Media_Simio:.2f}", f"{r.IC_inf:.1f}–{r.IC_sup:.1f}", f"{r.p:.3f}", "No se rechaza H0"])
tabla(s, filas, 0.6, 1.5, 12.1, 3, 16)
texto(s, 0.6, 5.2, 12, 1.2, "Los 4 valores reales caen dentro del intervalo de confianza del modelo (30 réplicas).", 18, True, VERDE)

s = slide("Actual vs Propuesta (demanda actual)", [],
          "Comparación con t de Welch: todas las diferencias son significativas. Días agotados de 42,8 % a 2,7 %; P1 de 46 % a 91 %; fill rate de 56 % a 95 %; ventas perdidas −89 %. Costo: 29 pedidos en lugar de 5,5 (sin costo por orden con el mayorista) y +17 % de inventario promedio. Honestidad: P1 = 91 % no llega a la meta de 95 %.",
          "Integrante A", 1.5)
cd = CategoryChartData()
cd.categories = ["% días agotado", "P1 (%)", "Fill rate (%)"]
cd.add_series("Actual", [g("x1", "Pct_dias_agotado", "Actual"), g("x1", "Nivel_servicio_P1", "Actual"), g("x1", "Fill_rate", "Actual")])
cd.add_series("Propuesta (R,S)", [g("x1", "Pct_dias_agotado", "Propuesta"), g("x1", "Nivel_servicio_P1", "Propuesta"), g("x1", "Fill_rate", "Propuesta")])
ch = s.shapes.add_chart(XL_CHART_TYPE.COLUMN_CLUSTERED, Inches(0.6), Inches(1.4), Inches(7.6), Inches(5.4), cd).chart
ch.has_legend, ch.legend.position, ch.legend.include_in_layout = True, XL_LEGEND_POSITION.BOTTOM, False
ch.plots[0].has_data_labels = True
ch.plots[0].data_labels.number_format, ch.plots[0].data_labels.number_format_is_linked = "0.0", False
texto(s, 8.5, 1.6, 4.4, 5, ["Pedidos: 5,5 → 28,9", "Inventario promedio: 42,1 → 49,4 tab", "Ventas perdidas: 347 → 40 tab", "Todas las diferencias: p < 0,05 (Welch)", "P1 = 91 % < meta 95 %"], 18)

s = slide("¿Y si la demanda sube 25 % o 50 %?", [],
          "Aumentamos la frecuencia de llegadas (factordemanda 1,25 y 1,5) sin cambiar la política. La actual se hunde: P1 de 46 a 35 % y ventas perdidas +77 %. La propuesta se degrada menos (91 → 82 %) y sigue siendo muy superior; para sostener 95 % con más demanda habría que recalcular S. Esto responde a la pregunta del docente sobre robustez.",
          "Integrante B", 1.5)
cd = CategoryChartData()
cd.categories = ["Demanda x1", "x1,25", "x1,5"]
cd.add_series("Actual", [g(d, "Nivel_servicio_P1", "Actual") for d in ("x1", "x1,25", "x1,5")])
cd.add_series("Propuesta (R,S)", [g(d, "Nivel_servicio_P1", "Propuesta") for d in ("x1", "x1,25", "x1,5")])
ch = s.shapes.add_chart(XL_CHART_TYPE.LINE_MARKERS, Inches(0.6), Inches(1.4), Inches(7.6), Inches(5.4), cd).chart
ch.has_legend, ch.legend.position, ch.legend.include_in_layout = True, XL_LEGEND_POSITION.BOTTOM, False
ch.plots[0].has_data_labels = True
ch.plots[0].data_labels.number_format, ch.plots[0].data_labels.number_format_is_linked = "0.0", False
texto(s, 8.5, 1.6, 4.4, 5, ["P1 (%) por nivel de demanda", "Ventas perdidas (tab): Actual 347 → 467 → 614; Propuesta 40 → 61 → 100", "Todas las diferencias: p < 0,001"], 18)

slide("Decisión",
      ["Con su política actual la droguería cubre solo ~46 % de los ciclos semanales sin agotado y atiende 56 % de la demanda",
       "La política (R,S) con R = 7 días mejora todos los indicadores de forma significativa, también con +25 % y +50 % de demanda",
       "Recomendación: adoptar revisión semanal con nivel S por familia (configurar mínimos/máximos en Aliaddo)",
       "Pendiente: ajustar S para llegar a P1 = 95 %"],
      "Responder la pregunta del trabajo: no, la política actual no suple la demanda de Nifedipino; la propuesta sí lo hace mucho mejor, aunque con S = 60 no llega todavía al 95 %. Recomendación práctica: usar Aliaddo para fijar niveles.",
      "Integrante A", 1.5)

slide("Limitaciones y trabajo futuro",
      ["Ajuste de llegadas con evidencia mixta (n = 22); recepción y mostrador en 0 h (falta tiempo exacto de recepción; 20 lecturas de atención sin incorporar); traslado 20 s es un supuesto",
       "Workers conectados pero sin lógica de traslado; una sola familia en Simio (límite de 45 pasos / 30 objetos)",
       "Probabilidad de detección calibrada con un solo dato real; Fill rate y ventas perdidas sin valor real",
       "Futuro: estudio de tiempos y colas en hora pico, sensibilidad de S, Acetaminofén e Hioscina en Simio"],
      "Ser transparentes: qué es dato, qué es supuesto y qué falta. Los resultados son válidos para comparar políticas con los indicadores disponibles.",
      "Integrante B", 1)

slide("Referencias (APA)",
      ["Law, A. M. (2015). Simulation modeling and analysis (5.ª ed.). McGraw-Hill.",
       "Silver, E. A., Pyke, D. F., y Thomas, D. J. (2017). Inventory and production management in supply chains (4.ª ed.). CRC Press.",
       "Chen, C.-N. et al. (2022). Applying simulation optimization to minimize drug inventory costs. Healthcare, 10(3), 556.",
       "Srizongkhram, S. et al. (2021). Optimal medical inventory policies for medical storage. Science & Technology Asia, 26(1).",
       "Antić, S. et al. (2022). Dynamic discrete inventory control model… Applied Sciences, 12(3), 1536.",
       "Lista completa en el artículo. Elaboración propia con asistencia de ChatGPT (OpenAI) y Claude (Anthropic)."],
      "Cierre y preguntas. Ambos integrantes deben poder explicar todo: ver Guion_Presentacion.md (preguntas frecuentes).",
      "Ambos", 0.5)

prs.save("entregables/Presentacion_Simio.pptx")

tot = sum(x[2] for x in guion)
with open("entregables/Guion_Presentacion.md", "w", encoding="utf-8") as f:
    f.write(f"# Guion de sustentación (≈{tot:g} minutos)\n\nConfiguración de resultados: commit del modelo + `data/resultados_simio/nifedipino_final_6esc.csv` (30 réplicas por escenario). Ambos integrantes deben poder explicar toda la metodología; el reparto es sugerido.\n\n")
    for i, (t, q, m, pts, n) in enumerate(guion, 1):
        f.write(f"## {i}. {t} ({q}, {m:g} min)\n\n")
        for p in pts:
            f.write(f"- {p}\n")
        f.write(f"\n**Qué decir:** {n}\n\n")
    f.write("""## Preguntas probables del docente
- **¿Por qué un solo producto?** Simio edición personal limita a 45 pasos y 30 objetos por modelo; Nifedipino es la familia con más agotados. Las otras dos se reportan con el estudio previo.
- **¿Cómo se validó?** Prueba t de una muestra: media de 30 réplicas contra el valor real de Aliaddo (H0: igual), α = 0,05; p entre 0,087 y 0,974.
- **¿Qué se calibró?** Solo la probabilidad de detección del faltante (0,29). P1 y pedidos no se usaron para calibrar.
- **¿Por qué la propuesta no llega a 95 %?** S = 60 tabletas con L = 32 h; hay que subir S o bajar L. Está documentado como trabajo futuro.
- **¿Qué es P1?** Porcentaje de semanas (ciclos) sin ningún día agotado. **Fill rate:** porcentaje de unidades demandadas atendidas.
- **¿Por qué Welch?** Las varianzas de los escenarios son distintas; Shapiro-Wilk apoya la normalidad en la mayoría de indicadores.
- **¿Qué es dato y qué supuesto?** Dato: llegadas, tamaños, lotes, R, L, 15 min de registro. Supuesto: 20 s de traslado; en 0: recepción y mostrador.
""")
print("OK", tot)
