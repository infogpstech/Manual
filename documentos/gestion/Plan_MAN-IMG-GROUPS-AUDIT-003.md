# Plan — MAN-IMG-GROUPS-AUDIT-003

## Fase automatizada
- [x] Ejecutar QA Chromium M1–M11 en 390 y 1366 px.
- [x] Confirmar ausencia de overflow horizontal del documento.
- [x] Confirmar que las regiones `.image-sequence` tienen nombre accesible contextual e indicación de scroll.
- [x] Verificar composición Check Engine/EPC en M3: 228×101 + EPC 72×30 en móvil; 564×250 + EPC 72×30 en escritorio.
- [x] Verificar pareja exterior M3 21/22 con región accesible, foco y hint móvil.

## Fase de revisión visual manual
- [ ] Cotejar cada grupo de imágenes M1–M11 con su texto y fuente Word/PDF.
- [ ] Confirmar orden, proporción, nitidez, leyendas, alt y anchura renderizada.
- [ ] Confirmar que el scroll interno es necesario para preservar legibilidad.
- [ ] Revisar el grupo M3 2 en escritorio (scrollWidth 924 / clientWidth 914).
- [ ] Crear mockups para grupos ambiguos y revisar capturas 390, 768 y 1366 px.
- [ ] Corregir solo defectos visuales confirmados y volver a ejecutar QA.


## Revalidación automatizada
- Run `47198693799`: 69/69 PASS después de la limpieza M3 y del lote 2C.
- La fase automatizada se mantiene PASS. La revisión visual manual de todos los grupos M1–M11 sigue abierta.
