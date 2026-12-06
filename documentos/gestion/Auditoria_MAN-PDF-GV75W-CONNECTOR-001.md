# Auditoría MAN-PDF-GV75W-CONNECTOR-001 — discrepancia sobre conector de fábrica

- Fecha: 2026-12-06.
- Rama: `redesign/manual-ux-2026-11-30`; HEAD auditado: `44ddaf57c19f488a8a6d211e2168cb4e38a56d5b`.
- Fuente: `Manual Borrador.pdf`, sección GV75W, página 14.
- Destino evaluado: M2, sección «Modelo GV75W (Waterproof)».

## Hallazgo

El PDF consolidado afirma que se ha identificado una vulnerabilidad de contacto en el conector de fábrica del GV75W y que sería obligatorio realizar empalmes directos a los cables del arnés para garantizar continuidad. M2 contiene actualmente una advertencia distinta: si el conector presenta holgura, daño o falso contacto, no eliminarlo ni realizar empalmes directos como solución general; detener la instalación y confirmar con fabricante/responsable técnico el arnés o conector compatible con la revisión exacta.

## Evaluación

- Las dos instrucciones son contradictorias respecto a la intervención del conector.
- La fuente no aporta una referencia OEM, número de parte, boletín técnico, revisión ni condición que delimite cuándo aplicar el empalme directo.
- No hay manual/ficha oficial del fabricante GV75W disponible en el repositorio para confirmar la supuesta vulnerabilidad o el método de reparación.
- Cambiar M2 para hacer obligatorio el empalme directo podría fomentar una modificación no aprobada del arnés y comprometer la estanqueidad IP67 o la garantía del equipo.

## Decisión

**No modificar M2 hasta obtener validación OEM.** Mantener la advertencia actual de detener la intervención y confirmar un arnés/conector de reemplazo o procedimiento aprobado. Solicitar número de parte, boletín técnico o manual de servicio oficial que respalde el empalme y sus condiciones. No generalizar el defecto a todas las revisiones GV75W.

## Estado

PENDIENTE DE VALIDACIÓN OEM. No se modificó contenido productivo.
