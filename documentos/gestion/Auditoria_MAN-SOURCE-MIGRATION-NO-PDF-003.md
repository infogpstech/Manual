# Auditoría MAN-SOURCE-MIGRATION-NO-PDF-003 — medios ST-907 sin visor PDF

- Fecha de registro: 2026-12-09.
- Módulo: M11 — integración del equipo ST-907.
- Estado: medios estáticos integrados; revisión visual final y Beta quedan sujetos a las pruebas registradas en `Pruebas_Beta_Manual.md`.

## Estado verificado en la rama de trabajo

- M11 presenta la imagen del dispositivo `st907_dispositivo_interno.png`, el diagrama de arnés `imagen st907_referencia_arnes2.png` y el formulario `st907_orden_trabajo.webp`.
- No se encontró un visor PDF incrustado en M11.
- Las figuras del arnés y el formulario usan clases actuales distintas de la clase histórica `source-image-figure`; el integrador debe reconocer la estructura vigente y no insertar duplicados.
- La imagen del dispositivo se conserva en su recurso PNG validado; no se añade una copia JPEG redundante.

## Criterio de integración

- Mantener los recursos estáticos ya integrados.
- No insertar una segunda figura cuando la imagen de dispositivo o el formulario ya existen.
- El proceso de extracción puede ejecutarse repetidamente sin cambiar M11 ni fallar por la ausencia de una figura en la clase antigua.
- La ausencia de visor PDF se comprueba sobre el HTML publicado; no se declara una aprobación visual del contenido ST-907 en este registro.

## Seguimiento

- El workflow de extracción incorpora esta auditoría en el commit de integración cuando existan cambios.
- Las pruebas Beta y la inspección visual del módulo 11 siguen registradas en sus documentos específicos; esta nota no las sustituye.
