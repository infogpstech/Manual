# Plan UX055 — extracción verificable de medios Parte II

**Tarea:** MAN-UX-IMG-MATRIX-004  
**Subfase:** MAN-UX-IMG-MATRIX-004B-EXT  
**Rama:** redesign/manual-ux-2026-11-30

## Objetivo
Extraer el directorio word/media del DOCX Parte II mediante el workflow existente, recuperar el artifact y localizar image16 para inspección.

## Método
1. Disparar el workflow existente mediante el trigger push configurado para cambios en .github/workflows/extraccion-fuentes.yml.
2. Consultar el run y esperar conclusión.
3. Listar artifacts y descargar fuentes-extraidas.
4. Materializar el ZIP en el entorno y extraerlo sin modificar el DOCX original.
5. Comprobar lista, tamaños, formato y CRC/errores.
6. Identificar image16 por nombre/relaciones/contexto; comparar con PDF p.25.
7. Si es inequívoca y autorizada, optimizar copia y planificar su integración M3; si no, documentar el bloqueo.

## Alcance y seguridad
No modificar M3 antes de inspeccionar el medio. No reutilizar image17 ni crear una ilustración aproximada. No publicar documentos o imágenes con datos personales o marcas de agua sin autorización.

## Respaldo
El blob original del workflow previo es fbf18e43d66099596b29e4ab8e5284224b5f16a0; el cambio actual solo añade un comentario de identificación.

## Aceptación
Artifact descargado, extracción sin errores, imagen identificada visualmente y cotejada con PDF p.25. Commit de implementación con checkpoint posterior.
