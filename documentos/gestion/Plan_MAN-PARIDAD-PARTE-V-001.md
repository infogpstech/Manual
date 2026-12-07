# Plan MAN-PARIDAD-PARTE-V-001 — triage de Parte V

1. Verificar el SHA Git de `Manual Borrador_parte V.docx` y el artefacto de paridad que sirve como índice.
2. Revisar los 24 bloques `POSIBLE_OMISION` uno por uno frente a M1/M2/M3/M4/M7.
3. Contrastar los bloques de prueba eléctrica, bomba de combustible, Push Start, BCM y motocicletas con los procedimientos y restricciones vigentes.
4. Revisar las imágenes fuente asociadas a candidatos sin equivalencia visual y confirmar contexto/duplicados antes de integrarlas.
5. Convertir solo omisiones confirmadas en tareas atómicas; bloquear cualquier asignación de relé o prueba sin contexto OEM suficiente.
6. Actualizar auditoría, tarea, Beta, changelog y checkpoint; ejecutar revisión focalizada y continuar con la siguiente brecha.

**Estado:** triage iniciado; sin cambios de contenido en módulos.


## Medio visual image28
- Extraer `word/media/image28.png` del DOCX Parte V, verificando SHA-256, tamaño y contexto OOXML del párrafo 246.
- Inspeccionar la fotografía y comparar con los assets actuales de M7; integrar solo si no existe equivalencia y su contexto está confirmado.


## Resultado de image28
- [x] Extraer el PNG original y verificar tamaño/SHA-256.
- [x] Inspeccionar la fotografía y comparar con los recursos de M7.
- [x] Confirmar equivalencia visual con `m7_moto_kill_switch_arnes.png`; no duplicar.
