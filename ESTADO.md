# Estado del modelo

Turno actual: libre
Desde: -

## Pedidos al frontend
**FASE 2: DISEÑO (símbolos, distribución y escenografía) de `nifedipino`.** Tomen el turno (scripts/tomar_turno.ps1 -Rol frontend). La lógica está terminada y validada; NO la toques.
1. Pon símbolos a TODO: Sources (`clientes`, `source_pedidos`), Servers (`proveedor`, `recepcion`, `registro_aliaddo`, `almacen`, `mostrador`), Workers (`worker_bodega`, `worker_mostrador`), Sinks (`salida`, `lote_fin`) y los modelos (símbolos de persona, caja registradora/computador, estantes, camión de proveedor, etc.).
2. Distribuye en la cuadrícula, sin cruces: izquierda a derecha el flujo de pedidos (proveedor → recepción → registro_aliaddo → almacén y mostrador) y aparte el flujo de clientes (entrada → mostrador → salida). Alinea nodos y paths.
3. Haz la escenografía con formas (Drawing): piso, paredes, puerta, mostrador, estantes, zona de bodega, rótulos. Que se vea como una droguería.
4. Mantén o agrega Status Labels de `inventario` y `escenario` y un Status Plot de `inventario`.
5. NO cambies nombres de objetos, propiedades, procesos, estados ni valores. `source_pedidos` queda con Maximum Arrivals = 0 a propósito (los pedidos los crea el proceso `revision`). Máximo 30 objetos y 45 pasos.
6. Al terminar: corre Experiment1 (Actual: P1 ≈ 46 %, Propuesta P1 ≈ 91 %), sube con `scripts/subir.ps1 -Rol frontend -Nota "diseno fase 2"` y libera el turno.

## Pedidos al backend
- (vacío)

## Bitácora
| Fecha | Rol | Nota |
|---|---|---|
| 2026-12-09 | backend | Entorno creado; script de validación probado con un CSV real de Simio |
| 2026-12-09 | backend | Modelo convertido a .simproj (Simio 15.240); dueños de archivos definidos por modelo |
| 2026-12-09 | backend | prob_deteccion de nifedipino 0,16 -> 0,2 (propiedad y escenario Actual); 30 réplicas: Actual 49,4 % días agotado, P1 40,1 |
| 2026-12-09 | backend | Modelo `presentacion` con una instancia de nifedipino (3 familias = 73 pasos > límite 45); alcance acordado con el usuario |
| 2026-12-09 15:03 | frontend | librerias conectadas |
| 2026-12-09 17:05 | frontend | diseno fase 2 |
| 2026-12-09 23:29 | frontend | publicar figura 3D revisada de la Facility de Nifedipino |
