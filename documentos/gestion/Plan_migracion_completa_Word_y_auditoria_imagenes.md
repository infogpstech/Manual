# Plan por fases — MAN-WORD-MIGRATION-002 y MAN-IMG-GROUPS-AUDIT-003

Fecha: 2026-12-03  
Rama de trabajo: `redesign/manual-ux-2026-11-30`  
Base protegida: `main` (no modificar).

## Objetivo
Completar la migración del contenido técnico útil de los siete DOCX del borrador al manual web, sin duplicar texto ni imágenes, y corregir los grupos visuales que producen desplazamiento horizontal no deseado. El DOCX es la fuente de prioridad; el PDF se utiliza para cotejar diagramas, paginación y disposición cuando exista discrepancia.

## Ejecución por fases

### Fase 1 — Inventario y extracción verificable
- [x] Localizar los siete documentos Word en `documentos/fuentes/Manual Borrador_parte I.docx` a `parte VII.docx` y el PDF consolidado.
- [x] Localizar el workflow `.github/workflows/extraccion-fuentes.yml`, el mapa de imágenes DOCX, el inventario de medios y el generador de paridad Word→HTML.
- [ ] Ejecutar/recuperar el artefacto completo `fuentes-extraidas` y el artefacto ligero `fuentes-texto-trazabilidad`; verificar que los siete TXT, mapa TSV, inventario TSV y contextos de imágenes correspondan al HEAD actual.
- [ ] Registrar hashes de fuentes y conteos por documento; no asumir que una extracción anterior corresponde al último commit.

### Fase 2 — Auditoría de paridad Word→manual
- [ ] Comparar todos los párrafos, listas, tablas, advertencias y pies de figura de las siete partes contra M1–M11.
- [ ] Ampliar el auditor para contemplar todos los módulos existentes (incluido M11); mantener candidatos de omisión/paráfrasis como revisión humana, nunca como inserción automática.
- [ ] Clasificar cada bloque: ya cubierto, cubierto parcialmente, omisión confirmada, contradictorio/ambiguo, específico de modelo, obsoleto o no aplicable.
- [ ] Resolver contradicciones dando prioridad al DOCX vigente frente al PDF cuando sean versiones distintas; no inventar especificaciones ni pasos. Registrar toda exclusión técnica con su motivo.

### Fase 3 — Migración editorial
- [ ] Integrar omisiones confirmadas en el módulo temáticamente correcto, conservando el tono técnico y profesional del manual.
- [ ] Crear un módulo nuevo solo si el contenido no encaja sin duplicación en los existentes.
- [ ] No copiar programación interna, comandos AT/APN/servidor ni instrucciones específicas de un modelo como procedimiento universal.
- [ ] Incorporar tablas y listas con estructura accesible; normalizar unidades y aclarar límites de aplicabilidad.
- [ ] Registrar en checkpoint y changelog cada lote de cambios y su trazabilidad al documento, sección y página.

### Fase 4 — Auditoría y corrección visual de imágenes
- [ ] Cruzar `docx_image_context.tsv` e `inventario_medios_fuentes.tsv` con assets y referencias HTML; deduplicar por hash, no por nombre.
- [ ] Revisar manualmente cada grupo de imágenes en M1–M11: contexto, orden, proporción, nitidez, leyendas, alt, anchura renderizada y comportamiento móvil/escritorio.
- [ ] Corregir específicamente el grupo de testigos del tablero: Check Engine y EPC deben quedar alineados en una composición compacta; el contenedor no debe imponer `width:max-content`, ancho fijo ni scroll horizontal al documento.
- [ ] Auditar todos los grupos dentro de `.image-sequence`, `.inspection-image-pair` y otros contenedores de imágenes. El scroll interno solo se permite cuando la legibilidad requiere conservar el tamaño de las imágenes y está claramente indicado.
- [ ] Crear mockups de composición antes de alterar grupos ambiguos; aprobar por inspección visual y capturas a 390 px, 768 px y escritorio.

### Fase 5 — QA y cierre
- [ ] Ejecutar navegación, teclado, responsive, axe y revisión visual de cada módulo afectado.
- [ ] Verificar que no exista overflow horizontal del documento; distinguirlo del scroll interno deliberado y accesible.
- [ ] Comprobar enlaces, rutas y carga de imágenes; revisar consola y red.
- [ ] Confirmar despliegue Pages y mantener `main` intacta.
- [ ] Cerrar la tarea solo cuando no queden omisiones confirmadas y todas las pruebas pasen.

## Avance registrado en esta ejecución
- Se verificó directamente el árbol GitHub recursivo: existen los siete DOCX, el PDF consolidado y el workflow de extracción.
- El workflow publica `fuentes-extraidas` y `fuentes-texto-trazabilidad`; el script `auditar_paridad_word_html.py` produce `word_html_parity.tsv` y `word_html_parity.md`, pero actualmente compara solo M1–M10. La fase 2 debe ampliar la cobertura a M11.
- Se modificó M3 para colocar la lámina compacta de testigos y EPC en una cuadrícula de dos columnas responsiva, con anchos mínimos controlados y sin desbordamiento del documento. Commits: M3 `60508e6404a8f1fff529f1fde833f19d87be9b87`; CSS `6f8d690e72730cecb51a053bfe5b1ddce5856c5d`. QA visual aún pendiente.
- El contenido de M3/M8/M9/M2 ya tiene integraciones parciales documentadas en checkpoint; no se considerarán terminadas hasta completar la matriz de paridad de las siete partes.
