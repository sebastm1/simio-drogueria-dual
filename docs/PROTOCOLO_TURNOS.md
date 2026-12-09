# Protocolo de turnos para el archivo .spfx

1. `git pull`.
2. Abrir `ESTADO.md`. Si "Turno actual" no es `libre` ni tu rol, **no abras Simio**.
3. `powershell -ExecutionPolicy Bypass -File scripts/tomar_turno.ps1 -Rol backend` (o `frontend`). El script escribe el turno, hace commit y push. Si el push falla porque el otro tomó el turno primero, el script lo revierte y te avisa.
4. Trabajar en Simio. Guardar a menudo.
5. Cerrar Simio (para que no quede bloqueado el archivo ni el `.backup`).
6. `powershell -ExecutionPolicy Bypass -File scripts/liberar_turno.ps1 -Rol backend -Nota "qué cambié"`. Sube el `.spfx`, deja el turno en `libre` y anota la bitácora.

Turno máximo sugerido: 2 horas. Si una IA o persona olvida liberar el turno, solo un integrante humano puede forzarlo editando `ESTADO.md`.

Archivos que se pueden editar en paralelo sin turno: `backend/`, `frontend/` (salvo el `.spfx`), `docs/`, `data/`.
