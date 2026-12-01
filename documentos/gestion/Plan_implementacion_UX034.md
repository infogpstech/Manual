# Plan de implementación UX034 — periféricos y requisitos generales de instalación

**Tareas:** MAN-SRC-090, MAN-SRC-091 y MAN-SRC-096  
**Checkpoint:** MAN-CP-UX-AUD-144  
**Rama:** redesign/manual-ux-2026-11-30  
**Estado:** extracción completada; auditoría inicial de periféricos realizada; implementación pendiente de revisión técnica/editorial.

## Evidencia de extracción
Artifact `fuentes-extraidas` ID 15526130421. ZIP: 280 entradas, 140 MiB, SHA-256 `f0e44a537446c75d1db232f9c276a20c5492662c583f104bfc87e60f6536f820`. Contiene texto DOCX I–VII, 223 medios DOCX (I:15, II:33, III:60, IV:36, V:31, VI:25, VII:23), PDF extraído a texto y 40 páginas PNG, 8 PNG web y manifiesto TSV. El inventario confirma presencia y extracción; no equivale a inspección visual individual de todos los medios.

## Hallazgos
1. Micrófono: fuente incluye instalación, ubicación y confidencialidad; módulos M2/M4 solo lo mencionan como función/componente. Antes de publicar, validar autorización del cliente, política de privacidad y ubicación segura respecto de airbags/cortinas.
2. Parlante: la fuente describe GV300W/GV310LAU y cables blanco/azul a pines 9/10. M2 indica pines 9/10 como audio, pero M4 no documenta el periférico. Confirmar pinout y compatibilidad OEM antes de añadir.
3. Buzzer: la fuente indica GND y salida programable (pin 7/café como referencia habitual); no aparece en los módulos consultados. Requiere modelo, firmware y ficha técnica.
4. Temperatura: requiere módulo adicional, pero la frase de conexión de la fuente está incompleta; no inferir pines.
5. Combustible: fuente indica variación por sensor y remite a documentación específica; mantener ese límite, no crear procedimiento genérico.
6. Requisitos generales: sección 7 agrupa 13 dominios de aceptación. Diseñar checklist integrado con 8.8 de Parte VII sin duplicar pruebas/entrega.

## Fases siguientes
- Validar con responsable técnico/OEM los pinouts de audio y buzzer, compatibilidad por modelo/firmware y límites de corriente/salida.
- Validar autorización, privacidad y tratamiento de datos/funciones de audio con política interna aplicable.
- Recuperar documentación del módulo/sensor de temperatura y sensores de combustible antes de redactar conexiones.
- Diseñar propuesta editorial del checklist de 13 grupos, mapear cada criterio al módulo ya existente y evitar duplicar 8.8.
- Implementar solo criterios aprobados, con respaldo exacto, pruebas HTML/IDs/links, Code Review y comparación inversa.

## Restricciones
No alterar pinouts, cableado, señales, relés, bloqueo, circuitos de ignición, ubicación de micrófonos ni procedimientos de sensores sin fuente técnica aprobada. No inventar conexiones para texto fuente incompleto. No publicar reglas de privacidad/consentimiento sin política aprobada.

## Aceptación
Trazabilidad por párrafo y medio; aprobación técnica/editorial; ausencia de duplicación; diff limitado; pruebas reproducibles y registros actualizados.
