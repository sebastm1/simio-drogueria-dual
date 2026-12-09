# Montaje de los dos computadores

## Una sola vez (un integrante)
1. Crear en GitHub un repositorio **privado** `simio-drogueria-dual` y subir esta carpeta:
   ```
   git init && git add . && git commit -m "inicio: entorno dual"
   git branch -M main && git remote add origin https://github.com/<usuario>/simio-drogueria-dual.git
   git push -u origin main
   ```
2. Claude convierte `inventario_drogueria.spfx` a `.simproj` en `simio/drogueria/` y llena la tabla de dueños del contrato.
3. Invitar al otro integrante como colaborador.

## En cada PC
Requisitos: Windows, Simio (misma versión en los dos PCs: un `.spfx` guardado en una versión nueva no abre en una vieja), Git para Windows, Python 3.10+.
```
git clone https://github.com/<usuario>/simio-drogueria-dual.git
cd simio-drogueria-dual
pip install -r backend/requirements.txt
```

### PC-BACKEND (Claude)
- Claude Code o la app de Claude (escritorio) con la carpeta del repo conectada y computer use activado para Simio.
- Claude lee `CLAUDE.md` al abrir la carpeta.
- Conectar GitHub en claude.ai > Configuración > Conectores, para que Claude pueda hacer push.

### PC-FRONTEND (ChatGPT / Codex)
- Codex (app o CLI) apuntando al repo clonado; Codex lee `AGENTS.md`.
- Para manipular la ventana de Simio se necesita la función de control del computador de ChatGPT (agente) en ese PC; Codex por sí solo edita archivos, no la interfaz de Simio.

## Prueba de humo
1. PC-BACKEND: tomar turno, abrir el modelo, correr Experiment1, exportar Export Details a `data/resultados_simio/`, liberar turno.
2. `python backend/analisis.py data/resultados_simio/<csv> --config backend/config.json`.
3. PC-FRONTEND: `git pull`, tomar turno, mover un objeto y poner una Status Label con `inventario`, liberar turno.
4. PC-BACKEND: `git pull` y abrir el modelo: debe verse el cambio visual sin conflicto.

