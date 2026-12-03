# Tareas activas — continuación 25

Repositorio: infogpstech/Manual  
Rama: redesign/manual-ux-2026-11-30  
Base protegida: main (NO MODIFICAR).

## Cierre anterior
- MAN-UX-TOOLS-IMG-001: COMPLETADA. M5 QA responsive PASS; multímetro SVG original de proyecto (commit 18f5897); no requiere licencia de tercero.
- La image8 de Parte V es una fotografía de caja de fusibles/conector y conductores, no un esquema de relé. Se asigna a M7 bomba/fusilera en MAN-UX-PARTV-IMG-006D, pendiente OEM/derechos; no publicar como pinout universal.

## MAN-UX-SOURCE-EXTRACT-TRIGGER-001 — activar extracción de nuevas fuentes
- Estado: implementación del trigger y artefacto de texto realizada; ejecución Actions pendiente.
- Los documentos Dashcam JC371 Manual v2 y GPS Tracker ST (DOCX/PDF) se añadieron en commit 8279f285, pero el workflow `.github/workflows/extraccion-fuentes.yml` no se ejecutó porque `documentos/fuentes/**` no está en `on.push.paths`.
- Cambio previsto: añadir `documentos/fuentes/**` al trigger.
- Añadir artefacto `fuentes-texto-trazabilidad` con `*.txt` y `*.tsv`, manteniendo `fuentes-extraidas` completo.
- Ejecutar el workflow y comprobar que los cuatro documentos nuevos aparecen en la extracción, que `docx_image_context.tsv`/`inventario_medios_fuentes.tsv` contienen sus medios y que los integradores idempotentes no alteran HTML/assets ya publicados.
- Aceptación: Actions SUCCESS; artefactos completos y texto/TSV accesibles; cero commits automáticos de cambios duplicados; rama base main intacta.


### Implementación del trigger — 2026-12-03
- `.github/workflows/extraccion-fuentes.yml` ahora incluye `documentos/fuentes/**` en `on.push.paths`.
- Se conserva `fuentes-extraidas` y se añade `fuentes-texto-trazabilidad` con `extraccion/*.txt` y `extraccion/*.tsv`.
- Backup workflow anterior: blob 9ae4722228b0f88e2a257ccbb61dd721c211e51b. Nuevo blob: 52476c81308b1f460aefac23f302eb1448edabe4.
- La ejecución del workflow y la comprobación de idempotencia quedan pendientes.
