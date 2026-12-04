# Auditoría MAN-UX-SEM-082 — relaciones ARIA de acordeones

Fecha: 2026-12-04  
Rama: `redesign/manual-ux-2026-11-30`  
HEAD auditado: `20342197ad3ecf205f778d413166f44fb9c2603c`

## Alcance
Validar en Chromium la relación entre los botones acordeón y sus paneles en M6, M7 y M10, sin modificar HTML ni JavaScript de producción.

## Hallazgos estáticos
- M6: 7 acordeones y 7 paneles con ID.
- M7: 5 acordeones y 5 paneles con ID.
- M10: 5 acordeones y 5 paneles con ID.
- Los tres módulos conservan adyacencia botón/panel; los IDs presentes permiten asignar `aria-controls`.
- `main.js` establece `aria-expanded` inicial, asigna `aria-controls` cuando el panel tiene ID y actualiza el estado al alternar el acordeón.
- La verificación estática no demuestra que los 17 pares queden correctamente asociados en DOM ni que `aria-expanded` cambie en ejecución.

## Brecha
El harness no recorre los acordeones de estos tres módulos ni comprueba asociación, unicidad de IDs, tipo de botón y transición de estados.

## Alcance autorizado
Añadir al harness Playwright una prueba runtime para los 17 acordeones de M6/M7/M10:
- `button.type=button`.
- ID de panel no vacío y único.
- `aria-controls` igual al ID del panel adyacente.
- `aria-expanded` sincronizado con clase `active` y apertura/cierre.
- Alternar cada acordeón y restaurar su estado inicial.

Sin cambios productivos.


## Implementación del test runtime (2026-12-04)
- Respaldo exacto no versionado del harness: blob `3e8a9f46013460b669b8c819b75c7e195d293519`.
- Se añade recorrido Chromium de M6/M7/M10 (17 acordeones): tipo de botón, panel adyacente, ID no vacío/único, `aria-controls`, `aria-expanded` inicial y transiciones abrir/cerrar/restaurar.
- No se modifica código productivo. Code Review y QA completo pendientes.


## Cierre de MAN-UX-SEM-082 (2026-12-04)
- Code Review favorable: cambio limitado al harness Playwright; no se modifica HTML, CSS ni JavaScript productivo.
- Run `47431552425`: navegación/teclado 200/200 PASS. Los 17 acordeones de M6/M7/M10 cumplen `type=button`, ID único, `aria-controls` correcto, estado `aria-expanded` sincronizado y alternancia abrir/cerrar con restauración.
- Responsive 84 ejecuciones PASS/0 incidencias. Axe 26 escaneos, 0 violaciones/0 fatales; incomplete en M2/M7/M8/M10/M12 mantiene status REVIEW para evaluación manual adicional.
- Resultado: MAN-UX-SEM-082 COMPLETADA.
