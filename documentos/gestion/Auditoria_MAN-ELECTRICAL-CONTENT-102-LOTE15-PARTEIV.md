# Auditoría MAN-ELECTRICAL-CONTENT-102 — lote 15, Parte IV / conexiones específicas y corte de ignición

- Fecha: 2026-12-05.
- Rama: `redesign/manual-ux-2026-11-30`; HEAD auditado: `fc6331279df9ec38c256820d803b45f654e0e8df`.
- Fuente: `documentos/fuentes/Manual Borrador_parte IV.docx`, §5.3 y §6.2–6.5; texto extraído en el artefacto `fuentes-texto-trazabilidad`, run `47132772301`, artifact `15739955147`.
- Destinos revisados: M4 §4.3 y M7 §7.1–7.3.

## Hallazgos

1. Parte IV §5.3 asigna cables blanco/café a pines 85/30 del relé. No identifica en ese pasaje el modelo exacto de GPS, revisión de arnés, modelo/diagrama del relé ni el circuito/vehículo donde se aplicaría. M7 documenta las funciones de los pines y advierte que la polaridad y configuración dependen del relé y del diagrama aplicable.
2. Parte IV §6.2–6.4 describe pruebas de conductores y procedimientos de corte/separación de extremos. M7 §7.2.3 exige confirmación mediante diagrama OEM y métodos no invasivos autorizados, y prohíbe cortes de prueba. No se debe reintroducir el procedimiento de corte exploratorio como una instrucción general.
3. Parte IV §6.5 describe Smart Key/Push Start de forma introductoria; M7 ya cubre la variación de arquitectura y la necesidad de validar el circuito según fabricante.

## Decisión

- No trasladar la asignación blanco/café a pines 85/30 hasta recibir confirmación técnica de modelo de GPS/arnés, relé y diagrama OEM específico.
- No trasladar los pasos de corte/prueba de §6.2–6.4; mantener el método documental/no invasivo vigente en M7.
- Considerar §6.5 cubierto conceptualmente por M7.
- Sin cambios productivos. La exclusión no bloquea lotes de contenido independientes.

Estado: AUDITORÍA COMPLETADA — exclusiones técnicas documentadas; sin cambios productivos ni QA de implementación.
