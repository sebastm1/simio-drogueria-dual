# Estado del modelo

Turno actual: backend
Desde: 2026-12-09 14:08

## Pedidos al frontend
- NO EMPEZAR TODAVÍA. El backend termina primero la configuración paramétrica (servidores, paths, tablas, secuencias, parámetros) y la verifica con el CSV de Export Details. Cuando termine, aquí aparecerá el pedido de diseño: poner símbolos a servidores y modelos, y hacer la escenografía con formas.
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
