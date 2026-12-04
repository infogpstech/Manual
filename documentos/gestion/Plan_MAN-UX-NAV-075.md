# Plan MAN-UX-NAV-075 — foco después de navegación desde TOC

1. Revisar manejo estático de foco en `navigation.js`: completado.
2. Ampliar Playwright para verificar foco real tras navegación a otro módulo: completado.
3. Comprobar hash directo y recarga: añadido al harness.
4. Comprobar atrás/adelante y foco: añadido al harness.
5. Comprobar clic fuera sin robar foco al control seleccionado: añadido al harness.
6. Simular fallo de fetch y verificar aviso `role=status`: añadido al harness.
7. Ejecutar QA real Chromium y revisar resultados: pendiente.
8. Corregir `navigation.js` solo si el navegador demuestra un defecto; volver a ejecutar pruebas y actualizar checkpoint.
