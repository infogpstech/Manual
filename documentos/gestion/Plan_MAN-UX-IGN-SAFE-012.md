# Plan — MAN-UX-IGN-SAFE-012

Fecha: 2026-12-04  
Rama: `redesign/manual-ux-2026-11-30`  
HEAD auditado: `b247a8d5a89d1bf99cf2d1e2d16d937b083487d1`

1. Auditar M7 §7.2.3 y contrastar con DOCX Parte IV §6.2, párrafos 214–219: completado.
2. Respaldar `modulos/modulo7.html`: completado.
3. Sustituir únicamente la prueba de corte por una advertencia de verificación no invasiva con documentación OEM y escalamiento si persiste la duda.
4. Comparar el diff con el blob de respaldo; verificar que el resto del contenido no cambia.
5. Ejecutar QA Chromium responsive, navegación/teclado, axe-core y Pages.
6. Registrar el resultado y el checkpoint. No cerrar la tarea global de métodos de apagado: los procedimientos OEM específicos siguen bloqueados.


## Cierre
- Corrección aplicada solo al párrafo de M7 §7.2.3; diff +2/-2 líneas.
- QA `47349228619` SUCCESS: responsive 84/84, navegación SUCCESS, axe 0 violaciones/0 críticos-serios; M7 mantiene 1 incomplete por iframe externo.
- Pages `47349227199` SUCCESS. No se afirma reproducción ni accesibilidad global completa.
