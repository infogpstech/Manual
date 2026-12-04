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
