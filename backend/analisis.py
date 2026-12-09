"""Backend del proyecto Droguería El Bosque en Simio.

Lee el detalle de réplicas que exporta Simio (Pivot Grid > Export Details, CSV con ';' y coma decimal)
y produce:
  1. Validación: prueba t de una muestra (media de Simio vs valor real) para el escenario Actual.
  2. Comparación Actual vs Propuesta: prueba t de Welch por indicador.
  3. Normalidad de las réplicas (Shapiro-Wilk), supuesto de la prueba t.

Uso:
    python backend/analisis.py data/resultados_simio/<archivo>.csv --config backend/config.json
Salida: data/salidas/validacion.csv, comparacion.csv, normalidad.csv y resumen.md
"""
import argparse, json, pathlib, sys
import numpy as np, pandas as pd
from scipy import stats

def leer_simio(ruta):
    d = pd.read_csv(ruta, sep=';', decimal=',', encoding='utf-8-sig')
    req = {'Scenario', 'Replication', 'Object Name', 'Data Item', 'Statistic Type', 'Value'}
    falt = req - set(d.columns)
    if falt:
        sys.exit(f'El CSV no parece un Export Details de Simio; faltan columnas: {falt}')
    return d

def serie(d, filtro):
    m = pd.Series(True, index=d.index)
    pos = filtro.get('Posicion')  # Export Details no trae el nombre de la respuesta: se identifica por orden alfabetico
    for col, val in filtro.items():
        if col != 'Posicion':
            m &= d[col].astype(str) == str(val)
    if pos is not None:
        m &= d.groupby(['Scenario', 'Replication', 'Object Name', 'Data Item']).cumcount() == int(pos)
    s = d[m].groupby(['Scenario', 'Replication'])['Value'].sum()
    if s.empty:
        raise KeyError(f'Ningún dato coincide con el filtro {filtro}')
    return s

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('csv'); ap.add_argument('--config', default='backend/config.json')
    ap.add_argument('--salida', default='data/salidas')
    a = ap.parse_args()
    cfg = json.loads(pathlib.Path(a.config).read_text(encoding='utf-8'))
    d = leer_simio(a.csv); out = pathlib.Path(a.salida); out.mkdir(parents=True, exist_ok=True)
    alfa = cfg.get('alfa', 0.05); actual = cfg['escenario_actual']; prop = cfg.get('escenario_propuesta')
    val, comp, norm = [], [], []
    for ind in cfg['indicadores']:
        try:
            s = serie(d, ind['filtro']) * ind.get('factor', 1.0)
        except KeyError as e:
            print(f"AVISO {ind['nombre']}: {e}"); continue
        for esc, x in s.groupby(level=0):
            x = x.values
            if len(x) >= 3:
                w, p = stats.shapiro(x); norm.append(dict(Indicador=ind['nombre'], Escenario=esc, n=len(x), W=round(w, 4), p=round(p, 4)))
        xa = s.loc[actual].values if actual in s.index.get_level_values(0) else None
        if xa is not None and ind.get('real') is not None:
            r = ind['real']; n = len(xa); m = xa.mean(); sd = xa.std(ddof=1); tc = stats.t.ppf(1 - alfa / 2, n - 1)
            t = (m - r) / (sd / np.sqrt(n)); p = 2 * stats.t.sf(abs(t), n - 1); hw = tc * sd / np.sqrt(n)
            val.append(dict(Indicador=ind['nombre'], Real=r, Media_Simio=round(m, 4), Desv=round(sd, 4), IC_inf=round(m - hw, 4), IC_sup=round(m + hw, 4),
                            Error_pct=round(abs(m - r) / abs(r) * 100, 2) if r else None, t=round(t, 3), p=round(p, 4),
                            Decision='No se rechaza H0' if p >= alfa else 'Se rechaza H0'))
        elif ind.get('real') is None:
            print(f"AVISO {ind['nombre']}: sin valor real en config.json, no se valida")
        if prop and xa is not None and prop in s.index.get_level_values(0):
            xp = s.loc[prop].values; t, p = stats.ttest_ind(xa, xp, equal_var=False)
            comp.append(dict(Indicador=ind['nombre'], Actual=round(xa.mean(), 4), Propuesta=round(xp.mean(), 4),
                             Cambio_pct=round((xp.mean() - xa.mean()) / xa.mean() * 100, 2) if xa.mean() else None,
                             t_Welch=round(t, 3), p=round(p, 4), Diferencia_significativa='Sí' if p < alfa else 'No'))
    V, C, N = map(pd.DataFrame, (val, comp, norm))
    V.to_csv(out / 'validacion.csv', index=False); C.to_csv(out / 'comparacion.csv', index=False); N.to_csv(out / 'normalidad.csv', index=False)
    md = ['# Resumen del backend', '', f'Archivo: `{pathlib.Path(a.csv).name}` · α = {alfa}', '', '## Validación (escenario actual vs real)', '',
          V.to_markdown(index=False) if len(V) else '_Sin valores reales en config.json_', '', '## Actual vs propuesta', '',
          C.to_markdown(index=False) if len(C) else '_Sin escenario de propuesta en el CSV_', '', '## Normalidad (Shapiro-Wilk)', '',
          N.to_markdown(index=False) if len(N) else '_Sin datos_']
    (out / 'resumen.md').write_text('\n'.join(md), encoding='utf-8'); print('\n'.join(md))

if __name__ == '__main__':
    main()
