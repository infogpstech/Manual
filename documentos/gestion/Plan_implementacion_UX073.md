# Plan UX073 — lista de medios pendientes y extracción local

**Tarea:** MAN-UX-IMG-RECOVERY-002  
**Rama:** redesign/manual-ux-2026-11-30

## Alcance
Crear una lista navegable de imágenes cuya inspección visual sigue pendiente y un extractor local para que el usuario pueda extraer todos los medios de PDF/DOCX desde la carpeta que contiene las fuentes.

## Auditoría y evidencia
- GitHub Actions #24, run 46874465522, finalizó SUCCESS.
- PDF: 115 páginas; 302 imágenes incrustadas extraídas; 24 páginas renderizadas completas como fallback.
- DOCX: 223 medios físicos auditados; el mapa de contexto registra 260 relaciones.
- Inventario: 549 filas; 0 errores bloqueantes; 2 recursos WMF/EMF conservados para conversión y 7 formatos especiales/no validados conservados.
- Pendientes confirmados por las tareas activas: Parte I image7; Parte II image16; Parte V image4/image18/image23 (diagramas distintos de relé), image5/image6/image7 (fusilera/bomba), image15/image16 (referencias Ford Territory 2025), image17 (conductor asociado) y image31 (CDI/motocicleta).
- Parte I image14 ya tiene cobertura visual y no se solicita otra vez; image13 fue excluida por marca de agua y sustituida por una ilustración original SVG en M5.

## Implementación
1. Añadir `documentos/gestion/IMAGENES_PENDIENTES_EXTRAER.md` con fuente enlazada, contexto, estado y alias de entrega.
2. Añadir `scripts/extraer_imagenes_fuentes_local.py` para extraer PDF/DOCX en una carpeta de salida sin modificar los originales.
3. Conservar formatos especiales originales y generar TSV con página/párrafo, contexto, tamaño y SHA-256.
4. Replicar el bypass CRC histórico utilizado por los scripts de extracción DOCX del repositorio.

## Validación
- La extracción remota de referencia está verificada en Actions y produjo cero errores.
- Revisión estática del script: lectura PDF por página, extracción DOCX desde word/media, fallback de página completa, nombres únicos e inventario hash.
- Pendiente: ejecutar el nuevo script en una copia local de las fuentes para comprobar el entorno del usuario. La extracción local de PDF requiere PyMuPDF.
- No se publicarán diagramas eléctricos/relés/CDI sin identificación de vehículo y validación OEM.

## Criterio de aceptación
- Lista Markdown con enlace al documento fuente, ubicación/contexto y nombre de entrega.
- Script local ejecutable desde la carpeta de documentos o con `--carpeta`.
- Fuentes originales intactas; inventario TSV reproducible.
