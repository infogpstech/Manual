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
