# Plan MAN-SRC-007A — seguridad de inmovilización y medición de IGN

1. Respaldar `modulos/modulo7.html` por blob inmutable `8ac8fe0ca9f78870658c39dcb9a04c676f84359b`.
2. Corregir únicamente la frase de corte de motor de arranque en M7 §7.1 y el término ambiguo «Puntee» en M7 §7.3.
3. Mantener intactos los valores ON/START, diagramas y demás procedimientos pendientes de validación OEM.
4. Comparar el diff con el respaldo y revisar coherencia con M7 §7.5.
5. Validar balance de etiquetas y anclas internas.
6. Actualizar tarea, Beta, changelog y checkpoint. No afirmar pruebas eléctricas ni OEM.


## Cierre (2026-12-06)
1. Respaldo M7: `8ac8fe0ca9f78870658c39dcb9a04c676f84359b` — registrado.
2. Precisión del bloqueo de arranque y medición IGN: implementada en `cf2a767fac2106e3f84c4ecfc9d7cf5e65b9d567`.
3. Diff focalizado: PASS; no se alteraron valores ON/START, diagramas ni otros procedimientos.
4. Tareas, Beta, changelog, auditoría y checkpoints: actualizados.
5. Estado: COMPLETADA para corrección textual. Validación OEM, medición y Beta visual desplegada pendientes.
