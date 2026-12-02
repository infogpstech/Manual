
## Resultado de implementación
Se convierten image18 WMF e image21 EMF mediante LibreOffice Draw y PyMuPDF, se recortan márgenes blancos y se publican como WebP complementarios en M3 §6. Se reutiliza el grid responsive existente. Hashes, comparación inversa, IDs y alt quedan registrados. QA visual real pendiente.
# Plan UX060 — convertir e integrar image18 WMF e image21 EMF en M3

**Tarea:** MAN-UX-RECEPTION-IMG-009E  
**Rama:** redesign/manual-ux-2026-11-30

## Fuentes
- Parte II image18.wmf: giro de llave y tablero con testigos.
- Parte II image21.emf: operación de palanca de cambios manual.

## Conversión
LibreOffice Draw convierte WMF/EMF a PDF; PyMuPDF rasteriza; Pillow recorta márgenes blancos y genera WebP quality 88. El contenido no se altera.

## Ubicación
M3 §6, grid complementario tras las cuatro imágenes de seguridad/encendido y antes del diagrama de posición de la llave. Se reutiliza img-grid-ignition, sin CSS adicional.

## Respaldos
- M3: blob 2b5a82f0154bb3a72f25bd380082306e5fe453c5.
- CSS: blob 2a91a4a187ed7b7d0c5e4846366860bbdf28e589.

## Aceptación
Hashes de fuentes, conversión correcta, WebP válidos <300 KB, comparación inversa HTML exacta, IDs únicos, referencias/alt únicos, CSS existente reutilizado; QA desplegado pendiente.
