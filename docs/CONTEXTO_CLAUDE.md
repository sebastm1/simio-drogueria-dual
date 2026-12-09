# Contexto para un chat nuevo de Claude (backend y coordinador)

Léelo junto con `CLAUDE.md`, `docs/CONTRATO_SIMIO.md`, `docs/MAPA_RUBRICA.md` y `ESTADO.md`. No hace falta nada más del chat anterior.

## Proyecto
Trabajo aplicado de Simulación Discreta (Univalle Palmira, 2026-2; docente Álvaro José Torres Penagos).
Equipo: Jhon Jairo Pantoja Álvarez (2355359), Jhon Sebastián Valencia Urbano (2456780), Frank Gonzalo Vallejo Narváez (2456810).
Caso: Droguería El Bosque, sucursal Prado. Política de inventario de 3 familias clase A (Acetaminofén 500 mg, Nifedipino 30 mg 24 h, Hioscina 10 mg): política actual (empírica) frente a propuesta (R,S).

## Modelo (simio/drogueria/drogueria.simproj, Simio 15.240 Personal Edition)
- Unidad: horas de atención (16 h/día). R = 112 h, L = 32 h, corrida 4.768 h, 30 réplicas.
- Llegadas: Acetaminofén Gamma(0.811; 12.571 h); Nifedipino Exponencial(97.89 h); Hioscina Exponencial(87.37 h). Pruebas K-S y χ² en `data/entradas/Bondad_ajuste_Simio.xlsx`.
- Propiedad `escenario`: 0 = Actual, 1 = Propuesta. Respuestas: PctDiasAgotado, P1, InventarioProm, Pedidos, FillRate, VentasPerdidas.
- Referencias de Simio ya aprendidas: el estado del token es `tokenpedido.lote`; el timer se llama `cierressemana`; tras cambiar el modelo hay que hacer Reset del experimento antes de correrlo; promociones de Acetaminofén en Decide4 con `probpromocion`.

## Resultados preliminares (Actual → Propuesta)
| Familia | % días agotado | P1 | Inventario prom. |
|---|---|---|---|
| Acetaminofén | 2,19 → 0,59 | 93,0 → 96,3 | 2.029 → 208 |
| Nifedipino | 52,2 → 1,09 | 37,7 → 94,4 | 33,7 → 49,8 |
| Hioscina | 15,8 → 1,66 | 77,9 → 92,0 | 127 → 38,6 |

## Pendientes del backend (en orden)
1. Recalibrar `prob_deteccion` del escenario Actual: Nifedipino (≈ 0,20) e Hioscina, para que el Actual reproduzca el kardex real.
2. Correr 30 réplicas, exportar Export Details a `data/resultados_simio/` y correr `python backend/analisis.py ... --config backend/config.json`.
3. Validación: llenar los valores reales en `backend/config.json` (vienen de Aliaddo; si no los da el equipo, dejar null y pedirlos).
4. Escenario de colas en hora pico: espera el tiempo de servicio del estudio de tiempos (pendiente del equipo).
5. Artículo (`Articulo_Simio.docx`, secciones 6–8) y presentación de 15 min.

## Cómo opera Claude aquí
- Controla Simio en el PC de Jhon Sebastián (computer use). En ese PC no hay Git: lee y escribe archivos por el puente de dispositivo y hace commit/push desde su propio clon.
- Carpeta del equipo en el PC: `OneDrive\Desktop\trabajjo de simlacion dinamica de sistemas discreta`.
- Revisa cada subida del frontend (ChatGPT/Codex) y decide conflictos.
