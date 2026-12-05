# Plan — MAN-IMG-GROUP-ORDER-004

Rama: `redesign/manual-ux-2026-11-30`  
Base protegida: `main` (NO MODIFICAR).

1. Registrar auditoría, evidencia de la fuente, requisitos y checkpoint de inicio.
2. Usar como respaldo exacto el blob M2 `f26444e986c28532dacdcf0010fe2d1fd0aee89d`; no versionar copia temporal.
3. Reordenar solo los dos bloques de imagen: primero `m1_modelos_de_gps_y_sus_funciones_5.png` (IMAGEN 1/2), después `m1_modelos_de_gps_y_sus_funciones_6.png` (IMAGEN 3).
4. Comparar el resultado contra el blob original y verificar que no cambien los atributos, textos, IDs, clases, estilos ni bytes de assets.
5. Code Review del orden frente a la fuente y de la ausencia de cambios colaterales.
6. QA HTML5 y workflow Chromium responsive/navegación/axe; revisar Pages si el push genera despliegue.
7. Registrar resultados en auditoría, tarea, changelog y checkpoint; continuar la siguiente revisión de grupos.

Fuera de alcance: corregir pines, colores, funciones eléctricas o contenido técnico; modificar imágenes o estilos.


## Implementación aplicada
- Orden corregido: imagen 1/2 → imagen 3.
- El resto de M2 coincide con el backup exacto al excluir los dos contenedores movidos.
- Pendiente: Code Review final y workflows HTML5/Chromium/Pages.


## Validación inicial
- HTML5 run `47524748899` SUCCESS.
- Chromium responsive/navegación/axe run `47524748894` en ejecución. Esperar resultados antes del cierre.


## Cierre — 2026-12-05
- Orden 1/2→3 implementado y cotejado con DOCX fuente.
- Code Review favorable; HTML5 SUCCESS; responsive 136/136 sin incidencias; navegación 230/230; axe 28 escaneos/0 violaciones/0 críticas-serias (REVIEW por incomplete); Pages SUCCESS.
- Tarea completada sin cambios en assets, CSS, JS ni contenido técnico.
