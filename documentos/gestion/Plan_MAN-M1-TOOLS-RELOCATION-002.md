# Plan MAN-M1-TOOLS-RELOCATION-002

## Objetivo
Reubicar el catálogo de herramientas al final de los presaberes/contenidos introductorios del módulo 1, sin usar la numeración de la fuente como criterio obligatorio para la arquitectura web.

## Alcance
- Trasladar íntegramente el apartado a M1 como 1.4 «Herramientas y equipamiento técnico».
- Conservar explicaciones, precauciones, checklist logístico y las figuras en su orden.
- Dejar M3 dedicado a recepción y preparación: 3.1 recepción y 3.2 preinstalación.
- Actualizar IDs accesibles, CSS responsive, QA Chromium e integrador de migración.
- Mantener M5 con sus tres apartados de seguridad.

## Auditoría y respaldos
- Rama: `redesign/manual-ux-2026-11-30`; HEAD previo: `13305135278d940ac891529c44fd9c047702c5ed`.
- M1 blob: `2c7d407de1311f8c44a5849c3a411febe73e3d14`; M3 blob: `71e8f84baa96a019f33c4049e13e0df6282a2549`; CSS blob: `ce033d28222146d0d195edd847cb541ab4937190`.
- Se revisaron el test `scripts/qa/m3-image-layout.cjs`, el integrador `scripts/integrar_herramientas_m5.py` y el workflow de extracción.

## Verificación
- Orden de las siete figuras y las tres figuras de materiales.
- Imágenes con alt, cargadas y con atributo static; sin deformación ni overflow.
- Ausencia del catálogo en M3/M5; M3 conserva recepción y preinstalación.
- IDs únicos y relación aria-controls/aria-labelledby.
- Capturas M1/M3 en 390/1440 px pendientes de inspección manual.

## Estado
Implementación estructural aplicada en la rama de trabajo. Commit: `8fa6edd46c79cdad5aaa9576559e8c1fe41f8e05`. `main` permanece protegida.
