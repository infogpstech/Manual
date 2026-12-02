# Plan UX065 — mapa de contexto para imágenes DOCX

**Tarea:** MAN-UX-PARTV-IMG-006B  
**Rama:** redesign/manual-ux-2026-11-30

## Auditoría
El workflow actual extrae medios embebidos y texto del DOCX, pero guarda ambos por separado. No genera una relación entre cada imagen y su párrafo/tabla de origen. La carencia dificulta ubicar con seguridad las figuras de Parte V.

## Alcance mínimo
- Crear scripts/mapear_imagenes_docx.py.
- Recorrer el XML principal del DOCX en orden documental.
- Resolver relaciones de imagen internas (a:blip y v:imagedata).
- Capturar nombre de medio, documento, índice del párrafo, texto actual y contexto textual anterior/siguiente, descripción/alt disponible, bytes y SHA-256.
- Escribir extraccion/docx_image_context.tsv.
- Añadir un paso de ejecución después de la extracción y antes de la carga del artifact.

## Exclusiones
No modificar fuentes, HTML, CSS, JS del manual ni scripts de integración de imágenes existentes. No publicar imágenes nuevas.

## Pruebas
1. DOCX sintético con imagen inline y texto anterior/siguiente.
2. DOCX sintético con imagen dentro de tabla.
3. Relación de imagen no resoluble: registrar advertencia sin abortar todo el lote.
4. Hash y tamaño contra los bytes reales del medio.
5. Validación TSV (columnas consistentes, sin tabs/newlines incrustados).
6. GitHub Actions y comprobación del artifact.

## Respaldo
Copia exacta del workflow en documentos/gestion/respaldo/2026-12-02_MAN-UX-PARTV-IMG-006B/.

## Estado
Auditoría y respaldo completados; implementación pendiente.


## Resultado de implementación
Se incorpora el script de mapa XML DOCX y se conecta al workflow. La prueba sintética confirma referencias inline y dentro de tabla, contexto textual, índice de tabla y SHA-256. Actions y validación del artifact real pendientes.


## Resultado de validación real
- GitHub Actions run 46871152142: SUCCESS; artifact 15596249451.
- TSV: 260 referencias de siete fuentes DOCX; 260 OK, 0 no resueltas.
- La matriz de Parte V quedó documentada en documentos/gestion/Matriz_imagenes_Parte_V.md.
- El integrador M5 reconoció el estado completo y salió correctamente sin cambios ni commit duplicado.
