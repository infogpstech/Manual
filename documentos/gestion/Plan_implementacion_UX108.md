# MAN-UX108 — validación de dimensiones editoriales e iconos

- Rama: `redesign/manual-ux-2026-11-30`; no modificar `main`.
- Validar en Chromium los módulos productivos M1–M10 a 390/1366 px, con acordeones abiertos.
- Imágenes estándar dentro de `.img-container`: altura visual 260 px y `object-fit:contain`; las excepciones explícitas de formularios/infografías mantienen dimensiones automáticas y límites propios.
- Iconos `warning-icon`: 34×34 px; iconos `remote-control-icon`: altura 24 px y ancho máximo 24 px.
- Registrar clase, dimensiones renderizadas, excepciones y discrepancias. Si aparece un fallo, revisar contexto y no aplicar una regla global que recorte formularios/diagramas.
- Integrado al artefacto QA responsive; ejecución pendiente.


## Resultado Chromium y cierre (2026-12-03)
- Run `47010605291` SUCCESS; **63/63 ejecuciones PASS** en la suite completa.
- M1–M10 productivos a 390/1366 px: todas las imágenes estándar mantienen 260 px y `object-fit:contain`; las excepciones declaradas de formularios/infografías mantienen sus dimensiones automáticas.
- Warning icons: todos 34×34 px.
- Lock/unlock inline M3: ambos 20×24 px, con altura 24 y ancho menor al máximo 24 px, tras el override `.img-container img.remote-control-icon`.
- 0 discrepancias de altura editorial, iconos warning, iconos remotos, overflow, imágenes rotas, alt ausentes, errores JS o fallos locales.
- Artefacto `qa-visual-manual-18`, ID `15675376137`, incluye métricas y 63 capturas.
- **MAN-UX108 / MAN-UX-IMG-HEIGHT-002: cerradas** en el alcance de dimensiones responsive validado.
