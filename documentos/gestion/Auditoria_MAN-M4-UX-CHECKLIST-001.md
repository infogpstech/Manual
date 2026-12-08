# Auditoría — MAN-M4-UX-CHECKLIST-001

## Hallazgo
M4 contiene un checklist canónico post-instalación de cinco bloques y 27 puntos. Al final del bloque de higiene vuelve a enumerar los cinco puntos de limpieza del bloque 5, generando duplicación. En el bloque de componentes, «oculta» se presentaba como condición general para unidad GPS y relés, aunque el registro maestro exige ubicación conforme al procedimiento aprobado y acceso para mantenimiento.

## Corrección aplicada
- Se sustituyó la lista repetida por una remisión al bloque 5 del checklist único.
- Se ajustó la ubicación de unidad GPS y componentes según procedimiento, instalación, protección y aseguramiento, sin convertir ocultamiento en regla universal.
- La recomendación específica de soldadura del micrófono permanece pendiente de cotejo directo de fuente; no se generaliza ni se inventa un procedimiento.

## Verificación
Cambio estático aplicado en `modulos/modulo4.html`; QA Chromium pendiente.
