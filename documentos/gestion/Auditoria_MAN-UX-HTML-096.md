# Auditoría MAN-UX-HTML-096 — cierre div sobrante M11

Fecha: 2026-12-04  
HEAD auditado: `dcd7160ad31a65f690329265f5bd1b1035d3b57e`  
Archivo: `modulos/modulo11.html`

## Hallazgo
Nu HTML Checker run `47433424179` reporta un cierre `</div>` extra en la línea 91 y tres mensajes en cascada: `main` no cerrado, cierre `</main>` sobrante y `</div>` sobrante.
El bloque #m11-conexiones cierra su `.text-block` y su `.panel`. El panel #m11-registro-pruebas cierra su `.text-block` y su propio panel. Inmediatamente después aparece un tercer `</div>` antes de `</main>`, sin contenedor abierto correspondiente.
La jerarquía exterior es `.manual-layout` > `.container` > `main`; el cierre adicional provoca la cascada del validador.

## Alcance
Eliminar exclusivamente el cierre `</div>` aislado entre el último panel y `</main>`. No alterar los cierres de paneles, contenido ST-907, tablas, figuras, scripts ni otros módulos.

## Respaldo
Blob exacto previo: `fd7af99cff8a2b56e9e419f5ad950e29017169e9`.

## Criterios
- Diff productivo de una línea eliminada.
- Nu HTML Checker deja de reportar los cuatro errores M11.
- Ningún texto ni atributo cambia.
- Repetir QA Chromium responsive, navegación y axe.


## Implementación (2026-12-04)
- Se elimina únicamente el cierre `</div>` adicional inmediatamente anterior a `</main>`. Cierres de los paneles 11.2 y 11.3 y contenedor exterior se mantienen.
- Diff productivo: una línea eliminada; respaldo `fd7af99cff8a2b56e9e419f5ad950e29017169e9`.
- QA Nu/Chromium pendiente.
