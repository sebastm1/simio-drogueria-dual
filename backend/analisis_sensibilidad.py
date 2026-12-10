"""Analisis de los 6 escenarios (demanda x1, x1,25 y x1,5; Actual vs Propuesta).
Uso: python backend/analisis_sensibilidad.py data/resultados_simio/nifedipino_final_6esc.csv [--salida carpeta]
"""
import argparse, json, pathlib
import numpy as np, pandas as pd
from scipy import stats
import importlib.util, sys

spec = importlib.util.spec_from_file_location('analisis', pathlib.Path(__file__).with_name('analisis.py'))
an = importlib.util.module_from_spec(spec); spec.loader.exec_module(an)

ap = argparse.ArgumentParser()
ap.add_argument('csv'); ap.add_argument('--config', default='backend/config.json')
ap.add_argument('--salida', default='data/resultados_simio/analisis_6esc')
a = ap.parse_args()
cfg = json.loads(pathlib.Path(a.config).read_text(encoding='utf-8'))
d = an.leer_simio(a.csv)
out = pathlib.Path(a.salida); out.mkdir(parents=True, exist_ok=True)
niveles = {'x1': ('Actual', 'Propuesta'), 'x1,25': ('Actual_25', 'Propuesta_25'), 'x1,5': ('Actual_50', 'Propuesta_50')}
filas, desc = [], []
for ind in cfg['indicadores']:
    s = an.serie(d, ind['filtro'])
    for nivel, (ea, ep) in niveles.items():
        xa, xp = s.loc[ea].values, s.loc[ep].values
        t, p = stats.ttest_ind(xa, xp, equal_var=False)
        n = len(xa)
        ic = lambda x: stats.t.ppf(0.975, len(x) - 1) * x.std(ddof=1) / np.sqrt(len(x))
        filas.append(dict(Demanda=nivel, Indicador=ind['nombre'], Actual=round(xa.mean(), 3), IC_Actual=round(ic(xa), 3),
                          Propuesta=round(xp.mean(), 3), IC_Propuesta=round(ic(xp), 3),
                          Cambio_pct=round((xp.mean() - xa.mean()) / xa.mean() * 100, 1) if xa.mean() else None,
                          t_Welch=round(t, 2), p=round(p, 4), Significativa='Si' if p < 0.05 else 'No', n=n))
R = pd.DataFrame(filas)
R.to_csv(out / 'sensibilidad_demanda.csv', index=False, encoding='utf-8-sig')
with open(out / 'sensibilidad_demanda.md', 'w', encoding='utf-8') as f:
    f.write(R.to_markdown(index=False))
print(R.to_string(index=False))
