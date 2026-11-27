# Evidencias — Evaluación N.º 3

Aquí va el archivo PDF con las capturas de pantalla que acreditan el
funcionamiento del CRUD web.

Cada captura muestra la URL visible en el navegador y, en la misma imagen, el
terminal con la solicitud HTTP, la ruta procesada y el código de respuesta
entregado por Django.

| # | Evidencia | Pantalla | Registro esperado en el servidor |
|---|---|---|---|
| 01 | Vista pública de bienvenida | `/` | `GET / 200` |
| 02 | Navegación entre pantallas | `/personas/` desde el menú | `GET /personas/ 200` |
| 03 | ListView | `/titulos/` | `GET /titulos/ 200` |
| 04 | DetailView | `/titulos/1/` | `GET /titulos/1/ 200` |
| 05 | CreateView — formulario vacío | `/titulos/nuevo/` | `GET /titulos/nuevo/ 200` |
| 06 | CreateView — formulario con datos | `/titulos/nuevo/` | `GET /titulos/nuevo/ 200` |
| 07 | CreateView — registro creado | vuelve a `/titulos/` | `POST /titulos/nuevo/ 302` + `GET /titulos/ 200` |
| 08 | UpdateView — formulario cargado | `/titulos/10/editar/` | `GET /titulos/10/editar/ 200` |
| 09 | UpdateView — registro modificado | vuelve a `/titulos/` | `POST /titulos/10/editar/ 302` + `GET /titulos/ 200` |
| 10 | DeleteView — confirmación previa | `/titulos/10/eliminar/` | `GET /titulos/10/eliminar/ 200` |
| 11 | DeleteView — registro eliminado | vuelve a `/titulos/` | `POST /titulos/10/eliminar/ 302` + `GET /titulos/ 200` |
| 12 | Registros del servidor | terminal | historial completo de solicitudes |

El recorrido de las evidencias 05 a 11 corresponde a un mismo registro, creado,
modificado y eliminado dentro del catálogo de títulos, de modo que la base
queda en el estado en que estaba.
