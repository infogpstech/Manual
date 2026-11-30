# Plan de implementación — MAN-SRC-002

## Objetivo
Habilitar lectura verificable de documentos DOCX y PDF almacenados en `documentos/fuentes/` mediante extracción automatizada, para cotejar la fuente editorial y continuar la auditoría UX/contenido.

## Fase 1 — Diagnóstico y acceso
- Confirmar presencia y rutas de DOCX/PDF.
- Diagnosticar los límites del conector de GitHub frente a binarios.
- Crear un flujo de Actions restringido a la rama de trabajo.

## Fase 2 — Extracción
- DOCX: texto de párrafos y tablas mediante python-docx.
- DOCX: extraer medios embebidos sin transformar ni reemplazar los originales.
- PDF: texto por página con PyMuPDF y render de páginas (hasta 40 páginas por documento) para cotejo visual.
- Publicar temporalmente como artefacto de Actions con retención de cinco días.

## Fase 3 — Verificación
- Comprobar que la ejecución de Actions finaliza correctamente.
- Confirmar archivos de texto y recursos de salida.
- Identificar documentos escaneados o páginas sin extracción de texto y señalarlos para OCR/inspección visual.
- Revisar artefactos recuperados, sin alterar las fuentes.

## Fase 4 — Cotejo editorial
- Cotejar texto, tablas, imágenes y secuencia de fuente contra los módulos web.
- Registrar diferencias por módulo y prioridad.
- No mover ni modificar imágenes sin evidencia contextual.

## Seguridad y reversibilidad
- No escribir sobre DOCX/PDF originales.
- No ejecutar en rama protegida.
- Artefacto con retención breve; retirar flujo/artefactos tras la extracción y registrar la limpieza.
- No introducir secretos ni credenciales en scripts.

## Criterios de aceptación
- Actions run confirmado, resultado descargable y extracción de DOCX/PDF verificada.
- Evidencia de extracción organizada y diferencias documentadas.
- CodeReview del flujo y registro de pruebas/limitaciones.


## Actualización — resultado de extracción y continuación
### Fase 3 — Verificación (resultado)
- Run 46527226555 y artifact 15430556642 verificados. ZIP recuperado (271 archivos; 8 TXT, PDF y partes I–VII).
- Extracción textual de las siete partes DOCX y PDF de 115 páginas confirmada. La extracción no certifica integridad visual de todos los medios ni lectura de tablas complejas.

### Fase 4 — Auditoría y cotejo (iniciada)
1. Elaborar mapa de estructura y solapamiento de las partes con el manual web.
2. Cotejar HTML por capítulos y registrar discrepancias, omisiones, duplicados, errores lingüísticos, inconsistencias de términos y elementos visuales.
3. Revisar datos técnicos, tablas y figuras con evidencia documental y fuentes de fabricante/validación interna; no inferir valores de texto extraído ambiguo.
4. Revisar especialmente contenido que afecta sistemas de seguridad/circuitos críticos: autorización, compatibilidad, salvaguardas, pruebas, restauración y escenarios donde no debe aplicarse.
5. Definir edición por lotes con respaldo/checkpoint y pruebas; preservar fuente original.

**Hallazgos iniciales confirmados:** estructura de capítulos y numeración fragmentadas; mezcla de terminología; solapamiento entre partes; material técnico/figuras requiere cotejo. Auditoría aún no concluida.
