# Auditoría estática de navegación y acordeones — 2026-12-02

Rama: redesign/manual-ux-2026-11-30
HEAD auditado: bf7b7842dd0aa3ae02adbb16cb56b9142582d3a1

## Archivos revisados
index.html, modulos/modulo1.html a modulo10.html, assets/js/main.js y assets/js/navigation.js.

## Resultados
- Referencias locales href/src: 195 en 11 archivos; destinos de archivo inexistentes: 0.
- Fragmentos cruzados entre páginas: destinos inexistentes: 0. Fragmentos internos de cada página: todos resuelven a un ID existente.
- IDs duplicados: 0 en index y M1–M10.
- Acordeones: 38/38 botones usan type="button"; 38/38 tienen un panel .panel como siguiente elemento; 38/38 paneles tienen ID único.
- assets/js/main.js está incluido en los diez módulos y, en DOMContentLoaded, deriva aria-controls y aria-expanded desde el panel adyacente. navigation.js gestiona ARIA del drawer y Escape/foco según el código estático revisado.
- Toggles de navegación: 10/10 en módulos y 1/1 en index con aria-controls y aria-expanded.

## Límites
La comprobación es estática y no demuestra ejecución real, estado visual, orden efectivo de foco, compatibilidad de lectores de pantalla ni ausencia de errores de consola. Chromium local sigue bloqueado por política de la organización; no se intenta eludirlo. QA real queda pendiente de un navegador autorizado.

## Decisión
No se detectan enlaces locales rotos ni defectos estructurales estáticos que justifiquen cambios HTML/JS en esta pasada. No se modifica código ni la rama base main.
