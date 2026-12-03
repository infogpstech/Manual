# MAN-UX108 — validación de dimensiones editoriales e iconos

- Rama: `redesign/manual-ux-2026-11-30`; no modificar `main`.
- Validar en Chromium los módulos productivos M1–M10 a 390/1366 px, con acordeones abiertos.
- Imágenes estándar dentro de `.img-container`: altura visual 260 px y `object-fit:contain`; las excepciones explícitas de formularios/infografías mantienen dimensiones automáticas y límites propios.
- Iconos `warning-icon`: 34×34 px; iconos `remote-control-icon`: altura 24 px y ancho máximo 24 px.
- Registrar clase, dimensiones renderizadas, excepciones y discrepancias. Si aparece un fallo, revisar contexto y no aplicar una regla global que recorte formularios/diagramas.
- Integrado al artefacto QA responsive; ejecución pendiente.
