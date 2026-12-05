# Auditoría — MAN-UX-TOOLS-IMG-001: integridad e idempotencia de imágenes M5
Fecha: 2026-12-03
Rama: redesign/manual-ux-2026-11-30
HEAD auditado: 69bb5386435cb011db53aca9ccaca47d0c5fecae
Run: 47131638220

## Hallazgo
El integrador M5 falla con «integración M5 parcial o inconsistente». Su condición de idempotencia depende de bloques HTML y encabezados anteriores que ya cambiaron por la reorganización editorial del módulo. No es seguro ajustar las anclas sin contrastar el contenido actual.

## Estado real
- M5 ya contiene el cutter bajo «Navaja o cúter», el pelacables bajo «Pelacables», la pinza crimpeadora bajo «Remachadora» y las herramientas _3/_6 bajo «Otras herramientas».
- El alt de la crimpadora ya fue corregido y describe la herramienta que aparece en la fotografía.
- La imagen original image4.jpeg de Parte II se publicó como m5_pelacables.webp; la fuente tiene SHA-256 be4bd3be4fdfb9660ebe85c850ea47cc5e0145f0fd8e72c9c5cfbf751b931708 y dimensiones 1200×1147.
- Respaldo exacto del script: blob 455a7d37a73fa51bc92f863d1fe994572e3c927d.

## Corrección
- Se reemplaza la lógica de reubicación/inserción por auditoría sin escritura.
- Se valida hash y dimensión de fuente, WebP válido, IDs únicos, CSS balanceado, cinco referencias únicas, alt exacto y sección correspondiente para cada recurso.
- No modifica M5, CSS ni assets; evita repetir una integración histórica.
- Se incorpora el script a on.push.paths y py_compile.

## Validación
- Run 47131638220: extracción, mapa e inventario, integradores M3 image16/17, image14/15, seguridad/encendido, vectoriales y formato de orden PASS. M5 falla por la condición antigua de integración parcial; artefactos no publicados.
- py_compile y nueva ejecución completa pendientes.
