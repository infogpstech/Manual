# Plan UX068 — corregir lectura CRC en el mapa de imágenes DOCX

**Tarea:** MAN-UX-PARTV-IMG-006B-RETRY-CRC  
**Rama:** redesign/manual-ux-2026-11-30

## Hallazgo
El workflow de extracción desactiva la verificación CRC en ZipExtFile debido a una anomalía conocida de los DOCX. El nuevo script no replicaba el ajuste y devolvió BadZipFile para las siete fuentes.

## Cambio mínimo
Importar zipfile y aplicar zipfile.ZipExtFile._update_crc = lambda self, data: None antes de abrir los DOCX, alineado con el extractor ya existente. No modificar fuentes.

## Pruebas
- DOCX sintético inline y en tabla.
- Relación de imagen no resuelta.
- py_compile.
- GitHub Actions: confirmar referencias no vacías, estados OK y hashes.

## Estado
Respaldo y auditoría completados; corrección implementada. Validación real pendiente.
