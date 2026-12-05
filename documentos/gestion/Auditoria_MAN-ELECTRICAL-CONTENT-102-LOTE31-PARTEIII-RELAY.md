# Auditoría MAN-ELECTRICAL-CONTENT-102 — Parte III §2.6–2.8 / configuración de relé (2026-12-05)

- Rama: `redesign/manual-ux-2026-11-30`.
- HEAD auditado: `15abe160a66fd2fe696dbc106b9c3b9fc254b89e`.
- Fuente: `documentos/fuentes/Manual Borrador_parte III.docx`, párrafos 241–294; artifact de extracción `15933674195`, run `47522657129`.
- Destino revisado: `modulos/modulo7.html`, §7.5 y criterios de intervención documentada.

## Hallazgos de fuente

- La fuente describe un relé de cinco terminales y asigna funciones generales a 30, 87, 87a, 85 y 86.
- En los párrafos 253–261 prescribe una topología concreta: 30/87a en el circuito, puente 30–85, conductor blanco como ignición en 85 y salidas negativas específicas GV300/GV58LAU en 86.
- En los párrafos 268–288 introduce una excepción para Mitsubishi L200 2025 con llave: elimina el puente entre 30 y 85 y requiere alimentación independiente de bobina. El propio texto muestra que la configuración cambia según la arquitectura.
- El bloque no identifica de forma suficiente la revisión exacta del dispositivo/arnés, variante del relé, diagrama OEM del vehículo ni validación del circuito para convertir la topología en instrucción general.

## Contraste con el manual vigente

M7 §7.5 exige seleccionar el método según arquitectura eléctrica, documentación del fabricante y validación técnica específica; establece que no existe procedimiento universal. También prohíbe deducir terminales, polaridad o función por analogía y exige detenerse si el diagrama no identifica inequívocamente el componente.

## Decisión

- No migrar la topología de puente 30–85, asignaciones de conductores ni salida por color/modelo a un procedimiento general.
- No publicar el caso Mitsubishi L200 2025 como ejemplo operativo hasta disponer de documentación OEM exacta y validación técnica de la variante.
- Conservar la explicación documental/no invasiva de M7 §7.5; no duplicar el contenido ni reabrir el trabajo ya cerrado.
- La exclusión es específica del cableado del relé y no bloquea tareas independientes de contenido.

## Verificación

- Cotejo textual de la fuente: completado.
- Contraste con M7 §7.5: completado.
- Cambios productivos: ninguno.
- Pruebas: no aplican; no hubo modificación de código.
- Estado: EXCLUIDO POR DEPENDENCIA OEM/VARIANTE; decisión documentada.
