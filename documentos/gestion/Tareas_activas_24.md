# Tareas activas — continuación 24

Repositorio: infogpstech/Manual  
Rama de trabajo: redesign/manual-ux-2026-11-30  
Rama base protegida: main (NO MODIFICAR).

## Cierres QA previos — 2026-12-03
- MAN-UX-RECEPTION-IMG-009F: COMPLETADA; link de ampliación abre WebP original 1200×1031, navigation 115/115, responsive 67/67, axe 0 violaciones.
- MAN-UX-RECEPTION-IMG-009C y 009E: COMPLETADAS por QA visual responsive M3.
- MAN-UX-IMG-MATRIX-004D: COMPLETADA; infografía de inspección visual en su sección.
- MAN-UX-RECEPTION-IMG-009D: QA responsive completado; queda cotejar image23/image25 y collages 27–30 con sus fuentes.
- MAN-UX-TOOLS-IMG-001: QA responsive M5 completado; permanecen origen/licencia del multímetro y cotejo de relay image8 frente a M7.

## MAN-UX-TOOLS-IMG-001 — auditoría de origen y correspondencia
- Estado: COMPLETADA. M5 QA responsive PASS; multímetro SVG original de proyecto; relay image8 transferida a M7 como candidato de Parte V.
- Verificar archivo exacto de relay image8 en M5 y compararlo con el diagrama de relé de M7; determinar si representa el mismo circuito, una vista complementaria o un uso distinto.
- Verificar procedencia y licencia de m5_multimetro_digital.svg; revisar comentarios/metadatos, historial Git, commits de creación y documentación de atribución.
- Revisar pertinencia de los documentos fuente recién añadidos: Dashcam JC371 Manual v2 y GPS Tracker ST (DOCX/PDF). No asumir que respaldan el multímetro o el relé.
- No sustituir imágenes ni afirmar licencia hasta disponer de evidencia verificable.
- Aceptación: inventario de archivos y SHA; fuente/licencia documentada o limitación explícita; decisión sobre relay image8 vs M7; si no hay evidencia, mantener recursos actuales y registrar bloqueo no impeditivo para otras tareas.


### Resultado MAN-UX-TOOLS-IMG-001 — 2026-12-03
- M5: QA responsive completado en run 47125309976; herramientas y multímetro cargan en su contexto, sin imágenes rotas, alt ausentes, overflow ni errores.
- `m5_multimetro_digital.svg` es una ilustración vectorial original agregada en commit 18f5897e9b86a722294870d9f81e062262629f6f; 45 líneas, viewBox 800×600, sin recursos externos ni marca/modelo. La foto fuente image13 con marca de agua fue descartada. No requiere licencia de tercero.
- La image8 mencionada no pertenece a M5: procede de `Manual Borrador_parte V.docx`, mide 1626×3629 y muestra la parte posterior de la caja de fusibles/conector y conductores, no un relé. Su contexto textual es bomba/fusilera; el alt de origen es IA y no describe correctamente la imagen.
- MAN-UX-PARTV-IMG-006D ya la asigna a M7 bomba/fusilera. Es complementaria a los esquemas de relé, pero específica de configuración; no publicar como pinout universal ni integrar hasta validación OEM/derechos. La auditoría M5 queda COMPLETADA y el candidato se transfiere a 006D.
- Siguiente: hacer que extraccion-fuentes.yml se active al añadir documentos/fuentes/** para extraer los dos documentos nuevos del repositorio.
