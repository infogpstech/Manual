# Auditoría de inicio — MAN-PDF-WEB-MIGRATION-002

- Fecha: 2026-12-26.
- Repositorio: `infogpstech/Manual`.
- Rama: `redesign/manual-ux-2026-11-30`.
- Rama protegida `main`: no modificar.
- Fuente: `documentos/fuentes/Manual Borrador.pdf` y conversión de consulta `documentos/fuentes/manual/manual.html`.
- Plan persistente: `documentos/gestion/Plan_MIGRACION_PDF_WEB_002.md`.

## Alcance comprobado
- M1–M5: cerrados; quedan fuera del alcance.
- M6: migración de páginas 38–39 realizada en el trabajo anterior.
- M7: ya contiene los temas de instalación de páginas 56–90; se identificó como siguiente trabajo el bloque de normas y cierre de instalación de páginas 91–103.
- M8: ya contiene diagnóstico y descarga de batería; debe cotejarse con páginas 109–115.
- M9: ya contiene desinstalación/reactivación; debe cotejarse con páginas 104–108.
- M10–M12: existen como material complementario y no deben renumerarse.

## Criterio de imágenes
La conversión HTML contiene imágenes de página completa `manual001.png`–`manual115.png`. Esas páginas sirven para cotejo visual; no deben incorporarse como capturas completas cuando el diseño web requiere figuras individuales. Antes de añadir una imagen, comparar con `assets/images` y extraer el objeto fuente exacto si falta.

## Limitaciones y recuperación
El acceso binario al PDF no se ha validado en esta sesión. La conversión HTML permite consultar texto y páginas renderizadas, pero no demuestra por sí sola que se hayan extraído los objetos individuales del PDF. Se debe probar recuperación base64/materialización antes de declarar una extracción; si falla, registrar los recursos pendientes y continuar con texto verificable.

No se dispone de navegador real en esta ejecución. El QA visual de escritorio y móvil debe quedar marcado como pendiente hasta disponer de render verificable.

## Siguiente paso
Integrar en M7 el bloque de requisitos, pruebas manuales, puesta en marcha, documentación, coordinación con Central de Monitoreo, protección del arnés y checklist final, tomando PDF págs. 91–103. M6 §6.6 se utilizará como referencia para reinstalación, evitando duplicar ese contenido.
