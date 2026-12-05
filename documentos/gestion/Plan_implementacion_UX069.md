# Plan UX069 — idempotencia del integrador de imágenes M5

**Tarea:** MAN-UX-TOOLS-IMG-001-IDEMPOTENCY  
**Rama:** redesign/manual-ux-2026-11-30

## Hallazgo
El integrador bloquea cuando BLOCK5_NEW o NEW_WIRE ya existen, aunque ambos estén presentes en el estado final correcto y publicado.

## Cambio mínimo
- Si ambos bloques nuevos aparecen exactamente una vez, comprobar que cutter, crimpadora corregida, pelacables nuevo y grupo restante están en las posiciones esperadas, sin duplicados; validar IDs, referencias y alt; terminar con código 0 sin escribir ni crear commit.
- Si solo uno de los bloques aparece o el estado final no coincide, bloquear para revisión manual.
- Si ninguno aparece, conservar el flujo de integración original y su comparación inversa.

## Pruebas
Estado original, estado final completo e integrado, estado parcial y duplicación deliberada; comprobar que el estado final no escribe ni commitea.

## Estado
Respaldo y auditoría completados; corrección implementada. Validación real pendiente.
