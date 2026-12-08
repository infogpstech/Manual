# Plan — MAN-M4-UX-CHECKLIST-001

1. Retirar la lista repetida de cinco puntos y remitir al bloque 5 del checklist único.
2. Ajustar la redacción de ubicación de unidad GPS y relés/componentes.
3. Mantener sin cambios los 27 puntos, pruebas, evidencias y procedimientos restantes.
4. Ejecutar QA de navegación/estructura y revisar el módulo en Chromium.

La discrepancia de soldadura del micrófono se mantiene separada hasta cotejar el documento fuente específico.


## MAN-M4-VISUAL-001 — recuperación de figuras de página 40

1. Añadir las dos fotografías del arnés GV58LAU en una secuencia horizontal accesible.
2. Añadir el diagrama de conexiones GV300 debajo, en una fila propia a ancho disponible.
3. Corregir la proporción natural de los iconos de advertencia globales.
4. Ejecutar Chromium en siete anchos; comprobar inventario de 27 imágenes, carga, alt, orden de figuras, accesibilidad de la secuencia, tamaño del diagrama, iconos y ausencia de overflow.
5. Revisar capturas móvil/escritorio y registrar resultados.

Criterios: dos fotos juntas; diagrama debajo y ancho completo; cero recursos rotos/alt ausentes/overflow; warning icons sin deformación.


## Resultado — PASS (2026-12-08)

- QA Chromium PASS en siete viewports; artifact `qa-m4-visual-429`, ID `16198098516`.
- 27 imágenes cargadas, sin alt ausentes, sin overflow. Secuencia de dos fotos y diagrama GV300 en el orden esperado.
- Iconos de advertencia sin deformación; capturas 390 px y 1440 px revisadas.
- Criterios de aceptación cumplidos; tarea cerrada.
