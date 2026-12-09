# Contrato de nombres y dueños de archivos (fuente única)

## Dueños de archivos del .simproj
Pendiente: Claude la completa al convertir el modelo. Hasta entonces nadie edita el modelo.

| Archivo o carpeta | Dueño |
|---|---|
| (pendiente) | |

Proyecto Simio: `simio/drogueria/` (.simproj). Modelos: **nifedipino**, **acetaminofen**, **hioscina** (uno por familia clase A).
Unidad de tiempo: **horas de atención** (16 h/día, 7:00–23:00). R = 112 h (7 días), L = 32 h (2 días). Duración de corrida: 4.768 h (298 días).

## Datos de entrada (de `data/entradas/Bondad_ajuste_Simio.xlsx`)
| Familia | Tiempo entre llegadas de clientes | Prueba |
|---|---|---|
| Acetaminofén 500 mg | `Random.Gamma(0.811, 12.571)` h | K-S y χ²: no se rechaza |
| Nifedipino 30 mg 24 h | `Random.Exponential(97.89)` h | K-S y χ²: no se rechaza |
| Hioscina 10 mg | `Random.Exponential(87.37)` h | K-S y χ²: no se rechaza |
Tamaño de compra: `Random.Discrete` por familia (hoja *Tamaño compra*). Tiempo de servicio: **pendiente** (estudio de tiempos).

## Estados y propiedades del modelo (dueño: backend)
| Nombre | Tipo | Uso |
|---|---|---|
| `inventario` | estado real | unidades en estante |
| `escenario` | propiedad | 0 = Actual (política empírica), 1 = Propuesta (R,S) |
| `umbral`, `prob_deteccion` | propiedades | regla empírica de pedido del escenario Actual |
| `probpromocion` | propiedad | solo acetaminofén |
| `tokenpedido.lote` | estado de token | tamaño del pedido en curso |
| `cierressemana` | Timer | revisión periódica cada R |

## Respuestas del experimento (Experiment1, 30 réplicas; dueño: backend)
`PctDiasAgotado`, `P1`, `InventarioProm`, `Pedidos`, `FillRate`, `VentasPerdidas`.
Escenarios: **Actual** (`escenario = 0`) y **Propuesta** (`escenario = 1`). Estos nombres de escenario deben coincidir con `backend/config.json`.

## Objetos de Facility (nombre: backend; posición y aspecto: frontend)
Al abrir el modelo, el backend completa esta tabla con los nombres exactos que existan. El frontend no cambia nombres.
| Objeto | Clase | Representa |
|---|---|---|
| (completar) | Source | Llegada de clientes de la familia |
| (completar) | Server / Sink | Venta / salida |

## Cambios
Todo cambio a este archivo va en el mismo commit que el cambio en el modelo, con el rol al inicio del mensaje.
