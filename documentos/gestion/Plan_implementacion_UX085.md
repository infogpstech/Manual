# Plan UX085 — verificación de navegación M8/M9/M10

**Tarea:** MAN-SRC-011-F-NAVIGATION  
**Rama:** redesign/manual-ux-2026-11-30  
**Commit de inicio:** d29f72d9eccf1100b69dceaa979ab12ed583f0ab

## Alcance
Comprobar estáticamente enlaces internos, anchors, acordeones, IDs dinámicos y recursos locales de M8/M9/M10, sin cambiar código si no hay fallo reproducible.

## Evidencia
- M8 blob 78824c38e93bd0ce2136b8c8575353c564f18222 (1 acordeón, 5 IDs).
- M9 blob bef3fddd9d9c16334f266d02fc1c73a805a8ebb6 (2 acordeones, 6 IDs).
- M10 blob e362eaf4e9f084e38571280fea91176b6361e1b3 (3 acordeones, 7 IDs).
- navigation.js blob 70c01ebb3c4fe39e18f6f2eb83f516c7ea73b806.

## Resultado
navigation.js genera IDs tema-mN-index para cada acordeón y enlaces a la página correcta. Los hashes internos encontrados existen; los retornos al índice usan ../index.html. No se detectaron IDs duplicados ni anchors internos rotos.

## Límites
La inspección estática no demuestra funcionamiento real de navegador, foco, teclado, lector de pantalla ni carga bajo red lenta. No modificar navigation.js sin evidencia de fallo. No confundir fallo de decodificación de un PNG binario con archivo ausente.

## Siguiente
Solicitar/obtener un entorno de navegador autorizado para QA interactiva y conservar los hallazgos estáticos como baseline.

## Resultado
- Matriz actualizada con el resultado estático M8/M9/M10.
- No se encontraron anchors rotos; no se realizó cambio funcional.
- QA de navegador/teclado/foco/lector de pantalla permanece pendiente.
