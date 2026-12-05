# Plan MAN-UX-ACCORDION-AUTONEXT-001 — avance automático entre paneles

1. Crear backup exacto de `assets/js/main.js` y `scripts/qa/navigation-manual.cjs` antes de editar.
2. Implementar en `main.js` una referencia al acordeón activo y un detector de intención de scroll descendente (rueda, touch y teclas de desplazamiento).
3. Abrir el siguiente acordeón solo cuando el panel activo se aproxime a su borde inferior dentro del viewport; exigir un nuevo gesto para cada avance.
4. Ignorar scroll ascendente y scroll programático de hash/history. El avance no debe modificar URL, foco ni historial.
5. Mantener paneles anteriores abiertos y conservar toggle manual; al cerrar el panel activo, cancelar su avance.
6. Actualizar `.active` y `aria-expanded` juntos; verificar que el siguiente botón y su panel estén emparejados.
7. Ampliar `scripts/qa/navigation-manual.cjs` con pruebas de no apertura prematura, avance al final, scroll ascendente, cierre manual, teclado, hash/history, móvil y escritorio.
8. Ejecutar HTML5/CSS/JS, navegación/teclado, responsive y axe; revisar resultados y Code Review.
9. Actualizar checkpoint, changelog y tarea. Commit exclusivamente en `redesign/manual-ux-2026-11-30`.

## No alcance

- No modificar el diseño visual del acordeón ni el CSS sin necesidad demostrada.
- No cerrar automáticamente paneles anteriores.
- No cambiar el menú lateral, TOC, rutas, hash, historial ni el orden de los módulos.
- No abrir paneles por clic de apertura, carga inicial o scroll programático.


## Estado de implementación
- Backup main.js: 86320c08cb439c053dff8c8008c7a2b435e1d559; backup navigation QA: ef486ce9b2154f17c2c8f1bf0814e9a63753173f.
- Main.js actualizado con control de intención de scroll y avance progresivo; no se modificó navigation.js ni CSS.
- navigation-manual.cjs ampliado con pruebas desktop/móvil, hash, foco, no cascada, cierre manual y PageDown.
- Blobs preparados: main 581d395838f54f126907b8beee23ee1f98d5afe1; QA 16575dedbcba958de622195913b01f3a254f74bc.
- Code Review y QA pendientes.


## Corrección de sincronización de hash
La primera ejecución detectó que los IDs sintéticos de acordeón se generan de forma asíncrona en navigation.js; la sincronización inicial de main.js ocurría antes. Se añade una segunda llamada a activateFromHash mediante requestAnimationFrame, después de la carga inicial, sin modificar navigation.js. Backup main.js 581d395838f54f126907b8beee23ee1f98d5afe1; nuevo blob e983d990f11afa7cbe75bfa4bbb6f64e5bc88c55. QA pendiente.


## Cierre de implementación
- Implementación y sincronización de hash completadas. Code Review favorable.
- QA HTML5/JS/CSS SUCCESS; navegación 213/213 PASS; responsive 136/136 PASS; axe 26 escaneos, 0 violaciones/0 críticas-serias, REVIEW por incomplete.
- Primera falla de hash directo resuelta con segunda sincronización en requestAnimationFrame. navigation.js y CSS sin cambios.
- Tarea COMPLETADA; sin despliegue Pages en esta ejecución.
