# Plan de cotejo y migración de medios Word — MAN-DOCX-MEDIA-CROSSCHECK-001

## Alcance

Comparar las 221 imágenes únicas extraídas de los documentos Word con los recursos gráficos existentes y con las imágenes realmente referenciadas en M1–M12. Detectar medios fuente que aporten información visual no representada, sin duplicar ni sustituir recursos correctos.

## Método

1. Usar SHA-256 para identificar duplicados exactos.
2. Usar pHash únicamente para priorizar posibles equivalencias visuales; no declarar coincidencia definitiva por puntuación automática.
3. Revisar cada imagen candidata con su párrafo anterior, texto asociado, párrafo siguiente, documento y sección destino.
4. Clasificar cada caso como: coincidencia exacta, equivalente visual, contenido ya representado por texto/otra figura, recurso único pendiente de integrar, obsoleto/no pertinente o pendiente de validación técnica.
5. Antes de integrar, confirmar que la figura aporta información distinta y que no introduce asignaciones universales o datos técnicos sin respaldo.
6. Mantener intactas las fuentes Word/PDF y no eliminar recursos actuales.
7. Integrar en lotes pequeños con backup, auditoría, plan, Beta y checkpoint por commit.

## Lotes

- Lote A: Parte VII y Parte VI.
- Lote B: Parte IV y Parte III.
- Lote C: Partes I–II.
- Lote D: GPS Tracker ST y Dashcam JC371.

## Estado inicial

- 221 medios únicos fuente; 170 recursos gráficos actuales.
- 18 coincidencias exactas por hash.
- 133 coincidencias perceptuales preliminares (incluye las 18 exactas).
- 88 candidatos requieren cotejo visual/contextual.

## Criterios de aceptación

- Cada medio fuente queda asociado a una decisión documentada.
- Las figuras únicas relevantes se integran en la sección correcta o se justifica su exclusión.
- No se duplican imágenes ni se reemplazan recursos actuales sin motivo.
- Los datos técnicos visibles en figuras se validan antes de presentarse como instrucciones.
- La auditoría final cubre los 221 medios y los recursos actuales referenciados.

**Estado:** inventario y preselección completados; lote A pendiente de revisión visual.


## Lote A1 — Parte VII completado (2026-12-06)

Los 20 candidatos perceptuales de Parte VII fueron revisados y clasificados. El informe está en `Auditoria_MAN-PARTE-VII-MEDIA-TRIAGE-001.md`. No se considera cerrada la integración visual: algunos elementos están cubiertos por texto, otros requieren validación por modelo y la instrucción de ocultamiento del micrófono requiere revisión de privacidad.

**Siguiente:** Lote A2 — Parte VI (21 candidatos), con validación de modelo/revisión para diagramas de conexión.


## Cierre de clasificación inicial — 2026-12-06

- 88/88 candidatos sin coincidencia perceptual cercana quedaron revisados y clasificados.
- Se confirmó la equivalencia visual de seis pares atípicos con pHash cercano y SSIM bajo.
- Los contenidos que aportaban información no presente se migraron a M7 (fusibles); las demás figuras se consideraron representadas en texto/recursos actuales, específicas de modelo, obsoletas, decorativas o pendientes de privacidad.
- No se subieron ni eliminaron recursos gráficos en esta etapa.

**Estado:** cotejo y clasificación inicial completados. La migración integral de contenido continúa con el triage textual del PDF consolidado y las verificaciones Beta pendientes.
