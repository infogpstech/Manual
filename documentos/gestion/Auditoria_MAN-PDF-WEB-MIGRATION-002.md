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


## Implementación inicial — M7 §7.7 (2026-12-26)
- Fuente cotejada: PDF págs. 91–103 mediante la conversión HTML `manual.html` y las páginas `manual091.png`–`manual103.png`.
- Integrado en `modulos/modulo7.html` el acordeón 7.7 «Verificación, pruebas y cierre de la instalación», con subapartados para requisitos en norma, pruebas manuales, puesta en marcha, Orden de Trabajo y fotografías Tracklink/ControlCar, pruebas con Central de Monitoreo, protección del arnés y checklist/aceptación.
- Se integraron los criterios de las páginas 91–93 y 94–99 y 101–103. La página 100 se resuelve mediante referencia a M6 §6.6, que ya contiene reinstalación y limpieza; no se duplica el procedimiento.
- Prueba de bloqueo/inmovilización redactada con el vehículo detenido y en lugar seguro; se prohíbe ejecutarla en movimiento. La ubicación física se contrasta con la reportada en plataforma.
- Páginas 91–103 de la conversión contienen únicamente la imagen de fondo de página completa por página; no se identificaron figuras independientes para insertar en este bloque. No se añadieron capturas de página como imágenes web.
- PDF base64 accesible por GitHub: SHA `2fb4f9e24421a53108803d5e1a4c140c560a8def`, longitud devuelta 18,920,663 caracteres. No fue posible pasar ese contenido desde el conector al entorno local de extracción de imágenes en esta sesión.
- QA estático M7: siete acordeones; IDs únicos; etiquetas HTML balanceadas; enlace de M7 a `modulo6.html#m6-reinstalacion-limpieza` presente. No se modificó CSS ni JavaScript.
- QA visual real de escritorio/móvil: pendiente. No se declara aprobado el render hasta probarlo en navegador.
- Commits de M7: `f8daf2d5d5ce82ed1ce48c637a193b30b21aec36` (integración) y `3dc86aa272c00f655b8c88ae4222965856a80576` (enlace a M6).
- Siguiente revisión: cotejar M7 §§7.1–7.6 con PDF págs. 56–93; después cotejar M8 págs. 109–115 y M9 págs. 104–108.

- Ajuste de checklist posterior a la primera validación: se añadió la comprobación de encendido e indicadores de estado del GPS según la ficha técnica del modelo. Commit M7: `af9dddc3b3534e0b53edf368330c1d2f49646a09`.
