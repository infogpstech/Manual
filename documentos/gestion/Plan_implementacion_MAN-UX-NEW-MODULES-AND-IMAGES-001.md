# Plan de implementación — nuevas tareas editoriales, módulos y recursos gráficos
Fecha: 2026-12-03
Rama: redesign/manual-ux-2026-11-30
Base protegida: main (NO MODIFICAR).

## Fase 0 — terminar extracción de fuentes en curso
1. Corregir el integrador `scripts/integrar_imagenes_seguridad_m3.py` que bloquea run 47129713277.
2. Auditar M3 y la ubicación real de la secuencia de encendido; adaptar el ancla a la estructura vigente, sin mover contenido no relacionado.
3. Ejecutar py_compile y workflow completo; comprobar extracción TXT/medios, inventario, idempotencia de todos los integradores y artefactos.

## Fase 1 — extraer y cotejar fuentes de fabricantes
1. Usar DOCX como fuente primaria para extraer texto e imágenes embebidas; usar PDF para contrastar paginación, diagramas, notas y calidad visual.
2. Calcular hashes SHA-256 de imágenes extraídas y deduplicar medios idénticos; cuando dos imágenes difieran, comparar visualmente antes de decidir si son variantes.
3. Construir una matriz fuente → sección propuesta → afirmación técnica → página/figura.
4. Separar lo común ya documentado en el manual de los pasos específicos de ST-907 y JC371.
5. No escribir módulos hasta completar auditoría de fuente y revisión de duplicados.

## Fase 2 — auditoría y edición editorial
1. Buscar el bloque «Configuración vía SMS (ejemplos estándar)» y variantes de comandos AT/APN/servidor/frecuencia o consulta interna GPS en todos los módulos y recursos de texto.
2. Confirmar cada ocurrencia y dependencias antes de retirar; conservar el resto del proceso de instalación.
3. Buscar la frase exacta lock/unlock y retirar solo esa ocurrencia; preservar todas las demás menciones.
4. Crear respaldos exactos de cada archivo antes de edición y documentar hashes.

## Fase 3 — imágenes y layout
1. Medir dimensiones nativas y CSS efectivas de los cuatro infográficos frente a `m1_inspeccion_de_vehiculo_5.png`.
2. Determinar consumidores del formulario M1/M3; reemplazar por el WebP canónico conservando tamaño de presentación; no borrar archivo con consumidores.
3. Medir altura de `m3_pedal_freno_arranque.webp` y normalizar giro de llave/testigos y `m1_inspeccion_de_vehiculo_7.png` sin deformar.
4. Poner imágenes 21/22 en fila conservando tamaño actual; en móvil usar contenedor con scroll accesible si es necesario.
5. Validar a 390 px y escritorio, sin overflow de página ni imágenes rotas.

## Fase 4 — nuevos módulos
1. Crear módulo de GPS de respaldo ST-907: explicar separación respecto a unidad principal y alimentación constante/segura conforme al requisito del responsable; cotejar límites y detalles de conexión con la fuente OEM.
2. Crear módulo Dashcam JC371 con instrucciones y figuras verificadas contra manual.
3. Evitar repetir contenido común: usar referencias a procedimientos existentes y mantener el alcance propio de cada dispositivo.
4. Asignar imágenes solo tras verificar su origen, relevancia, calidad y hash; no duplicar archivos idénticos.

## Fase 5 — revisión y cierre
- Code Review completo; diff contra respaldos; validación HTML/CSS/IDs/alt y enlaces.
- Chromium responsive/escritorio, navegación y teclado, axe-core, pruebas de Pages y revisión visual de capturas.
- Actualizar tarea, auditoría, plan, changelog y checkpoint por commit.
- No marcar como completada ninguna tarea hasta superar sus pruebas; Beta y limitaciones OEM se documentan explícitamente.


## Auditoría de fuente completada — 2026-12-03
La extracción y cotejo de GPS Tracker ST-907 y Dashcam JC371 ya se realizaron. Ver `documentos/gestion/Auditoria_MAN-UX-ST907-JC371-SOURCES-001.md` y los planes separados M11/M12. DOCX se adopta como fuente primaria de medios y PDF para cotejo de paginación/figuras; se evitan duplicados exactos y perceptuales. M12 queda bloqueado para publicación hasta resolver la discrepancia de ubicación del parabrisas; M11 no debe inventar distancias, fusibles ni recorrido que la fuente no especifica.
