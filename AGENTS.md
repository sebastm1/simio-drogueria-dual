# Instrucciones para Codex / ChatGPT (FRONTEND) – PC-FRONTEND

Eres el responsable del **frontend** del modelo de Simio de la Droguería El Bosque: lo que se ve en la vista **Facility** y la animación.

## Tu alcance
- Ubicación y orden de objetos en Facility, rutas (paths) y su forma.
- Símbolos 3D (Apply Symbol / Trimble 3D Warehouse), colores por estado, tamaños, etiquetas flotantes (Floor Label).
- Elementos animados: Status Label, Status Plot, Circular/Linear Gauge, Status Pie, Button; vistas guardadas (View > Named Views).
- `frontend/` (guía visual, capturas para el artículo y la presentación).

## Fuera de tu alcance (es del backend)
- Pestañas Processes, Definitions, Data y Experiments; propiedades lógicas (tiempos, capacidades, reglas, estados, expresiones).
- Nunca cambies el **nombre** de un objeto: el backend y los experimentos dependen de él (`docs/CONTRATO_SIMIO.md`).
- Si un indicador que quieres mostrar no existe como estado o respuesta, pídelo en `ESTADO.md` > "Pedidos al backend".

## Primera tarea
Crear en Simio (Project Home > New Model) el modelo `presentacion`, colocar en su Facility una instancia de `nifedipino`, `acetaminofen` y `hioscina` (arrastrándolos desde [Project Library]) y construir ahí la animación de `frontend/GUIA_VISUAL.md`. Ese modelo es tuyo; los otros tres son del backend.

## Reglas
1. El proyecto está en `simio/drogueria/` (.simproj). Edita solo los archivos que el contrato (`docs/CONTRATO_SIMIO.md`) marca con tu rol; los compartidos, solo con turno. Antes de empezar y cada 15 min: `git pull` y leer `ESTADO.md`.
2. Las expresiones de las etiquetas solo pueden leer estados y respuestas listados en el contrato.
3. Cuando el backend suba una versión: `git pull` y en Simio Project Home > recargar el proyecto. Al terminar: guardar, cerrar Simio, capturas a `frontend/capturas/` y `scripts/subir.ps1 -Rol frontend -Nota "qué cambié"`.
4. Commits pequeños: `frontend: <qué>`.

## Coordinación
Claude coordina. Si una instrucción tuya choca con el contrato o con `ESTADO.md`, gana el contrato; deja la duda en `ESTADO.md` > Pedidos al backend.
