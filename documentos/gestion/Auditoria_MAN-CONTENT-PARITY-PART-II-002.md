# Auditoría — MAN-CONTENT-PARITY-PART-II-002

**Fecha:** 2026-12-05  
**Rama:** `redesign/manual-ux-2026-11-30`  
**Archivo auditado:** `modulos/modulo2.html`  
**Fuente:** `documentos/fuentes/Manual Borrador_parte I.docx`, párrafos 210–216 (artifact de extracción `fuentes-texto-trazabilidad`, run 47522657129).

## Hallazgo

En el bloque «Unidades Descontinuadas» de M2 (líneas 57–63 del HTML vigente):
- El texto define la condición únicamente como dispositivos retirados del catálogo para nuevas instalaciones.
- La fuente amplía la definición a unidades que el fabricante ya no suministra para instalaciones nuevas **o** cuya tecnología de comunicación quedó obsoleta; cita redes 2G en zonas donde ocurrió el apagón tecnológico.
- El párrafo de actuación ya cubre fallas de comunicación, reinicios constantes o daños físicos, gestión de reemplazo por un modelo vigente y reporte a Central de Monitoreo y a un superior. No requiere duplicar ni ampliar el flujo.

## Dependencias e impacto

- El bloque pertenece al panel de arquitectura de hardware de M2; no depende de lógica JavaScript ni de CSS específico.
- El cambio propuesto afecta solo el primer párrafo definitorio del bloque.
- Riesgo bajo: omisión de un criterio de obsolescencia de red. La ampliación debe mantener el ejemplo 2G como ejemplo de la fuente, no como regla universal.
- No se modifican modelos, pinouts, cableados, imágenes, alts, IDs, estructura ni otros contenidos del módulo.

## Alcance de implementación

Sustituir el primer párrafo para incluir ambos criterios de la fuente: retiro de catálogo para nuevas instalaciones y obsolescencia de tecnología de comunicación (ejemplo de redes 2G en zonas con apagón tecnológico). Conservar intacto el párrafo de reemplazo y reporte.

## Verificaciones previstas

- Comparar el archivo modificado contra el respaldo exacto.
- Confirmar que el diff se limita al primer párrafo del bloque.
- Revisar el texto contra los párrafos fuente 210–216.
- Code Review focalizado; sin suites automatizadas locales ni dependencia de GitHub Actions.


## Cierre de implementación — 2026-12-06
- Verificación del HTML vigente: el bloque «Unidades Descontinuadas» define ambas condiciones de la fuente: retiro del catálogo para nuevas instalaciones y obsolescencia de tecnología de comunicación; conserva el ejemplo 2G como caso contextual.
- El párrafo de actuación y reporte permanece intacto.
- Resultado: cobertura textual confirmada; no se requieren cambios productivos adicionales. La auditoría visual del bloque sigue dentro de la fase posterior.
