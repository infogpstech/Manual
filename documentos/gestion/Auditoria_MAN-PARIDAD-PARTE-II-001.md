# Auditoría MAN-PARIDAD-PARTE-II-001 — triage de candidatos de migración

- Fecha: 2026-12-06.
- Rama: `redesign/manual-ux-2026-11-30`.
- Fuente: `Manual Borrador_parte II.docx`.
- Informe base: `word_html_parity.tsv`, artifact `fuentes-texto-trazabilidad`.
- Alcance: ocho bloques etiquetados automáticamente como `POSIBLE_OMISION`; el estado automático se trató solo como candidato.

## Resultado del cotejo dirigido

| Bloque | Contenido fuente | Destino / decisión |
|---:|---|---|
| 7 | Uso de palancas pequeñas durante el desmontaje | M5 ya limita la fuerza y prioriza útiles plásticos; cobertura equivalente |
| 21 | Evitar desarmadores como palancas excesivas, cinceles y herramientas de impacto | M5 ya limitaba palanca/impacto; se añadió prohibición expresa de cinceles en MAN-M5-SCREW-001 |
| 38 | Consecuencias del uso inadecuado de la navaja | M5 cubre cortes controlados, protección del cableado y riesgos de dañar conductores; no requiere duplicar la explicación |
| 46 | Pelacables o desguarnizador | M5 contiene sección propia, uso correcto, conservación de filamentos y precauciones |
| 98 | Disponer de todos los elementos antes de recibir el vehículo | M3 §3.1.1 exige comprobar kit completo antes de iniciar la recepción; si falta algo, no comenzar |
| 99 | Resumen del proceso de recepción, registro, inspección e interacción | M3 §§3.1.1–3.1.10 desarrollan esos pasos; el bloque fuente es una descripción de alcance, no una instrucción adicional |
| 112 | Saludo cordial y presentación formal del técnico | Omisión confirmada; incorporada en M3 §3.1.3 mediante MAN-M3-RECEPTION-001 |
| 121 | Revisar testigos del tablero antes/después del arranque, independientemente de transmisión | M3 contiene secuencia para llave mecánica y Smart Key, registro de testigos y precauciones de transmisión |

## Cambios productivos de este lote

- M3 §3.1.3: saludo cordial y presentación profesional antes de inspección/registro.
- M5, precauciones del desarmador: prohibición explícita de cinceles y herramientas de impacto para desmontar paneles o clips.

Cada cambio cuenta con respaldo exacto, auditoría/plan, actualización de tareas y checkpoint en sus commits. Code Review focalizado estático PASS. No se ejecutó navegador, Beta física ni validación de taller.

## Conclusión

- 8/8 candidatos triageados manualmente.
- 1 omisión de interacción con el cliente migrada a M3.
- 1 omisión puntual de seguridad de herramientas migrada a M5.
- Los demás candidatos se consideran cubiertos por equivalencia o resúmenes sin contenido operativo adicional.
- Este cierre se limita a los ocho candidatos de Parte II; no cierra la paridad de las 14 fuentes ni la auditoría visual global.
