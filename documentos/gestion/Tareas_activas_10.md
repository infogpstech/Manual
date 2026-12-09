# MAN-M4-CONTENT-ORDER-004 — verificación visual y QA

- Fecha: 2026-12-09.
- Rama: `redesign/manual-ux-2026-11-30`; base protegida `main` sin modificaciones.
- Estado: contenido y orden implementados; test focalizado actualizado; reejecución pendiente.
- Fuente: `documentos/fuentes/manual/manual.html`, página 37 y páginas 40–52.

## Hallazgo de QA
El test `m4-visual-layout.cjs` esperaba el título antiguo `4.4.5. Higiene y limpieza`. La auditoría de fuente y el HTML actual establecen que el bloque de p.37 debe ir después de cables especiales y antes del ensamble, con el encabezado «Higiene y limpieza durante y después de la instalación». La implementación vigente es correcta; la expectativa del test estaba desactualizada.

## Cambio
- El test ahora comprueba el título actual y el orden DOM: cables sensibles → higiene/limpieza → ensamble.
- Se mantienen las comprobaciones del aviso amarillo de calibre, figuras estáticas, imágenes, secuencia y responsive.
- No se modificó `modulos/modulo4.html`.

## Pendientes
- Reejecutar QA focalizado M4 en 7 viewports.
- Localizar el recurso original de la secuencia fotográfica de página 51; no sustituirlo por imágenes aproximadas.
- Continuar el cotejo visual de M4 con páginas 37 y 40–52.

## Respaldo
- Test previo: `f74d39057a2014432054e1b35dc750aa9075713d`.
- Auditoría: `Auditoria_MAN-M4-CONTENT-ORDER-004.md`.
- Plan: `Plan_MAN-M4-CONTENT-ORDER-004.md`.
