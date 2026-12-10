# Contrato de nombres y dueños de archivos (fuente única)

## Dueños de archivos del .simproj (`simio/drogueria/`)
Hallazgo al convertir (Simio 15.240, Personal Edition): el `.simproj` guarda **un archivo por modelo**, y cada archivo
contiene juntas la lógica y la Facility de ese modelo. Los archivos están codificados (no son XML legible), así que
Git los trata como binarios: se combinan por archivo, nunca por línea. La división es por **modelo**:

| Archivo o carpeta | Dueño | Contenido |
|---|---|---|
| `drogueria.Files/Models/nifedipino/` | backend | modelo Nifedipino (lógica + Facility) |
| `drogueria.Files/Models/acetaminofen/` | backend | modelo Acetaminofén |
| `drogueria.Files/Models/hioscina/` | backend | modelo Hioscina |
| `drogueria.Files/Models/ModelEntity/`, `Source/`, `Sink/`, `BasicNode/`, `Connector/`, `TransferNode/` | backend | definiciones de entidad y objetos usados |
| `drogueria.Files/ViewInfos/<modelo de backend>_*` | backend | vista y experimentos de esos modelos |
| `drogueria.Files/Models/presentacion/` | **frontend** | modelo nuevo de presentación: instancias de los 3 modelos de familia + animación |
| `drogueria.Files/ViewInfos/presentacion_*` | **frontend** | vistas guardadas y cámara de la presentación |
| `drogueria.Files/Data/` (Geometry, Textures, Thumbnails) | frontend | símbolos 3D y texturas |
| `drogueria.simproj` | compartido | índice del proyecto; se reescribe en cada guardado (ver abajo) |
| `drogueria.Files/Results/` | nadie (no se sube) | resultados de corridas; se regeneran |

**Por qué un modelo `presentacion`:** la Personal Edition no permite *Load Library*, pero sí usar dentro del mismo
proyecto un modelo como objeto de otro. `presentacion` coloca instancias de los modelos de familia sin tocar sus
archivos. Límite de la licencia: 5 modelos (ModelEntity + 3 familias + presentacion = 5), 30 objetos y **45 pasos
por modelo**.

**Alcance de `presentacion` (2026-12-09, decisión del equipo):** las tres familias juntas suman 73 pasos
(Acetaminofén ≈ 22, Hioscina + Nifedipino = 51), así que Simio no deja guardar. `presentacion` contiene **una sola
instancia de `nifedipino`** (el caso más contrastante: 52 % → 1 % de días agotado). Las otras dos familias se
reportan con tablas de resultados, sin animación. Dos instancias ya superan 45 pasos.
Dueño temporal de `presentacion`: backend (el PC frontend es de solo lectura por la misma licencia).
Contenido: Status Label `inventario`, Status Label `escenario` y Status Plot de `inventario`, leídos de los
estados/propiedades públicos de `nifedipino`. Corrida interactiva fijada en 4768 h (Run Length).

**`drogueria.simproj`:** cada guardado lo reescribe. Si en un `git pull` hay conflicto solo en este archivo, se
conserva la versión propia (lo hace `scripts/subir.ps1`). Si alguien **agrega o borra un modelo**, eso sí va con turno.

Proyecto Simio: `simio/drogueria/` (.simproj). Modelos: **nifedipino**, **acetaminofen**, **hioscina** (uno por familia clase A).
Unidad de tiempo: **horas de atención** (16 h/día, 7:00–23:00). R = 112 h (7 días), L = 32 h (2 días). Duración de corrida: 4.768 h (298 días).

## Datos de entrada (de `data/entradas/Bondad_ajuste_Simio.xlsx`)
| Familia | Tiempo entre llegadas de clientes | Prueba |
|---|---|---|
| Acetaminofén 500 mg | `Random.Gamma(0.811, 12.571)` h | K-S y χ²: no se rechaza |
| Nifedipino 30 mg 24 h | `Random.Exponential(97.89)` h | K-S paramétrico p = 0,5428 (no rechaza); χ² p = 0,04151 (rechaza al 5 %): evidencia mixta, n = 22 |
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
| `clientes` | Source | Llegada de clientes (Exponencial 97,89 h en nifedipino) |
| `TransferNode1`, `Input@mostrador`, `Output@mostrador`, `Input@salida` | Transfer/Basic Node | Nodos de enlace (nombres de Simio) |
| `Path1` (clientes → mostrador), `Path2` (mostrador → salida) | Path | Recorridos |
| `mostrador` | Server | Venta. Processing Time = propiedad `tserv` (horas; PROVISIONAL 0 hasta tener estudio de tiempos) |
| `salida` | Sink | Salida del cliente; aquí se descuenta el inventario (`salida_Entered`) |

Verificación del backend (Export Details, `data/resultados_simio/nifedipino_config.csv`): con `tserv`=0 los resultados no cambian (Fill rate 47,82 Actual / 95,95 Propuesta). El CSV no trae el nombre de cada respuesta; `config.json` las identifica por `Posicion` (orden alfabético: FillRate 0, InventarioProm 1, P1 2, PctDiasAgotado 3, Pedidos 4, VentasPerdidas 5).

## Flujo físico de pedidos (nifedipino)
El proceso `revision` decide el pedido (Actual: inventario <= umbral y azar < prob_deteccion; Propuesta: política R,S), suma `entransito` y crea una entidad que viaja `proveedor` (32 h) → `recepcion` → `registro_aliaddo` → `almacen`/`mostrador`. En `registro_aliaddo` (After Processing) el inventario sube: inventario = inventario + entransito, entransito = 0. `source_pedidos` queda inactivo (Maximum Arrivals = 0). `prob_deteccion` del Actual = 0,29 (se fija en la fila del escenario del experimento). Tiempos de recepcion, registro_aliaddo y almacen = 0 provisional.

## Cambios
Todo cambio a este archivo va en el mismo commit que el cambio en el modelo, con el rol al inicio del mensaje.

## Cierre del modelo (versión definitiva de Nifedipino)
- Propiedad nueva `factordemanda` (Real, defecto 1): divide la media de llegadas de `clientes` (`Random.Exponential(97.89/factordemanda)`). Se controla en el Experiment1.
- `registro_aliaddo`: Processing Time = 15 minutos por lote (constante obtenida por encuesta, dato del usuario).
- `almacen`: Processing Time = 20 segundos (supuesto: tiempo de ida del cursograma como referencia de traslado/almacenamiento; documentar como supuesto).
- `recepcion` y `mostrador` (`tserv`) siguen en 0: sin dato de procedencia confirmado.
- Experiment1 ahora tiene 6 escenarios (30 réplicas c/u): Actual, Propuesta (demanda x1), Actual_25, Propuesta_25 (x1,25), Actual_50, Propuesta_50 (x1,5). `prob_deteccion` = 0,29 en los Actual y 0,16 en los Propuesta (no se usa en Propuesta); `escenario` 0/1. El defecto de la propiedad `prob_deteccion` (0,27) NO se usa: manda la fila del Experiment.
- Resultados: `data/resultados_simio/nifedipino_final_6esc.csv`; análisis en `analisis_final_v2/` (validación) y `analisis_6esc/` (sensibilidad de demanda).
