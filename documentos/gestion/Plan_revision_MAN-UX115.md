# Plan de revisión humana — MAN-UX115

- Fecha de inicio: 2026-12-02.
- Rama: `redesign/manual-ux-2026-11-30`.
- HEAD de inicio: `ab3060440209e3b320ce9d172728fbef0d5bf27e`.
- Evidencia base: artefacto Actions `15683977547`, run `47031072302`.
- Estado: EN CURSO.

## Objetivo

Clasificar manualmente los candidatos del comparador Word→HTML sin asumir que las coincidencias heurísticas son omisiones reales y sin incorporar contenido técnico inseguro, obsoleto, específico de modelo no verificado o que vulnere privacidad.

## Fases

### Fase 1 — Revisión contextual prioritaria (actual)
- Cotejar las Partes III, VI y VII con M1–M10.
- Clasificar cada candidato: ya cubierto, paráfrasis suficiente, omisión válida, duplicado, obsoleto/no aplicable, bloqueado por seguridad/privacidad o pendiente de evidencia.
- Registrar índice del bloque, módulo destino, justificación y decisión.
- Identificar contradicciones y contenido técnico existente que requiera corrección.
- Estado: revisión inicial de estructura completada; clasificación exhaustiva pendiente.

### Fase 2 — Validación técnica y de privacidad
- Verificar tensión, pines, fusibles, cableado y compatibilidad mediante ficha oficial de modelo/revisión exactos o responsable técnico.
- No publicar listas de vehículos no aptos ni métodos de bloqueo por marca sin evidencia OEM.
- No incorporar instrucciones para ocultar micrófonos ni impedir que personas afectadas conozcan la captación de audio.
- Exigir aviso/consentimiento y revisión de privacidad/legal antes de describir servicios de captación de audio.
- Si no existe fuente fiable, clasificar como BLOQUEADO; no inferir ni inventar.

### Fase 3 — Implementación controlada
- Definir tareas atómicas por módulo y sección.
- Auditar cada archivo, conservar su blob SHA como respaldo exacto y registrar el alcance antes de editar.
- Modificar únicamente contenido aprobado; conservar estructura, IDs, navegación y estilos no relacionados.
- Comparar el archivo contra el blob de respaldo y revertir diferencias fuera de alcance.

### Fase 4 — Code Review y pruebas
- Revisar exactitud técnica, claridad, duplicados, referencias, enlaces, estructura y accesibilidad.
- Ejecutar pruebas locales y GitHub Actions disponibles.
- Inspeccionar capturas en viewports 360/390/768/1366 cuando se modifique presentación.
- No declarar validación de navegador real, lector de pantalla ni beta si no se ejecutaron.

### Fase 5 — Cierre y continuidad
- Actualizar auditoría, registro de tareas, changelog y checkpoint en cada commit.
- Cerrar únicamente los candidatos con evidencia y pruebas.
- Continuar automáticamente con Partes I/II/IV/V y luego con tareas de imagen/tipografía que sigan abiertas.

## Criterios de aceptación

1. Cada candidato relevante tiene una decisión explícita y trazable.
2. Ningún dato OEM, pinout, procedimiento de bloqueo o compatibilidad se incorpora sin fuente verificable.
3. Ningún texto promueve captación de audio encubierta o ausencia de aviso a personas afectadas.
4. Los cambios productivos tienen respaldo, diff acotado, Code Review favorable y pruebas correspondientes.
5. El checkpoint registra el HEAD, fase, tarea, resultados, bloqueos y siguiente paso.


## Avance de implementación — Parte III (2026-12-02)
- Respaldo de `modulos/modulo3.html`: `19502593825e9f8c19fb80f87420b222a3d66760`.
- Correcciones limitadas a tres bloques del apartado de voltaje: precisión serie/paralelo, indicador del tablero/toma de encendedor y método de medición con multímetro.
- No se incorpora la recomendación fuente de mantener siempre conectada la batería; se mantiene bloqueada hasta validar un procedimiento específico del fabricante.
- Pendiente: diff contra respaldo, Code Review y workflow Chromium completo.
