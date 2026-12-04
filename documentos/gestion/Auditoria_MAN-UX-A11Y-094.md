# Auditoría MAN-UX-A11Y-094 — función global openSection sin llamadas internas

Fecha: 2026-12-04  
Rama: `redesign/manual-ux-2026-11-30`  
HEAD auditado: `6eaf2665f828e2b72e214cdb85124e14bbbee74a`

## Alcance y evidencia
- `assets/js/main.js`: declara `function openSection(id)` en ámbito global y realiza apertura/desplazamiento del panel.
- `assets/js/navigation.js`: no contiene llamadas a `openSection()`; el flujo de hash tiene implementación propia.
- Se inspeccionaron `index.html`, los 12 módulos HTML y los tres scripts productivos (`main.js`, `navigation.js`, `image-layout.js`): no se encontraron invocaciones adicionales; solo la definición en `main.js`.
- La búsqueda de código de GitHub no devolvió llamadas, aunque el índice informó resultados incompletos; la conclusión se limita a los archivos runtime inspeccionados.

## Decisión
Conservar `openSection(id)` como función global de compatibilidad. La ausencia de llamadas internas no demuestra que no existan consumidores externos o integraciones que la invoquen desde fuera del repositorio. Eliminarla supondría retirar una superficie global sin evidencia suficiente de que sea privada o prescindible.

## Resultado
- No se modifica código.
- La función ya respeta `prefers-reduced-motion` y fue probada en MAN-UX-A11Y-093: `auto` con reduce y `smooth` con no-preference.
- MAN-UX-A11Y-094 se cierra mediante decisión de conservación, no mediante eliminación.
