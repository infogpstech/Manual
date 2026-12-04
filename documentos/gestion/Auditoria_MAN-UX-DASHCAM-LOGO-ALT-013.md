# Auditoría — MAN-UX-DASHCAM-LOGO-ALT-013

- Fecha: 2026-12-04.
- Rama: `redesign/manual-ux-2026-11-30`.
- HEAD auditado: `2c4fdf49472ec5b2e7234bfa8a872db09f19315e`.
- Alcance: corrección del texto alternativo del logotipo Tracklink publicado en M12. No incluye sustituir la imagen, cambiar el diseño ni resolver el formulario con datos personales de M12 (MAN-UX-DASHCAM-PII-012).

## Evidencia y hallazgos

1. `modulos/modulo12.html`, línea 117: la imagen `../assets/images/dashcam_f13fc07518582860.webp` tiene un `alt` que reproduce parte del texto «Consideraciones finales», no la identidad visual representada.
2. El archivo fuente `Dashcam_JC371_Manual_v2.docx_media/image32.png` mide 270×35 px y su SHA-256 es `f13fc07518582860f2376508b5576db52c853e3b2ac109a9b2ba08082191249e`. La inspección visual confirma que representa el logotipo TRACKLINK.
3. `image33.png` también mide 270×35 px, pero tiene SHA-256 distinto (`47535d446e3e004aa0b6199c10f77ff620a5ed27849f29c558657454e6dabe37`) y no tiene referencia en M12. No se sustituye la imagen publicada ni se declara cuál variante es la oficial sin confirmación de marca.
4. El resto del HTML M12 no requiere cambios para esta corrección.
5. El formulario `dashcam_82ecc4246868fd65.webp` conserva datos legibles y permanece bloqueado por MAN-UX-DASHCAM-PII-012. No se modifica ni se vuelve a publicar en esta tarea.

## Riesgo e impacto

- Impacto: lectores de pantalla reciben actualmente una descripción ajena al logotipo.
- Dependencias: ninguna funcional para corregir el alt; la selección de variante oficial de logotipo queda fuera de alcance.
- Cambio mínimo: reemplazar exclusivamente el valor de `alt` por `Logotipo Tracklink.`.

## Respaldo

- Respaldo exacto previo a cambios: blob de `modulos/modulo12.html` `3b8b18632e4621cbaebe9a1a3ca3a4046a946c4e`.
- No se versiona una copia temporal.

## Criterios de aceptación

- La ruta y bytes de la imagen permanecen sin cambios.
- El `alt` identifica correctamente el logotipo y no contiene texto del contenido circundante.
- Diff limitado al atributo `alt` y a los registros de gestión.
- HTML balanceado, QA responsive/navegación/axe y Pages revisados tras la implementación.
