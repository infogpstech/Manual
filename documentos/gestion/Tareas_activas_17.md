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

### Implementación — MAN-UX-AUD-128-M5-COAXIAL-FIGURE-01
- Respaldo exacto M5 antes de editar: blob `4567cf12684361ed6737a382c11ee020ae505a16`.
- Se añade el diagrama comparativo extraído de la fuente PDF p.35 como `assets/images/m5_cable_coaxial_fibra_optica.webp`.
- La figura se inserta después del párrafo introductorio de identificación y antes de la descripción del cable coaxial; incluye alt descriptivo y pie.
- Se conserva el texto, las advertencias y las imágenes previas de M5. No se incorporan métodos de medición ni criterios de voltaje de la fuente.
- QA Chromium/Pages pendiente.

### Mockup y QA específico MAN-UX-AUD-128-M5-COAXIAL-FIGURE-01
- Se amplía `documentos/gestion/mockups/mockup_editorial_m5.html` con una sección «Identificación de cables» que representa el diagrama, su alt y pie.
- QA Chromium añade aserciones específicas para confirmar una única figura, carga real, alt y figcaption tanto en M5 productivo como en el mockup.
- Respaldos: mockup `3c42a233004870e362c107d947f769629290f8e4`; script `75b6b7705963fa01d8096a44435fb868f52ca783`.
- Pendiente ejecutar la nueva versión del workflow y revisar capturas M5 en móvil/escritorio.
