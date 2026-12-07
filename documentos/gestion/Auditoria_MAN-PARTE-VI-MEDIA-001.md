# Auditoría MAN-PARTE-VI-MEDIA-001 — inventario y extracción visual selectiva

- Fecha: 2026-12-07.
- Fuente: `documentos/fuentes/Manual Borrador_parte VI.docx`.
- SHA Git de la fuente: `804fab4a4f43d580b198a750d0370ade2522cfed`.
- Rama: `redesign/manual-ux-2026-11-30`.
- Alcance: inspección de 30 referencias de medios, deduplicación de imágenes reutilizadas entre fuentes y comparación contextual con M1–M12.
- Backup exacto previo del workflow `.github/workflows/extraccion-fuentes.yml`: blob `f8efde51edf4397c03201132b38c26f566312f8b`.

## Inventario preliminar

El mapa `docx_image_context.tsv` contiene 30 referencias en Parte VI, con 25 medios propios únicos y 5 referencias que reutilizan recursos de otras partes:
- `image3.png` aparece en varios contextos de Parte VI y coincide con un recurso reutilizado desde Parte III.
- `image9.png` reutiliza un medio de Parte V.
- `image13.png` reutiliza un medio de Parte I.
- `image18.jpeg` reutiliza un medio de Parte V.
- Se deben verificar los hashes y el contexto antes de decidir si esos recursos ya están publicados en su destino correcto.

## Contextos principales

- image1–3: corte/relé de bobina de alta en motocicletas.
- image4–6: terminales remachadas, preparación y distribución escalonada de uniones.
- image7–12: alimentación positiva constante, reposo, fusilera y ubicaciones de alimentación.
- image13–14: señal de ignición.
- image15–19: apertura de seguros y variantes por estado/alarma.
- image20–21: antena GPS externa y su montaje.
- image22–25: servicio de micrófono, conectores, terminales y esquema de cableado.
- Referencias repetidas: conservar una sola copia física por hash y relacionar todos sus contextos.

## Hallazgos y riesgos iniciales

- No se deben asumir pines, colores, polaridades o circuitos universales en relés, bobinas CDI, señales de puerta, antenas ni micrófonos.
- Las imágenes de procedimientos eléctricos requieren revisar el texto contiguo y la aplicabilidad por modelo/equipo antes de publicación.
- No trasladar pruebas que apliquen señales o provoquen apagado del motor como método de identificación universal.
- La fuente incluye referencias a simulación de pestillo y pruebas de apertura; prevalecen las restricciones vigentes de no forzar mecanismos ni desconectar sensores sin procedimiento OEM.
- La imagen debe conservar bytes originales, proporción, orientación, orden y posición contextual; no recortar, recomprimir ni agrupar figuras independientes.

## Plan de auditoría

1. Crear un extractor selectivo para Parte VI que valide el SHA Git del DOCX, tamaño y SHA-256 de cada medio, y genere índice de contexto.
2. Ejecutar el extractor en workflow aislado sin activar integradores productivos.
3. Inspeccionar visualmente los 25 medios únicos y comprobar equivalencias con assets de M1–M12.
4. Clasificar cada recurso: integrar, equivalente existente, duplicado, excluir por marca de agua/procedencia, o retener por falta de validación OEM.
5. Solo integrar figuras faltantes cuya correspondencia y procedencia estén demostradas; registrar respaldo, diff, Code Review y Beta.

**Estado:** auditoría inicial completada; extracción selectiva e inspección visual pendientes.



## Extractor selectivo preparado — 2026-12-07
- Script: `scripts/extraer_medios_parte_vi.py`.
- Workflow: `.github/workflows/extraccion-fuentes.yml`; el paso se ejecuta únicamente con `[part-vi-media-only]`.
- El script valida el SHA Git del DOCX, agrupa referencias por miembro OOXML, comprueba bytes/SHA-256 contra `docx_image_context.tsv` y publica 25 medios únicos con manifest/contexto.
- No modifica HTML, CSS, JS ni assets productivos; solo genera un artefacto de inspección.
- Backup exacto del workflow: blob `f8efde51edf4397c03201132b38c26f566312f8b`.
- Estado: extractor preparado; ejecución del workflow pendiente.


## Ajuste de integridad previo a la extracción — 2026-12-07
- Respaldo exacto del script: blob `b7126644a9b33c36d882c1a191365ded8b9b4f7d`.
- Se añadió una comprobación de colisión de nombres base antes de escribir medios a la carpeta de salida. Evita que dos miembros OOXML distintos se sobrescriban aunque sus nombres de archivo coincidan.
- La comprobación no modifica ni convierte los bytes fuente; el lote Parte VI debe seguir produciendo 25 medios únicos y 30 referencias.
- Siguiente: ejecutar el workflow aislado con `[parity-only][part-vi-media-only]` y revisar el artefacto selectivo.
