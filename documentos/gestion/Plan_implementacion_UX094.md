# Plan UX094 — cotejo actualizado de herramientas y preparación logística M5

**Tarea:** MAN-SRC-011-G-TOOLS  
**Fase:** auditoría de contenido y seguridad  
**Rama:** `redesign/manual-ux-2026-11-30`  
**Commit base:** `482769e624233b47a45e31ae1e1f7e8905dd4f7f`

## Fuentes
- Parte I DOCX blob `49f85292df0ae2eabe6e7ec538f9025ef462ce84`; texto extraído SHA-256 `c3d43a71bc9890c220b361665e502fcb41e5ddff4d2c7d476add07c59d9900b6`.
- Artifact 15602995648; ZIP SHA-256 `a0a66e1644477cd272bea430ed4e591263d592e7c645402b8115e5c8051e34a4`.
- M5 blob `1cf9ad6ae0aaf4e52c698738e7e3456d48fa2ca7`, líneas 31–180 y 184–300.

## Hallazgos
- M5 sí contiene una sección básica de multímetro (líneas 58–68); se corrige el registro anterior que la describía como ausente. La cobertura sigue siendo parcial.
- El texto fuente propone medición de corriente desde batería y sondeo/pinchado de conductores, pero no define condiciones de seguridad suficientes. No trasladar esos pasos.
- El probador de línea tiene explicación general; las advertencias del probador incandescente no están integradas claramente en la sección de herramienta. M5 sí contiene cautelas posteriores sobre SRS, cables sensibles y CAN.
- «Otras Herramientas» contiene imágenes de ratchet/juego de llaves y pinza de corte sin explicación individual.
- «Otros materiales utilizados» está vacío; no se localizó checklist logístico desarrollado.

## Decisión
No modificar M5 hasta completar auditoría global. No añadir procedimientos de medición, sondeo, continuidad o uso de probador incandescente sin aprobación técnica/OEM. No inventar listas de materiales.

## Verificaciones
Cotejo estático de M5 líneas 31–180 y 184–300 con el texto extraído de Parte I. Sin cambios funcionales; no aplican pruebas eléctricas ni Code Review de código.

## Pendientes
- Confirmar inventario aprobado de materiales y checklist logístico.
- Validar la descripción de otras herramientas y límites de uso.
- Resolver con responsable técnico el alcance permitido de multímetro y probador de línea.
- Mantener bloqueada la edición funcional M5 hasta cerrar auditoría global.

## Resultado
Cotejo actualizado y discrepancia histórica corregida. M5 permanece sin cambios. Plan y registros de gestión actualizados.
