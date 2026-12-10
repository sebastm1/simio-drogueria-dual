"""Figuras 2-5 del articulo. Solo usa salidas ya publicadas (no cambia modelo ni resultados).
Uso: python scripts/generar_figuras.py   (desde la raiz del repo)"""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd
from matplotlib.patches import FancyBboxPatch

AZUL, GRIS, NAR = "#2F5496", "#404040", "#C55A11"
OUT = "docs/figuras/"
plt.rcParams["font.family"] = "DejaVu Sans"

# ---- Figura 2: diagrama del proceso revision (contrato + borrador; NO es captura de Simio)
fig, ax = plt.subplots(figsize=(10, 4.6)); ax.axis("off"); ax.set_xlim(0, 10); ax.set_ylim(0, 4.6)
def caja(x, y, w, h, t, c="#DCE6F5", fs=8):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.04", fc=c, ec=AZUL, lw=1.2))
    ax.text(x + w / 2, y + h / 2, t, ha="center", va="center", fontsize=fs, color=GRIS)
def flecha(x1, y1, x2, y2):
    ax.annotate("", xy=(x2, y2), xytext=(x1, y1), arrowprops=dict(arrowstyle="->", color=GRIS, lw=1.2))
caja(0.1, 1.9, 1.6, 0.9, "Evento cada\n112 h (R)\n`revision`", "#FFF2CC")
caja(2.2, 1.9, 1.6, 0.9, "¿escenario?", "#FFF2CC")
caja(4.3, 3.25, 2.5, 1.0, "Actual (0): si inventario ≤ umbral\ny azar < prob_deteccion (0,29)\n→ lote empírico")
caja(4.3, 0.45, 2.5, 1.0, "Propuesta (1): pedir hasta\nllevar la posición a S = 60\n(unidad de compra 15)")
caja(7.2, 1.9, 1.3, 0.9, "entransito +=\ncantidad;\ncrea entidad")
caja(7.2, -1.2, 1.7, 0.9, "Proveedor\n32 h (L)", "#E2EFDA")
caja(5.0, -1.2, 1.7, 0.9, "recepcion\n(0 h, provisional)", "#E2EFDA")
caja(2.6, -1.2, 1.9, 0.9, "registro_aliaddo\n15 min", "#E2EFDA")
caja(0.1, -1.2, 2.0, 0.9, "After Processing:\ninventario += entransito\nentransito = 0", "#E2EFDA", 7)
ax.set_ylim(-1.7, 4.6)
flecha(1.7, 2.35, 2.2, 2.35); flecha(3.0, 2.8, 4.3, 3.7); flecha(3.0, 1.9, 4.3, 1.0)
flecha(6.8, 3.7, 7.85, 2.8); flecha(6.8, 1.0, 7.85, 1.9)
flecha(8.05, 1.9, 8.05, -0.3); flecha(7.2, -0.75, 6.7, -0.75); flecha(5.0, -0.75, 4.5, -0.75); flecha(2.6, -0.75, 2.1, -0.75)
ax.text(4.5, 0.15, "entidad de pedido", ha="center", fontsize=8, color=GRIS, style="italic")
ax.set_title("Diagrama del proceso `revision` (elaboración propia a partir del contrato; no es captura de Simio)", fontsize=9, color=AZUL)
fig.savefig(OUT + "Figura_2_proceso_revision.png", dpi=200, bbox_inches="tight"); plt.close(fig)

# ---- datos
R = pd.read_csv("data/resultados_simio/nifedipino_final_6esc.csv", sep=";", decimal=",")
inv = R[R["Data Source"] == "InventarioProm"]
A = inv[inv.Scenario == "Actual"].Value.astype(float).values
P = inv[inv.Scenario == "Propuesta"].Value.astype(float).values
C = pd.read_csv("data/resultados_simio/analisis_final_v2/comparacion.csv").set_index("Indicador")
V = pd.read_csv("data/resultados_simio/analisis_final_v2/validacion.csv").set_index("Indicador")
assert abs(A.mean() - C.loc["Inventario_promedio", "Actual"]) < 0.01 and len(A) == 30
assert abs(P.mean() - C.loc["Inventario_promedio", "Propuesta"]) < 0.01

# ---- Figura 3: inventario promedio por réplica, escenario Actual (no hay serie temporal exportada)
fig, ax = plt.subplots(figsize=(6.5, 3.6))
ax.boxplot(A, orientation='horizontal', widths=0.5, patch_artist=True, boxprops=dict(fc="#DCE6F5", ec=AZUL), medianprops=dict(color=AZUL))
ax.scatter(A, [1 + 0.0] * len(A), s=14, color=AZUL, alpha=.5, zorder=3)
ax.axvline(V.loc["Inventario_promedio", "Real"], color=NAR, ls="--", lw=1.5, label="Valor real Aliaddo (42)")
ax.axvline(A.mean(), color=AZUL, lw=1.5, label=f"Media simulada ({A.mean():.1f})")
ax.set_yticks([]); ax.set_xlabel("Inventario promedio por réplica (tabletas)"); ax.legend(fontsize=8, frameon=False)
ax.set_title("Escenario Actual: 30 réplicas", fontsize=9, color=AZUL)
fig.savefig(OUT + "Figura_3_inventario_actual_replicas.png", dpi=200, bbox_inches="tight"); plt.close(fig)

# ---- Figura 4: P1 y % días agotado
fig, axs = plt.subplots(1, 2, figsize=(7, 3.2))
for ax, ind, tit in zip(axs, ["Nivel_servicio_P1", "Pct_dias_agotado"], ["P1 (%)", "Días agotado (%)"]):
    v = [C.loc[ind, "Actual"], C.loc[ind, "Propuesta"]]
    b = ax.bar(["Actual", "Propuesta"], v, color=[NAR, AZUL])
    ax.bar_label(b, fmt="%.1f", fontsize=8); ax.set_title(tit, fontsize=9); ax.set_ylim(0, 105)
    ax.spines[["top", "right"]].set_visible(False)
axs[0].axhline(95, color=GRIS, ls=":", lw=1); axs[0].text(1.45, 96, "meta 95 %", ha="right", fontsize=7)
fig.savefig(OUT + "Figura_4_P1_y_agotado.png", dpi=200, bbox_inches="tight"); plt.close(fig)

# ---- Figura 5: inventario promedio Actual vs Propuesta (media ± desv. est., 30 réplicas)
fig, ax = plt.subplots(figsize=(4.6, 3.2))
b = ax.bar(["Actual", "Propuesta"], [A.mean(), P.mean()], yerr=[A.std(ddof=1), P.std(ddof=1)], capsize=4, color=[NAR, AZUL])
ax.bar_label(b, fmt="%.1f", fontsize=8, padding=14); ax.set_ylabel("Tabletas"); ax.spines[["top", "right"]].set_visible(False)
fig.savefig(OUT + "Figura_5_inventario_promedio.png", dpi=200, bbox_inches="tight"); plt.close(fig)
print("OK", A.mean(), P.mean())
