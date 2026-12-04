# Tareas activas — continuación 29

Repositorio: infogpstech/Manual  
Rama: redesign/manual-ux-2026-11-30  
Base protegida: main (NO MODIFICAR).  
Fecha: 2026-12-04.

## MAN-WORD-MIGRATION-002 — revisión focalizada partes II–IV
- **Estado:** auditoría completada; corrección editorial M4 pendiente.
- **Prioridad:** alta por consistencia con la recomendación operativa sobre batería.
- **Auditoría:** `Auditoria_MAN-WORD-MIGRATION-002-REVISION-II-IV-001.md`.
- **Plan:** `Plan_MAN-WORD-MIGRATION-002-REVISION-II-IV-001.md`.
- **Fuentes cotejadas:** Manual Borrador partes II, III y IV, extracción trazable del run 47254852055.
- **Hallazgo principal:** M4 expresa «No desconecte la batería de forma automática», mientras Parte III, párrafo 56, indica que el manual no recomienda desconectarla durante la instalación. `Normas_repositorio.md` exige respetar esa recomendación y no proponer la desconexión como alternativa.
- **Siguiente paso:** respaldar `modulos/modulo4.html` y ajustar solo la advertencia de batería para expresar claramente la recomendación de no desconectarla durante la instalación.
- **Restricciones:** no cambiar pinouts, procedimientos de relé, compatibilidad de motocicletas ni instrucciones eléctricas sin fuente OEM/validación técnica. No generalizar ejemplos particulares.
- **QA previo del HEAD auditado:** run 47321989608 con axe-core, navegación/teclado y responsive SUCCESS; Pages run 47321988054 SUCCESS. Repetir QA después de la corrección.
- **Criterio de cierre:** diff limitado, Code Review favorable, tres suites QA PASS y registros/checkpoint actualizados.


### MAN-WORD-MIGRATION-002 — corrección de batería M4
- **Estado:** cerrada; Code Review favorable y QA Chromium/Pages PASS en commit `9c374db1742e09a9b8fa2dcd8e485c520cf1e4c6`.
- Cambio único en `modulos/modulo4.html`: la advertencia ahora expresa que el manual recomienda no desconectar la batería durante la instalación y conserva la consulta al responsable técnico si una intervención exige un procedimiento distinto.
- Fuente: Parte III, párrafo 56; norma: `Normas_repositorio.md`.
- Respaldo exacto no versionado: blob `467ba52cd2b82c69da33bf44759d2c57128a0a59`.
- Comparación: un párrafo sustituido; estructura HTML y conteos de etiquetas sin cambios.
- No se modifican pinouts, diagramas ni procedimientos de motocicleta.

## MAN-A11Y-ARIA-GROUP-M3-001 — nombre accesible del grupo de testigos
- **Estado:** corrección aplicada; QA posterior pendiente.
- Informe QA run 47323089607: cero violaciones axe, pero regla `aria-prohibited-attr` quedó incomplete en M3 por `aria-label` en un `div` genérico sin rol.
- Se añade `role="group"` al contenedor `.dashboard-warning-layout` para que su nombre accesible describa la comparación de testigos del tablero.
- No se altera contenido visual ni imágenes.
- Revalidar axe-core M1–M12, navegación/teclado, responsive y Pages.

## MAN-WORD-MIGRATION-002 — siguiente bloque de auditoría de paridad
- **Siguiente:** completar cotejo de la parte IV contra M4/M7, con foco en terminales remachables, recomendaciones de conexión a batería y criterios de identificación/corte de ignición.
- Los detalles de corte, pinouts y compatibilidad se mantienen fuera de cambios editoriales hasta contar con validación técnica/OEM. Registrar explícitamente las omisiones deliberadas y las coincidencias ya cubiertas en M2/M4/M7.
