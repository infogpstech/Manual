# Plan UX063 — verificar identidad del relé de Parte II image8

**Tarea:** MAN-UX-RELAY-IMG-002  
**Rama:** redesign/manual-ux-2026-11-30

## Auditoría
- Parte II image8.png (264×392) muestra un relé gris distinto del Bosch negro ya publicado en M7.
- El texto de la fuente enumera un relé de cinco pines para el kit de instalación.
- La fotografía no permite confirmar de forma fiable el modelo ni el número de terminales; las patas aparecen parcialmente ocultas y el marcado no es legible.

## Decisión de seguridad
No integrar la imagen ni asociarla a los diagramas 30/85/86/87/87a hasta disponer de una identificación OEM legible. No inferir pinout ni compatibilidad entre variantes.

## Próximos pasos
1. Recuperar una ficha o fotografía OEM legible del modelo representado.
2. Verificar cantidad y numeración de terminales y correspondencia con la lista de materiales.
3. Si coincide, respaldar M7, ubicar la imagen en el contexto correcto y documentar alt.
4. Comparar contra respaldo, revisar HTML/IDs/referencias y ejecutar QA estático y visual.
5. Si no se verifica, conservar la imagen fuera del manual publicado y registrar el bloqueo.

## Estado
Auditoría visual completada. Sin cambios de código ni assets. Integración pendiente de evidencia técnica.
