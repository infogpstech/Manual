# Plan UX036 — ampliar criterios de tendido GPS y registro de instalación

**Tarea:** MAN-UX-EDT-141  
**Checkpoint de inicio:** MAN-CP-UX-AUD-147  
**Rama:** redesign/manual-ux-2026-11-30  
**Commit base:** 562809f8ce38682efa168a821d0979414c6b4412

## Fuente
Manual Borrador_parte VII.docx, sección 7, puntos 6 «Instalación y protección del cableado» y 7 «Instalación del dispositivo GPS»; sección 8.3 «Documentación y Orden de Trabajo».

## Archivos auditados y respaldados
- `modulos/modulo4.html`: blob SHA `d4e5876d1f2097e914269c9d26768298b7fd3f36`.
- `modulos/modulo3.html`: blob SHA `96196b4985c0036f831562b8489dd6993e2b1477`.

## Cambios delimitados
1. M4, dentro de «Ensamble del Arnés Eléctrico»: agregar subsección de tendido/protección que documente ruta próxima al arnés original, sujeción contra vibración/roce/movimiento, separación de calor/piezas móviles/bordes, prevención de aplastamiento, protección adicional y holgura de conectores.
2. M4, en la misma sección: agregar criterios de ubicación/fijación del GPS, protección frente a agua/calor/golpes, acceso futuro de mantenimiento, no interferencia, conectores asegurados y cables sin dobleces forzados.
3. M3, en «Formulario de Orden de Trabajo»: enumerar IMEI, SIM, funciones instaladas, observaciones y condiciones particulares para futuras intervenciones, conforme a Parte VII §8.3.
4. No duplicar la información de tierra/chasis ya descrita en M4 sección 13.

## Exclusiones
No añadir ubicaciones de micrófono, pinouts, valores eléctricos, métodos de bloqueo, procedimientos de prueba, datos de privacidad ni fotos de componentes sensibles. No modificar CSS, JS, imágenes, navegación, IDs existentes ni estructura fuera de los bloques delimitados.

## Verificación prevista
- Comparar contra los blobs de respaldo y confirmar que solo se agregan los tres bloques delimitados.
- Validar estructura HTML, IDs únicos, jerarquía de encabezados, listas y cierre de elementos.
- Ejecutar parser HTML y revisión estática; navegador real queda pendiente si el entorno no está disponible.
- Code Review de alcance y trazabilidad antes de marcar la tarea.
