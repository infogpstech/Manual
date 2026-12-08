# Auditoría e implementación textual — M3 inspección interior

- Fecha: 2026-12-08.
- Rama: `redesign/manual-ux-2026-11-30`.
- Tarea: MAN-M3-RECEPTION-CONTENT-001.
- Fuente consolidada: `Registro_maestro_tareas_planes.md`, MAN-CP-UX-AUD-067, MAN-CP-UX-AUD-074, MAN-UX-AUD-032 y MAN-CONTENT-PARITY-PART-III-INSPECTION-001.
- Alcance: migración textual de inspección interior. No se revisan ni modifican imágenes, orden visual, dimensiones, proporciones o posiciones.

## Hallazgo y cotejo de estructura existente

La inspección encontró que M3 §3.1.5 ya contiene los ocho grupos de componentes interiores identificados por la fuente: tablero, paneles, empaques de puertas, asientos/alfombrado, consola, techo, palanca y parabrisas. Esa misma sección ya incluye pertenencias del cliente y el registro de daños/faltantes mediante OT y evidencia fotográfica.

M3 §3.1.7 también contenía una lista parcial de paneles, parabrisas y tapizados. Repetir allí los ocho grupos y el registro de pertenencias produciría duplicación editorial, no una mejora de cobertura.

## Implementación final

- Se mantuvo en §3.1.5 la lista completa de ocho grupos, pertenencias y evidencia fotográfica.
- Se ajustó §3.1.7 para remitir a §3.1.5 y evitar duplicar el mismo procedimiento.
- Se conservaron en §3.1.7 los elementos adicionales de la fuente Parte III: presencia del kit de herramientas y de la llanta de repuesto.
- Se mantuvo el aviso de registro de anomalías.
- No se modificaron imágenes ni sus referencias.

## Verificación estática

- Los ocho grupos de inspección aparecen en §3.1.5.
- Pertenencias y evidencia fotográfica aparecen en §3.1.5.
- Herramientas y llanta de repuesto permanecen en §3.1.7.
- §3.1.7 remite a §3.1.5 y ya no repite los grupos de inspección.
- Las referencias gráficas existentes permanecen sin cambios.

## Límites y siguiente paso

La comprobación es estática y no declara paridad visual ni cierre de QA de navegador. Continuar con la siguiente omisión textual confirmada en el orden del plan. La verificación de imágenes se reserva para después de completar la migración documental, módulo por módulo; los QR se resolverán dentro de la revisión del módulo correspondiente.
