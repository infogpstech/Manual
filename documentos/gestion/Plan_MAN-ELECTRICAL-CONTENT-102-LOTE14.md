# Plan MAN-ELECTRICAL-CONTENT-102 — lote 14, M4 / selección de cables y terminales

1. Cotejar Parte III §2.5 con M4 4.1 y M4 4.3/M5: completado.
2. Hallazgo: falta expresar en M4 el criterio general de elegir calibre según corriente requerida y aislamiento adecuado.
3. No trasladar como valores universales el calibre 16 color café ni el calibre 22; faltan datos de carga, longitud, caída de tensión, aislamiento y variante de arnés.
4. Archivo único: `modulos/modulo4.html`, panel «4.1 Ensamble del Arnés Eléctrico».
5. Crear backup exacto de M4 antes de editar.
6. Insertar un único párrafo sobre dimensionamiento general del conductor, aislamiento y no sustitución por calibre de menor capacidad.
7. No modificar terminales, pinouts, diagramas, empalmes, CSS, scripts ni otros módulos.
8. Comparar contra backup: solo inserción prevista, cero eliminaciones.
9. Ejecutar Code Review y QA HTML5/CSS, responsive, navegación/teclado, axe-core y Pages según workflows disponibles.
10. Actualizar auditoría, tarea, changelog y checkpoint; commit en rama de trabajo.


## Estado de implementación — lote 14
Un subtítulo y un párrafo insertados en M4 4.1. No se trasladan calibres 16/22 ni color café sin validación específica. Backup exacto registrado; diff de dos líneas añadidas y cero eliminadas. Code Review y QA pendientes.


## Cierre lote 14
- Implementación M4 4.1 completada. Backup exacto `8d7e203433fe7ce2d42fe3e2d50f6b3676fb2346`; diff 2 inserciones/0 eliminaciones.
- Code Review favorable.
- HTML5 154 informativos/0 errores/0 warnings; JS 3/3; CSS 0 errores.
- Responsive 136/136 PASS; navegación/teclado 200/200 PASS; axe 26 escaneos, 0 violaciones/0 críticas-serias, REVIEW por incomplete.
- Pages no ejecutado en este commit. Lote 14 COMPLETADO en alcance automatizado.
