# Auditoría — MAN-M4-UX-CHECKLIST-001

## Hallazgo
M4 contiene un checklist canónico post-instalación de cinco bloques y 27 puntos. Al final del bloque de higiene vuelve a enumerar los cinco puntos de limpieza del bloque 5, generando duplicación. En el bloque de componentes, «oculta» se presentaba como condición general para unidad GPS y relés, aunque el registro maestro exige ubicación conforme al procedimiento aprobado y acceso para mantenimiento.

## Corrección aplicada
- Se sustituyó la lista repetida por una remisión al bloque 5 del checklist único.
- Se ajustó la ubicación de unidad GPS y componentes según procedimiento, instalación, protección y aseguramiento, sin convertir ocultamiento en regla universal.
- La recomendación específica de soldadura del micrófono permanece pendiente de cotejo directo de fuente; no se generaliza ni se inventa un procedimiento.

## Verificación
Cambio estático aplicado en `modulos/modulo4.html`; QA Chromium pendiente.


## MAN-M4-SOLDER-SCOPE-001 — resolución de alcance (2026-12-08)

- Se cotejó el requisito del registro maestro y se delimitó la advertencia de M4 a empalmes generales del arnés.
- Se agregó una referencia explícita al procedimiento específico de micrófono de M2 §2.3.3: conductores esmaltados con puntas estañadas, soldadura recomendada, aislamiento individual y cola de rata como alternativa condicionada.
- La excepción se limita a ese periférico/procedimiento; no constituye método universal ni contradice las recomendaciones generales de vibración del arnés.
- QA pendiente.

## Implementación MAN-M4-EDIT-001 — 2026-12-08

- Estado: IMPLEMENTADO.
- Se retiraron las referencias metatextuales a «la fuente», «el manual» y «referencia visual» en los bloques identificados, sin eliminar requisitos técnicos.
- Se cambió la redacción sobre calibre 16/22 a instrucciones directas y se actualizó el alt/pie de la figura sin modificar el recurso ni su ubicación.
- Se sustituyó «El manual recomienda no desconectar…» por una instrucción directa, conservando la condición de seguir el procedimiento OEM cuando sea necesario aislar un circuito.
- Se eliminaron las menciones «la fuente técnica contempla» de parlante, sensor de nivel de combustible y procedimiento específico del micrófono; se conservaron modelos, variantes y limitaciones.
- Se aclaró que los componentes deben quedar discretos y protegidos, pero con acceso previsto para mantenimiento y diagnóstico.
- Verificación manual: 27 imágenes antes/después; no quedan las seis expresiones metatextuales auditadas. No se movieron figuras.
- Commit: `71905757058015822ca736404d8ed2ff4b0d2a73`.
- Registro global: `documentos/gestion/Implementacion_MAN-IMPL-M4-M6-001.md`.
