# Plan UX078 — asignación contextual de medios de Parte V

**Tarea:** MAN-UX-PARTV-IMG-006D  
**Rama:** `redesign/manual-ux-2026-11-30`  
**Alcance:** cotejo visual de los 31 medios de Parte V, lectura del mapa DOCX (párrafo, texto anterior/actual/siguiente, alt, bytes y SHA-256), revisión de assets publicados y asignación por contexto. No se realizan cambios funcionales.

## Evidencia
- Artifact de extracción: run 46871152142, artifact 15596249451 (fuentes-extraidas.zip).
- Mapa: `docx_image_context.tsv`; 31 referencias de medios de Parte V resueltas, todas con estado OK.
- Inspección visual: contacto de los 31 medios raster extraídos desde `Manual Borrador_parte V.docx_media/`.
- Assets actuales revisados: `assets/images/`; incluye los dos WebP ya integrados en M7 y el icono maestro de advertencia.

## Asignación por contexto
- **M7 — señal/encendido:** image1, image2, image3, image4. La imagen4 se reutiliza en dos apariciones de la fuente (p31 y p269); es el mismo medio físico y no se duplica.
- **M7 — bomba de combustible/fusilera:** image5, image6, image7, image8, image9, image15, image16, image17, image19. Los diagramas/fotos corresponden a distintos vehículos y configuraciones; no son pinouts universales ni se incorporan como instrucciones generales.
- **M7 — contenido multimedia:** image10, image11, image12, image29 son QR; no publicar hasta verificar destino, contenido, disponibilidad y derechos de distribución.
- **M7 — Sleep Mode / cierre centralizado:** image13 ya integrada como `m7_sleep_mode_locks.webp`; una referencia de medio aparece en dos puntos del texto fuente (p98 y p100), se conserva una sola copia publicada.
- **M7 — testigo de motor:** image14 ya integrada como `m7_testigo_motor.webp`.
- **M7 — ignición/BCM/arranque:** image18, image20, image21, image22, image23. Mantener pendientes de revisión OEM por vehículo, módulo y configuración; no intercambiar diagramas.
- **M7 — motocicletas/CDI:** image25, image26, image27, image28, image30, image31. Las fotografías se asocian a procedimientos/ejemplos específicos; requieren revisión de seguridad antes de publicarse como guía de intervención.
- **Excluir/reutilizar:** image24 (aparece en p229 y p260) es duplicado exacto de `assets/images/warning_icon.png`; no publicar ni crear copia.

## Hallazgos de control
- image4 y image24 son archivos físicos únicos que aparecen más de una vez en el documento; no contarlos como recursos distintos ni duplicarlos.
- image13 ya publicada en M7 y image14 ya publicada en M7; no solicitar ni crear copias.
- No se encontró un asset exacto preexistente para los demás recursos visuales específicos de Parte V en el directorio actual.
- Las figuras de fusileras, relés, BCM y motocicletas contienen información dependiente del modelo. La ubicación editorial queda identificada, pero la publicación como instrucciones de cableado permanece bloqueada hasta validación OEM y aprobación técnica.
- Los QR no se publican ni se convierten en enlaces del manual en esta fase.

## Resultado
- Matriz contextual completa para los 31 medios: destino editorial, reutilización/exclusión o bloqueo documentado.
- Cero cambios en HTML/CSS/JS/assets; no requiere despliegue Pages.
- Code Review documental: sin inconsistencias de alcance; bloqueos técnicos conservados.
- Próxima subfase: validar por separado QR y documentación OEM de diagramas; no asumir que esta asignación equivale a aprobación de seguridad.
