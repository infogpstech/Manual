# Tareas activas — Manual

## MAN-M3-VISUAL-001 — Auditoría visual y corrección de M3
- Fase: implementación posterior a auditoría registrada.
- Estado: implementación y refinamiento responsive aplicados; re-test Chromium y Code Review pendientes.
- Rama: `redesign/manual-ux-2026-11-30`; `main` protegida e intacta.
- Requisitos iniciales: comparar el módulo con `documentos/fuentes/manual/manual.html` y sus páginas PNG; mantener correspondencia de contenido, figuras, textos dentro de imágenes, tamaño, proporción, alineación, orden y contexto; convertir QR a reproductores YouTube en el módulo donde existan; conservar el glosario al final.
- Requisitos derivados: flujo conceptual con Inicio y Fin; integrar figuras de encendido de la página 27; ordenar consideraciones de preinstalación después del inicio de instalación; corregir numeración interna; no resolver sin decisión la discrepancia de probador de línea.
- Auditoría: `Auditoria_MAN-M3-VISUAL-001.md`.
- Plan: `Plan_MAN-M3-VISUAL-001.md`.
- Implementado: MAN-M3-VIS-001 a 004. Próximo paso: ejecutar QA focalizado, revisar capturas del DOM productivo y aprobar Code Review.

## MAN-M3-VOLTAGE-CONFLICT-001 — discrepancia de probador de línea
- Fase: consulta técnica pendiente.
- Estado: abierto; no modificar contenido ni figuras hasta decisión técnica.
- Evidencia: página fuente 34, texto M3 actual y registro maestro (contradicción con M5).
- Siguiente paso: conservar criterio vigente y solicitar decisión documentada.

## MAN-M3-QA-PROVENANCE-001 — reconciliar capturas Chromium
- Fase: QA.
- Estado: abierto.
- Evidencia: artifact `16193502192`, run `48117230975`; el reporte focalizado de baterías pasa, pero la captura muestra recursos de encendido que no están en el HTML productivo del SHA probado.
- Siguiente paso: repetir prueba después de la implementación y confirmar que las capturas reflejan el DOM de `modulos/modulo3.html` del commit exacto.

## MAN-NAV-REG-001 — regresión del índice lateral
- Fase: diagnóstico visual/funcional.
- Estado: abierto; no se encontró causa reproducible mediante inspección estática.
- Siguiente paso: reproducir en navegador, registrar consola y solicitudes fallidas, y corregir solo con evidencia.

## Siguiente módulo
- M4: iniciar auditoría visual después de cerrar los hallazgos corregibles de M3, sin rehacer M1/M2.
