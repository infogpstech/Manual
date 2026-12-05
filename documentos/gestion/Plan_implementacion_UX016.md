# Plan de implementación UX016 — relaciones ARIA de acordeones

**Tarea:** MAN-UX-SEM-082
**Checkpoint de inicio:** MAN-CP-UX-AUD-101
**Rama:** redesign/manual-ux-2026-11-30

## Objetivo
Completar la relación aria-controls entre los botones accordion y sus paneles en M6, M7 y M10.

## Auditoría
- M6: 3/3 paneles sin ID.
- M7: 3/5 paneles sin ID; dos IDs existentes se conservan.
- M10: 3/3 paneles sin ID.
- Total: nueve IDs faltantes. Todos los botones y paneles son adyacentes.
- main.js ya asigna aria-controls si panel.id existe; no se requiere cambiar JS.

## IDs propuestos
- M6: m6-herramientas-desmontaje; m6-procedimiento-general-desmonte; m6-prevencion-danos-esteticos.
- M7: m7-identificacion-ignicion; m7-identificacion-arranque; m7-senales-push-start.
- M10: m10-grupo-vag; m10-toyota-lexus; m10-bmw-mini.

## Respaldos exactos
- M6: fd573142970e658f2b63de68368555154542631e
- M7: 6d82343050dbb4e1a5a6bff4b4219b69caa16031
- M10: 6293953f54195640450043910563b38fb8473434

## Cambios delimitados
Añadir el atributo id únicamente a los nueve div.panel que carecen de él. No modificar botones, textos, orden, estilos ni scripts.

## Pruebas
1. Confirmar nueve IDs nuevos, únicos por documento.
2. Confirmar 11 botones y 11 paneles adyacentes en total.
3. Confirmar que los nueve paneles tienen ID y que los dos IDs previos de M7 se conservan.
4. Verificar que main.js asigna aria-controls al botón previo al panel con ID.
5. Comparar diff con los tres blobs de respaldo.
6. Browser/lector de pantalla pendiente de entorno autorizado.

## Aceptación
11/11 botones asociados a su panel por aria-controls tras inicialización; nueve IDs nuevos, sin duplicados ni cambios de contenido.

## Resultado de implementación — 2026-12-01
- Se añadieron nueve IDs estables a los paneles faltantes de M6/M7/M10.
- Se conservaron los dos IDs existentes de M7.
- 11/11 botones y paneles siguen adyacentes; todos los paneles tienen ID único.
- main.js asigna aria-controls al inicializar; no se modificó JavaScript.
- Pruebas estáticas: 11/11 paneles con ID, cero duplicados.
- Browser/lector de pantalla pendiente.
