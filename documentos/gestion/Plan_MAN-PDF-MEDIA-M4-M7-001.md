# Plan — MAN-PDF-MEDIA-M4-M7-001

- Rama: `redesign/manual-ux-2026-11-30`; base protegida `main` sin modificar.
- Fuente: `documentos/fuentes/Manual Borrador.pdf`, páginas PDF 41–42 y 67–73.
- Destinos candidatos: M4 (recorridos y tendido del arnés) y M7 (ejemplos de fusilera/ignición y métodos de motocicleta).

## Motivo
La extracción recursiva identificó recursos PDF únicos que no están duplicados binariamente en los medios DOCX: imágenes contextuales de las páginas 41–42, 67–68 y 72–73. También hay bloques de texto/captions PDF-only, como la referencia a la información del manual de usuario Ford Territory 2025 y el rótulo/QR de Yamaha WR155.

## Procedimiento
1. Publicar solo los recursos PDF únicos de las páginas seleccionadas mediante artefacto ligero; no descargar el ZIP global de 255 MB.
2. Inspeccionar cada recurso individual y contrastarlo con el texto, las figuras Word y los assets HTML actuales.
3. Clasificar cada medio como: migrar a M4/M7, ya representado, duplicado, decorativo, vacío o excluido por falta de procedencia/identificación.
4. Para diagramas de fusilera/ignición y métodos de corte, conservar el contexto exacto del vehículo/modelo; no convertirlos en instrucciones universales ni modificar pinouts por inferencia.
5. Migrar captions o referencias PDF-only que aporten información vigente y estén suficientemente respaldados.
6. Actualizar auditoría, tareas, Beta, changelog y checkpoint en el mismo commit de cierre.

## Estado
- Artefacto selectivo añadido al workflow; ejecución y revisión visual pendientes.
- No se declara migración de estas figuras hasta verificar el artefacto y los destinos.
- La auditoría/editoría visual global continúa aplazada hasta terminar las 14 fuentes.
