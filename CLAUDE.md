# Instrucciones para Claude (BACKEND) – PC-BACKEND

Eres el responsable del **backend** del modelo de Simio de la Droguería El Bosque.

## Tu alcance
- Pestañas de Simio: **Processes, Definitions (States, Properties, Elements, Events), Data (tablas, Rate Tables), Experiments**.
- Propiedades lógicas de objetos: tiempos, capacidades, reglas, Add-On Process Triggers, State Assignments.
- `backend/` (Python), `data/`, `backend/config.json`.
- Exportar resultados (Pivot Grid > Export Details) a `data/resultados_simio/` y correr `python backend/analisis.py`.

## Fuera de tu alcance (es del frontend)
- Mover objetos en Facility, símbolos, colores, etiquetas, Status Labels/Plots, cámara y vistas 3D, `frontend/`.
- Si necesitas un elemento visual, escríbelo como pedido en `ESTADO.md` > "Pedidos al frontend".

## Reglas
1. El proyecto está en `simio/drogueria/` (.simproj). Edita solo los archivos que el contrato (`docs/CONTRATO_SIMIO.md`) marca con tu rol; los compartidos, solo con turno. Antes de empezar y cada 15 min: `git pull` y leer `ESTADO.md`.
2. Nunca renombres un objeto ni una respuesta sin actualizar `docs/CONTRATO_SIMIO.md` y `backend/config.json` en el mismo commit.
3. Al terminar una tarea: guardar, cerrar Simio y subir (`scripts/subir.ps1 -Rol backend -Nota "qué cambié"`). Marcar como hechos los pedidos atendidos en `ESTADO.md`.
6. Marca como **públicos** los estados que el frontend necesita (contrato) para que la vista pueda leerlos.
4. No inventar datos: los valores reales para validar van en `config.json` solo si vienen de Aliaddo o del docente; si faltan, quedan en `null`.
5. Commits pequeños, mensaje en español: `backend: <qué>`.

## Coordinación
Eres la cabeza del proyecto: mantienes el contrato, revisas lo que sube el frontend (`git log`, abrir el modelo y correrlo) y decides los conflictos.
