# Tareas activas — continuación 33

Repositorio: infogpstech/Manual  
Rama: `redesign/manual-ux-2026-11-30`  
Base protegida: main (NO MODIFICAR).  
Fecha: 2026-12-04.

## MAN-UX-DASHCAM-LOGO-ALT-013 — corregir texto alternativo del logotipo M12
- **Fase:** corrección editorial/accesibilidad puntual.
- **Estado:** COMPLETADA para corrección y QA automatizado; lector de pantalla manual pendiente en Beta.
- **Hallazgo:** `modulos/modulo12.html`, línea 117, publica `dashcam_f13fc07518582860.webp` (logotipo TRACKLINK) con un alt que copia texto de «Consideraciones finales».
- **Requisito:** cambiar únicamente el atributo `alt` a «Logotipo Tracklink.».
- **Restricciones:** conservar la imagen y su ruta; no sustituirla por image33, cuya variante oficial no está confirmada. No modificar el formulario con datos legibles; sigue bloqueado por MAN-UX-DASHCAM-PII-012.
- **Auditoría:** `Auditoria_MAN-UX-DASHCAM-LOGO-ALT-013.md`.
- **Plan:** `Plan_MAN-UX-DASHCAM-LOGO-ALT-013.md`.
- **Respaldo exacto de M12:** blob `3b8b18632e4621cbaebe9a1a3ca3a4046a946c4e`.
- **Aceptación:** diff de M12 limitado al alt; comparación inversa, revisión de HTML/atributos y Code Review favorable; responsive, navegación, axe y Pages revisados.
- **Commit de auditoría/plan:** `f04af6f4bf53ab89bbc8a32ded8455fce2c665f5`.
- **Commit funcional:** `43c806bf43d6afc613acce30a753679831f988e6`.
- **QA:** run `47360317030` SUCCESS; responsive 84/84, navegación 156/156, axe 26 escaneos/0 violaciones/0 críticos-serios. REVIEW global por incomplete en otros módulos y M12 móvil; sin violación axe.
- **Code Review:** favorable. Diff productivo limitado al atributo alt.
- **Pendiente externo:** prueba manual de lector de pantalla en Beta. Pages no tuvo workflow asociado confirmado.

## MAN-UX-DASHCAM-PII-012 — privacidad del formulario M12
- **Estado:** BLOQUEADA por confirmación del responsable de que todos los datos son ficticios o autorización para anonimizar.
- No editar, eliminar ni redistribuir el asset mientras falte esa decisión. Mantener el bloqueo independiente de las tareas que no lo requieren.
