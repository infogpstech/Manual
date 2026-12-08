# Plan de implementación — MAN-CORR-A06

- **Fase:** 1 — UX y diseño responsive.
- **Fecha:** 2026-12-07.
- **Rama:** redesign/manual-ux-2026-11-30.
- **Checkpoint de inicio:** MAN-CP-MAN-CORR-A06-INICIO-125.

## Objetivo
Eliminar la figura redundante, corregir el exceso de espacio vertical de las galerías M7 en móvil/tablet y asegurar que todos los videos tengan una alternativa de apertura externa.

## Secuencia
1. Crear respaldos exactos de modulos/modulo7.html, assets/css/style.css y assets/js/image-layout.js; no versionarlos.
2. Eliminar solo la segunda aparición de m7_bloqueo_seguros_iconos.png; conservar la primera y los iconos individuales Lock/Unlock.
3. Añadir fallback YouTube al iframe Sleep Mode qtF-RcteLsk; conservar los otros cinco enlaces y los seis iframes.
4. En image-layout.js, marcar image-sequence--m7 solo si todos los elementos agrupados son m7-source-figure. **Hecho.**
5. En CSS para max-width:850px, apilar verticalmente las secuencias M7; imágenes con max-width:100%, max-height:40vh, width:auto, height:auto, object-fit:contain; ocultar el hint horizontal. No alterar secuencias de otros módulos ni galerías mixtas. **Hecho.**
6. Mantener horizontal en escritorio; no cambiar orden, captions, recursos ni dimensiones fuente. **Hecho.**
7. Code Review: agrupación de elementos, secuencias mixtas, carga tardía, proporciones, scroll horizontal desktop, hint, fallback de videos y atributos de iframe. **PASS estático.**
8. Mockup con relaciones de aspecto reales de las cinco imágenes; previsualizar 390, 768 y 1366 px. **PASS.**
9. Actualizar auditoría, tarea, changelog y checkpoint en commit; limpiar respaldos.

## Resultado de previsualización
- Mockup Playwright 1.57.0 / Chromium 144.0.7559.96 con imágenes SVG que reproducen las relaciones de aspecto exactas de las fuentes (745×232, 1581×946, 755×947, 4096×2761, 4096×4096).
- 390/768 px: Ford y BCM apiladas; 1366 px: ambas galerías horizontales. Sin overflow de página, imágenes sin recorte ni deformación; altura máxima de imagen 40vh.
- La figura duplicada pasa de 2 a 1; seis iframes, cuatro IDs únicos y seis fallbacks tras cambio. Capturas móvil/escritorio revisadas.
- La reproducción real no pudo verificarse; queda pendiente prueba con conexión externa.

## Aceptación
- Figura Lock/Unlock compuesta aparece una vez; iconos individuales preservados.
- Ford Territory y BCM se apilan en móvil/tablet, con imágenes completas y proporción original.
- Desktop conserva galería horizontal.
- Seis videos conservados, seis fallbacks; reproducción real pendiente de validación externa.
- Sin cambios a otros módulos o al contenido técnico.

## Siguiente tarea
MAN-CORR-B01 — competencias de instalación M1.
