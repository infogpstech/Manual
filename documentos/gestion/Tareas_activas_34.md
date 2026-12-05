# Tareas activas — continuación 34

Repositorio: infogpstech/Manual  
Rama: `redesign/manual-ux-2026-11-30`  
Base protegida: `main` (NO MODIFICAR).

## MAN-UX-DASHCAM-ALT-016 — normalizar textos alternativos restantes de M12
- **Fase:** corrección editorial/accesibilidad puntual.
- **Estado:** IMPLEMENTACIÓN APLICADA; Code Review y QA pendientes.
- **Origen:** observación pendiente de `Auditoria_MAN-UX-DASHCAM-AI-010.md`: revisar etiquetas genéricas. La tarea MAN-UX-DASHCAM-ALT-015 corrigió cinco figuras diferentes; este alcance cubre siete alts restantes.
- **Hallazgo:** siete figuras de `modulos/modulo12.html` usan alts genéricos «Ilustración relacionada con…», sin describir los elementos visibles.
- **Alcance:** corregir exclusivamente los siete atributos `alt` de las líneas 33, 39, 40, 51, 61, 80 y 115. Assets: `dashcam_f3c5dec7a4dd9960.webp`, `dashcam_50c1ba8f4a4b8043.webp`, `dashcam_d20d1cd430800cda.webp`, `dashcam_554ef4ce0cbce7b7.webp`, `dashcam_452938b3841dbf04.webp`, `dashcam_3b1b2c4f74d94abc.webp`, `dashcam_82ecc4246868fd65.webp`.
- **Requisitos derivados:** descripciones concisas basadas en inspección visual individual; no repetir instrucciones del texto contiguo; no inferir aplicación OEM, función de fusibles ni asignación de conductores; no transcribir datos del formulario.
- **Restricciones:** no cambiar imágenes, bytes, rutas, orden, estructura, estilos, contenido técnico, IDs ni otras etiquetas.
- **Riesgo separado:** la figura de formulario de línea 115 contiene valores rellenados de apariencia personal/vehicular. Parecen datos de ejemplo, pero no se ha confirmado que sean ficticios. No reproducirlos ni editar el binario; confirmar y, si corresponde, anonimizar mediante tarea independiente.
- **Respaldo exacto:** blob M12 `ca4d3f54a7c9c7bfc68d62d8b1e3b081f00bb504`.
- **Auditoría:** `Auditoria_MAN-UX-DASHCAM-ALT-016.md`.
- **Plan:** `Plan_MAN-UX-DASHCAM-ALT-016.md`.
- **Aceptación:** diff limitado a siete valores alt; assets y estructura intactos; Code Review favorable; HTML5 puntual y QA proporcional PASS.
- **Checkpoint de inicio:** commit documental `f68d20688aec8abd990f049a127d7e30e42780f0`.
- **Implementación:** siete alts sustituidos; comparación normalizada confirma cero cambios fuera de atributos alt. Assets, rutas, bytes y estructura preservados. Code Review y QA pendientes.
- **Siguiente:** aplicar correcciones, revisar diff y QA; después continuar la auditoría editorial/visual M1–M12.
