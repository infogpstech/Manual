# Plan de implementación MAN-UX-AUD-128-M5-COAXIAL-FIGURE-01

## Objetivo
Restituir en M5 la figura comparativa de cable coaxial y fibra óptica que aparece en la fuente PDF, página 35, y no está representada como imagen en el módulo web.

## Alcance
- Extraer únicamente el diagrama de comparación, sin texto de página ni elementos adyacentes.
- Guardar como activo independiente en `assets/images/`.
- Insertar después del párrafo introductorio de «Identificación de Cables» y antes de «Cable Coaxial».
- Incluir texto alternativo y pie de figura descriptivos.
- Mantener intactos los párrafos, advertencias y fotos existentes.

## Fuera de alcance
- No importar los métodos de prueba con probador incandescente, intensidad de brillo o mediciones sin validación específica.
- No inferir colores, pinouts o compatibilidades de vehículos.
- No duplicar higiene/limpieza, ya cubierta en M4 4.4.5 y M6 6.4.

## Validación
- Code Review del diff.
- Chromium a 360/390/768/1366 px: carga de imagen, alt, centrado, sin overflow.
- GitHub Pages build/deploy SUCCESS.
- Beta se ejecuta después del despliegue y no bloquea.

## Implementación
- Respaldo M5: 4567cf12684361ed6737a382c11ee020ae505a16.
- Activo extraído: assets/images/m5_cable_coaxial_fibra_optica.webp.
- Figura insertada después de la introducción y antes del texto «Cable Coaxial», con alt y pie.
- Texto técnico y advertencias preservados. No se importan métodos de medición.
- Pendiente QA Chromium y Pages.
