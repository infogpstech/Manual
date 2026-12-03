# Auditoría e implementación — MAN-WORD-MIGRATION-002 lote 2C

- Fecha: 2026-12-03. Rama: `redesign/manual-ux-2026-11-30`.
- Archivo: `modulos/modulo5.html`, sección 5.1 «Navaja o cúter», subsección «Precauciones».
- Fuente: Parte II de `Manual Borrador_parte II.docx`, SHA `ca4b40a7f713224b93b77fc8923445afa6a94cf0`.
- Respaldo exacto previo M5 (blob no versionado): `bcdc94bfa4cc3b16a44b3e4d23cceb333d5ea9e6`.

## Hallazgo
M5 ya prohíbe realizar cortes profundos sobre arneses sin conocer la ubicación de los cables internos y advierte no apoyar la herramienta sobre módulos, airbags o superficies delicadas. La fuente Word también identifica el riesgo de dañar líneas CAN, fibra óptica y cables coaxiales al abrir recubrimientos. Esa referencia concreta no aparece en M5.

## Cambio implementado
Se añade una sola viñeta a «Precauciones»: evitar dañar líneas de comunicación CAN, fibra óptica o cables coaxiales durante el corte de recubrimientos. No se agregan procedimientos de identificación, intervención ni reparación.

## Revisión y pruebas
- Diff estático: una viñeta añadida, sin alterar el resto del módulo.
- QA responsive, navegación, axe y Pages: pendiente.
