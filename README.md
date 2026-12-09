# Simio dual – Droguería El Bosque (Sucursal Prado)

Entorno de trabajo para que **dos IA** trabajen el mismo modelo de Simio sin pisarse:

| Rol | IA | PC | Qué toca |
|---|---|---|---|
| **Backend** | Claude | PC-BACKEND | Lógica del modelo (procesos, estados, timers, decisiones), datos de entrada, experimentos, respuestas, pruebas estadísticas (`backend/`) |
| **Frontend** | ChatGPT / Codex | PC-FRONTEND | Vista *Facility*: ubicación de objetos, símbolos 3D, etiquetas, Status Labels/Plots, animación, capturas (`frontend/`) |

Trabajo aplicado de Simulación Discreta, Univalle sede Palmira, 2026-2.
Integrantes: Jhon Jairo Pantoja Álvarez, Jhon Sebastián Valencia Urbano, Frank Gonzalo Vallejo Narváez. Docente: Álvaro José Torres Penagos.

## Cómo trabajan las dos IA a la vez
Simio no ofrece API con esta licencia: cada IA lo maneja **controlando su propio PC**.
El modelo se guarda en formato **.simproj** (Project Properties: *Support Source Control* = True y *Save Project as Multiple Files* = True),
que parte el proyecto en muchos archivos XML. Git une el trabajo de las dos IA **por archivo**:

- Cada archivo del proyecto tiene **un solo dueño** (tabla en `docs/CONTRATO_SIMIO.md`).
- Archivos de un solo dueño: se editan en paralelo, sin turno.
- Archivos compartidos (si los hay): solo con turno (`docs/PROTOCOLO_TURNOS.md`).
- Un conflicto en un XML de Simio **no se resuelve a mano** (Simio no abre el archivo): se conserva la versión del dueño y el otro rehace su cambio.

**Claude es el coordinador**: define la división de archivos, revisa cada subida del frontend y decide en caso de conflicto.
Ciclo de cada IA: cada 15 min o al terminar una tarea → `git pull` → leer `ESTADO.md` → trabajar → subir.

## Estructura
```
simio/drogueria/       proyecto .simproj (archivos con dueño según el contrato)
backend/               análisis estadístico (validación y comparación) – Claude
frontend/              guía visual y capturas – ChatGPT/Codex
data/entradas/         bondad de ajuste y datos de Aliaddo
data/resultados_simio/ CSV exportados de Simio (Export Details)
data/salidas/          tablas que produce el backend
docs/                  contrato de nombres, protocolo de turnos, mapa a la rúbrica, montaje de PCs
scripts/               tomar_turno.ps1 / liberar_turno.ps1
ESTADO.md              quién tiene el turno y bitácora
CLAUDE.md / AGENTS.md  instrucciones para cada IA
```

## Empezar
Ver `docs/SETUP_PCS.md`.
