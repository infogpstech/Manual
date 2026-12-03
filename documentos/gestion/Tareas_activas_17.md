# Tareas activas — continuación 17

## MAN-UX-AUD-128-M5-COAXIAL-FIGURE-01 — incorporar diagrama fuente coaxial/fibra
- Fecha: 2026-12-03.
- Prioridad: P1 editorial/recursos.
- Estado: AUDITORÍA COMPLETADA; IMPLEMENTACIÓN EN CURSO.
- Rama: `redesign/manual-ux-2026-11-30`.
- Archivo destino: `modulos/modulo5.html`, sección «Identificación de Cables».
- Hallazgo: M5 contiene texto descriptivo de cables coaxiales, fibra óptica y cables eléctricos comunes, además de fotos de arneses; falta el diagrama comparativo coaxial/fibra presente en la fuente.
- Fuente: `documentos/fuentes/Manual Borrador.pdf`, página 35, blob SHA `2fb4f9e24421a53108803d5e1a4c140c560a8def`; la misma fuente se usó en extracción run 47031072302.
- Implementación: extraer el diagrama comparativo como activo independiente en `assets/images/`, añadirlo en M5 después del párrafo introductorio y antes de la descripción de cable coaxial; añadir alt y pie descriptivos.
- No reescribir texto, no añadir compatibilidades por modelo ni procedimientos eléctricos.
- Higiene y limpieza ya cubiertas en M4 4.4.5 y M6 6.4; no duplicar.
- Métodos de voltaje de la fuente (probador incandescente/brillo) no se importan sin validación técnica específica.
- Respaldo exacto M5 y artefacto gráfico: pendiente de crear antes de editar.
- QA: Chromium 360/390/768/1366, imágenes/alt, overflow, Pages.
- Beta posterior al despliegue no bloquea.
