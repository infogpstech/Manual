# Auditoría QA — MAN-SOURCE-QA-M11-IMAGES-001

- Fecha: 2026-12-03.
- Rama: redesign/manual-ux-2026-11-30.
- Commit de implementación M11: 120b45d392c19018f48e4bd6d6eebcb80867b0d5.
- Respaldo previo del QA: blob f7305209a119a5a9ceb3c783b3202876b5393633.

## Hallazgo
M11 §11.4 ya no contiene iframes ni enlaces al PDF; presenta dos figuras estáticas WebP. El script scripts/qa/visual-manual.cjs todavía exigía dos iframes y sus URLs PDF, por lo que la prueba de M11 quedó desactualizada.

## Corrección
La aserción ahora verifica:
- Cuatro filas de asignación de pines.
- Exactamente dos imágenes estáticas ST-907.
- Carga real (naturalWidth > 0), alt no vacío y ruta con st907_.
- Cero iframes, embeds, objects o enlaces PDF.
- Conservación de registro R2 y alcance de prueba «solo la ubicación».

No se modifica la cobertura ni los criterios de otros módulos.
