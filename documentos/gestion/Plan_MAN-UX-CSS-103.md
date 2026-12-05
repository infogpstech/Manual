# Plan — MAN-UX-CSS-103

**Rama:** `redesign/manual-ux-2026-11-30`  
**Base protegida:** `main` (NO MODIFICAR).

1. Integrar Stylelint temporal en el workflow HTML5, sin package.json ni dependencia de producción.
2. Aplicar únicamente reglas semánticas objetivas definidas en `Auditoria_MAN-UX-CSS-103.md`; omitir formato, orden e indentación.
3. Ejecutar workflow en la rama de trabajo y revisar el reporte.
4. Si hay defectos reales, crear respaldo exacto de `style.css`, corregir solo esos defectos y comparar contra el backup. Si no hay, mantener producción intacta.
5. Code Review de config, workflow y resultados.
6. Actualizar Plan UX013, tarea, auditoría, changelog y checkpoint.
7. UX013 seguirá abierta por lector de pantalla y pruebas físicas Beta, aunque CSS automatizado quede completado.


## Corrección requerida tras primer CI
- Capturar stdout y stderr en archivos separados; interpretar el JSON desde el primero que contenga un documento válido.
- Si ningún canal contiene JSON válido, fallar el step.
- Propagar el código de Stylelint y los errores de análisis del reporte; nunca ocultar un error de parser con el exit code del linter.
- Reejecutar el workflow y revisar el conteo real de warnings/errores.
