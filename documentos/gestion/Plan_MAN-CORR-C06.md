# Plan de implementación — MAN-CORR-C06

- Fase: 3 — M2: modelos, pinout, periféricos e imágenes.
- Fecha: 2026-12-08.
- Rama: redesign/manual-ux-2026-11-30.
- Checkpoint de inicio: MAN-CP-MAN-CORR-C06-INICIO-149.

## Objetivo
Completar la fidelidad textual de los periféricos M2 con datos explícitos de las fuentes, sin inferir conexiones, requisitos legales ni procedimientos que no estén documentados.

## Secuencia
1. Respaldar exactamente modulos/modulo2.html; no versionar el respaldo.
2. 2.3.2: distinguir GV310LAU (requisito descrito) y GV300W (recomendación condicionada); restituir 2G, conector tipo F roscado, cuidado de doblez, ubicación y restricción de no ocultar antena/GPS juntos.
3. 2.3.3: incorporar rojo→pin 1 MICP y dorado→pin 2 AGND (gris/línea negra del arnés), aclarar conductores esmaltados/estañados y restaurar preferencia de soldadura y aislamiento individual, con cola de rata solo como alternativa descrita. Ajustar confidencialidad al texto fuente y a Normas_repositorio.md; retirar «representante formalmente autorizado» y «normativa aplicable».
4. 2.3.4: incorporar alimentación roja positiva y negra GND; recomendación de derivación desde arnés GPS; conservar señales blancas/azules a pines 9/10 y recomendación de soldadura/previa preparación según fuente.
5. 2.3.5: sin cambios, bloque conforme.
6. 2.3.6: cambiar «puede requerir» por «requiere» módulo adicional en temperatura y conservar configuración/asociación; no inventar conexión del arnés ni calibración.
7. 2.4: mantener en estado pendiente las afirmaciones CAN/LIN/BCM sin trazabilidad directa; no modificarlas hasta aprobación escrita.
8. Comparar diff contra respaldo; verificar que imágenes/galerías y 14 recursos se conservan; Code Review de texto, etiquetas y estructura. **Verificación estática PASS:** seis galerías, 14 figuras intactas; contenido actualizado solo en bloques definidos.
9. QA focalizado M2 PASS en 320/360/390/430/768/850/1024/1440 px: cuatro acordeones, seis galerías, 14 figuras, carga/alt, overflow y pie de temperatura. HTML5 PASS; navegación 230/230 PASS; axe M2 0 violaciones. Contraste incomplete revisado manualmente (5.47:1 y 14.82:1).
10. Actualizar auditoría, tarea, backlog, changelog y checkpoint en el commit final; limpiar respaldo.

## Aceptación
- Cada detalle técnico restaurado tiene referencia de párrafo fuente.
- Pinouts/colores y compatibilidades coinciden exactamente con la fuente.
- No se agregan requisitos legales ni métodos técnicos no documentados.
- Las 14 figuras y seis galerías permanecen intactas y responsive.
- El bloque CAN/BCM queda señalado para aprobación y no se edita sin decisión.

## Siguiente tarea
MAN-CORR-C07 — rastrear fuente/aprobación del bloque de configuración estándar sin fuente localizada.


## Cierre — 2026-12-08
MAN-CORR-C06 completada para M2. Evidencia y resultados detallados en Auditoria_MAN-CORR-C06.md y Pruebas_Beta_Manual.md. La auditoría global de otros módulos conserva su propio estado y no bloquea este cierre focalizado.
