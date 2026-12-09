# Estado del modelo

Turno actual: frontend
Desde: 2026-12-09 14:28

## Pedidos al frontend
- NO EMPEZAR (modelo en ampliación por el backend). Antes decía: LISTO PARA CODEX. El backend ya dejó en `nifedipino` el Server `mostrador` (tserv), Path1, Path2 y nodos, verificado por CSV. Falta solo el diseño. Pedido de diseño sobre `nifedipino` (toma el turno y haz commit):
  1. Ya existe la lógica (ver tabla de objetos en el contrato). Solo reubica/alinea los objetos y ajusta la longitud de los Paths; no cambies nombres ni `tserv`.
  2. No tocar procesos, estados, timers ni propiedades existentes (InvInicial, umbral, prob_deteccion, probpromocion, nivels, unidadcompra, escenario). Mantener nombres `clientes`, `mostrador`, `salida`.
  3. Poner símbolo a servidor, source, sink y modelos (todo con símbolo) y hacer la escenografía con formas (mostrador, estante, puerta, piso) para que el proceso se vea como una droguería.
  4. Verificar corriendo Experiment1 que los resultados siguen igual (Fill rate ≈ 47,8 Actual / 95,9 Propuesta) y subir con `scripts/subir.ps1 -Rol frontend`.
  5. Respetar el límite de Simio SPE: 45 pasos y 30 objetos por modelo.
- Estado actual de `presentacion`: borrador técnico (una instancia de `nifedipino`, límite de 45 pasos). No es entrega.

## Pedidos al backend
- (vacío)

## Bitácora
| Fecha | Rol | Nota |
|---|---|---|
| 2026-12-09 | backend | Entorno creado; script de validación probado con un CSV real de Simio |
| 2026-12-09 | backend | Modelo convertido a .simproj (Simio 15.240); dueños de archivos definidos por modelo |
| 2026-12-09 | backend | prob_deteccion de nifedipino 0,16 -> 0,2 (propiedad y escenario Actual); 30 réplicas: Actual 49,4 % días agotado, P1 40,1 |
| 2026-12-09 | backend | Modelo `presentacion` con una instancia de nifedipino (3 familias = 73 pasos > límite 45); alcance acordado con el usuario |
