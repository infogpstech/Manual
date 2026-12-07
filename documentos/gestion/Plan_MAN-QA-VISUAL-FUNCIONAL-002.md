# Plan MAN-QA-VISUAL-FUNCIONAL-002 — auditoría visual y funcional del Manual

- **Fecha:** 2026-12-07.
- **Rama:** `redesign/manual-ux-2026-11-30`.
- **HEAD de inicio:** `fb2bcd14051d3cbe804fdbd3358fac93da68bd7c`.
- **Fase:** auditoría documental/visual; sin cambios de código ni recursos productivos.
- **Auditoría única:** `documentos/gestion/Auditoria_QA_Visual_Funcional_2026-12-07.md`.
- **Registro maestro:** `documentos/gestion/Tareas_activas_38.md`.

## Objetivo
Cotejar el manual web actual con el PDF consolidado y las siete partes DOCX, verificando contenido, secuencia, recursos gráficos, jerarquía, navegación, comportamiento y adaptación responsive. Registrar únicamente hallazgos sustentados por evidencia actual.

## Criterios editoriales vinculantes
1. La portada es independiente y precede al contenido de los módulos.
2. La introducción se presenta de forma breve en el panel lateral y de forma completa al inicio de M1, después de la portada.
3. La tabla de contenido del PDF no se reproduce como página web; la navegación del manual corresponde al panel lateral, con jerarquía y enlaces propios.
4. El panel lateral debe reflejar la sección visible, incluso cuando el usuario se desplaza manualmente, además de responder a enlaces y hashes.
5. El glosario al final de los módulos es la ubicación correcta.
6. No se marcan como defectos diferencias que sean adaptaciones intencionales de la experiencia web frente a la composición del PDF.

## Secuencia de trabajo
### Fase A — estructura y navegación
- [x] Verificar HEAD de rama de trabajo y confirmar que main no se modifica.
- [x] Leer las dos normas vigentes, README y registros de gestión.
- [x] Inspeccionar portada, panel lateral, introducción y glosario de M1.
- [x] Registrar QA-VIS-001: sincronización del estado activo durante scroll manual.
- [ ] Probar en navegador enlaces profundos, scroll, apertura contextual, acordeones y panel lateral en móvil/escritorio.
- [ ] Continuar el análisis de estructura módulo por módulo.

### Fase B — paridad de contenido y medios
- [ ] Cotejar M1 con PDF y DOCX Parte I: texto, orden, figuras, formularios, dimensiones relativas, recortes y ubicación.
- [ ] Repetir para M2–M10 con sus fuentes correspondientes.
- [ ] Mantener M11/M12 como manuales complementarios diferenciados.
- [ ] Clasificar cada recurso como icono, fotografía, infografía, diagrama, formulario u otro.
- [ ] Registrar toda omisión, duplicación o diferencia confirmada con evidencia precisa.

### Fase C — responsive y funcionamiento
- [ ] Revisar móvil como prioridad y escritorio como contraste.
- [ ] Comprobar navegación lateral, estados activos, acordeones, enlaces profundos, animaciones y desbordamiento.
- [ ] Registrar viewport, navegador y módulo de cada observación.
- [ ] Mantener pendientes las pruebas que requieran el entorno Beta y declararlas expresamente.

### Fase D — cierre
- [ ] Completar el cotejo de las siete partes y PDF.
- [ ] Consolidar hallazgos y correcciones requeridas en el único informe.
- [ ] Cerrar solo cuando cada área tenga evidencia y estado explícito.

## Restricciones
- No modificar HTML, CSS, JavaScript ni recursos productivos durante la auditoría.
- No crear auditorías paralelas por módulo.
- No copiar hallazgos de informes históricos eliminados sin verificarlos.
- No inferir contenido fuente ni aprobar figuras sin cotejo directo.
- Actualizar tareas, pruebas Beta, changelog y checkpoint al registrar avances.
