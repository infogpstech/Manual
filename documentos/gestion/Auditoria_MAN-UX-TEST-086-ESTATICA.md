# Auditoría MAN-UX-TEST-086 — inventario estático actualizado

Fecha: 2026-12-04  
Rama: `redesign/manual-ux-2026-11-30`  
HEAD auditado: `0d7f3b01c6e6c199fb195091ee7b934517cfa0c9`

## Alcance
Inspección estática de `index.html` y módulos M1–M12; referencias locales, hashes, IDs, encabezados, imágenes y botones. Se utiliza el árbol Git actual como fuente de existencia de archivos y se decodifican rutas URL antes de compararlas con el repositorio.

## Resultados actuales
- Páginas: 13 (índice + M1–M12).
- Referencias locales `href/src`: 219; archivos faltantes: 0.
- Enlaces con fragmento: 23; hashes rotos: 0.
- IDs duplicados: 0.
- Imágenes sin atributo `alt`: 0.
- Botones sin atributo `type`: 0.
- Páginas con exactamente un `h1`: 13/13.
- Acordeones: M1 4, M2 4, M3 1, M4 5, M5 4, M6 7, M7 5, M8 4, M9 3, M10 5, M11 3, M12 19.
- La referencia `imagen%20st907_referencia_arnes2.png` de M11 resuelve correctamente al archivo `imagen st907_referencia_arnes2.png` tras decodificación URL; no es un enlace roto.

## Comparación con el inventario histórico
El inventario del 2026-12-01 reportaba 16 hashes rotos, 8 imágenes sin alt, 30 botones sin type y 9 paneles sin ID. Ninguno de esos defectos se reproduce en el HEAD actual. Las correcciones posteriores y pruebas runtime relacionadas están documentadas en sus tareas atómicas.

## Límites pendientes
- No se ejecutó un validador formal de conformidad HTML5; `lxml/libxml2` anterior fue solo parser tolerante.
- CSS tiene parser previo `tinycss2` sin errores, pero falta validación de conformidad/lint formal en el HEAD actual.
- Las pruebas de navegador ahora se ejecutan en Chromium de GitHub Actions, entorno remoto autorizado; no se elude la política local.
- Responsive CI cubre 360, 390, 768 y 1366 px en las páginas generales; no cubre todavía todos los anchos UX013 originalmente solicitados (320, 375, 851 y 1280 px).
- Axe: 26 escaneos, 0 violaciones/0 fatales; incomplete manual en M2/M7/M8/M10/M12. Lector de pantalla manual sigue pendiente.

## Resultado
Inventario estático completado. UX013 no se cierra: los lotes A/B siguen parciales hasta validador formal; C/D/E/F tienen cobertura automatizada parcial y comprobaciones manuales pendientes.
