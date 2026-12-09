# Estado del modelo

Turno actual: backend
Desde: 2026-12-09 15:10

## Pedidos al frontend
**FASE 1: SOLO LIBRERÍAS Y CONEXIONES en `nifedipino` (sin diseño, sin símbolos, sin escenografía todavía).**
Tienes el turno. Pon estos objetos de la librería estándar, con estos nombres exactos, en una fila simple (la distribución bonita se hace después):
- Source `clientes` (ya existe), Source `pedidos` (órdenes de compra).
- Server `proveedor`, `recepcion`, `registro_aliaddo`, `almacen`, `mostrador` (`mostrador` ya existe).
- Worker `worker_bodega` (almacén → mostrador) y Worker `worker_mostrador` (mostrador → cliente).
- Sink `salida` (ya existe) y Sink `lote_fin`.
Conexiones (Connectors o Paths; Paths solo donde viaje un Worker):
- Cadena de pedidos: `pedidos` → `proveedor` → `recepcion` → `registro_aliaddo` → `almacen` y también `registro_aliaddo` → `mostrador`; `almacen` → `lote_fin`.
- Cadena de clientes: `clientes` → `mostrador` → `salida`.
- Para los workers: Path con TransferNodes entre `almacen` y `mostrador` (worker_bodega) y entre `mostrador` y `salida` (worker_mostrador).
Reglas: no cambies propiedades, procesos, estados, timers ni nombres existentes; no pongas símbolos; máximo 30 objetos en el modelo (cuéntalos) y 45 pasos; el modelo debe seguir corriendo. Cuando estén conectados: guarda, corre Experiment1 solo para confirmar que abre, sube con `scripts/subir.ps1 -Rol frontend -Nota "librerias conectadas"` y libera el turno. Después el backend ajusta parámetros y lógica, y solo entonces vendrá la FASE 2 (símbolos y escenografía).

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
