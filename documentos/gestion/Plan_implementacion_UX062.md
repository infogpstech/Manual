
## Resultado de implementación
Se añade image4 como WebP bajo «Pela Cable», se mueve el cutter _4 bajo «Navaja o Cutter» y la crimpadora _5 bajo «Remachadora», corrigiendo su alt. _3/_6 permanecen en Otras Herramientas. Comparación inversa exacta y pruebas estáticas PASS. QA visual pendiente.
# Plan UX062 — corregir correspondencia de imágenes de herramientas en M5

**Tarea:** MAN-UX-TOOLS-IMG-001  
**Rama:** redesign/manual-ux-2026-11-30

## Auditoría
- El asset _4 muestra un cutter y se reubica bajo «Navaja o Cutter».
- El asset _5 muestra una pinza crimpeadora, no un pelacables. Se reubica bajo «Remachadora» y se corrige el alt.
- Parte II image4.jpeg es un pelacables de mangos rojos y no tiene equivalente. Se añade como m5_pelacables.webp bajo «Pela Cable o Desguarnizador».
- _3 y _6 permanecen en «Otras Herramientas».

## Respaldo
- M5: blob 9e07dc4ce1bbaefa64ef8d5db847d305a6a92fef.
- CSS: blob 36f0d49b9f61afe5a3c4707f0f3840c5525ef1ab (sin cambios).

## Aceptación
Hash fuente, WebP válido <250 KB, comparación inversa exacta del HTML, IDs únicos, referencias únicas, alt correcto y texto sin cambios; QA visual pendiente.


## Incidencia de ejecución y corrección
Run 46797573520: el script bloqueó erróneamente al detectar los bloques _4/_5 en su grupo original. No se modificó M5. La guarda ahora permite esos bloques y solo bloquea una integración parcial.


## Revalidación de idempotencia
La organización de imágenes de M5 ya está publicada; los bloques HTML originales y encabezados exactos del integrador dejaron de coincidir con el módulo. Se sustituye la lógica de inserción por auditoría de hashes, WebP, referencias, alt y ubicación por sección, sin modificar contenido productivo.
