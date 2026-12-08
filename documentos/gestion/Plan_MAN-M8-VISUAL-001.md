# Plan visual M8 — MAN-M8-VISUAL-001

1. Comparar páginas 109–115 con el HTML de M8.
2. Confirmar que los tres bloques de advertencia conservan su icono y jerarquía.
3. Mantener rojo en las advertencias que protegen el sistema eléctrico o el instrumento; no replicar el rectángulo azul vacío de la página 115.
4. Ejecutar Chromium en siete viewports y guardar capturas.
5. Cerrar si hay tres iconos cargados, proporción natural, cero overflow y cero errores.

No agregar figuras de relleno ni inventar contenido para el rectángulo vacío de la fuente.


## Ajuste de QA — 2026-12-08

- La primera ejecución midió los iconos en paneles cerrados y no es válida para evaluar dimensiones.
- Se añadió expansión explícita de los cuatro acordeones y aserciones de ancho/alto visibles; re-test pendiente.


## Resultado válido — PASS

- Artifact `16201048154`; siete viewports, cuatro acordeones expandidos, tres iconos visibles y proporcionales, cero overflow.
- La primera ejecución se descartó por medir paneles cerrados; la segunda ejecución corrigió ese defecto de prueba y cumple los criterios.
- Tarea cerrada.
