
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


## Cierre de implementación
Commit funcional 48af679c1223a6dda15f52b7ead14c3d9a0eeb35; GitHub Actions 46795675689 SUCCESS. image18 e image21 se convierten a WebP e integran en M3 §6 con CSS responsive existente. QA visual real pendiente.


## Revalidación de idempotencia (2026-12-03)
La integración WMF/EMF ya se había cerrado en commit 48af679c1223a6dda15f52b7ead14c3d9a0eeb35 (Actions 46795675689 SUCCESS). M3 actual conserva las dos imágenes en figuras semánticas junto a los pasos que ilustran. Se evita reconstruir el grid anterior; el integrador valida los recursos existentes y no modifica el contenido productivo.
