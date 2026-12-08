# Auditoría visual M3 — MAN-M3-VIS-010

Fecha: 2026-12-08  
Rama: `redesign/manual-ux-2026-11-30`  
Fuentes visuales: `documentos/fuentes/manual/manual030.png`, `manual031.png`, `manual033.png`, `manual034.png`, `manual035.png`.

## Hallazgos e implementación

### Página 30 — inspección interior
- Fuente: cuatro recursos en orden _16 → _17 → _18 → _19, distribuidos en composición de dos columnas.
- Web antes del cambio: cuatro contenedores independientes apilados.
- Corrección: galería `.m3-interior-gallery` en cuadrícula 2×2; en móvil mantiene dos columnas compactas, sin carrusel ni scroll horizontal.
- Estado: implementado; QA pendiente.

### Página 31 — inspección exterior
- Fuente: vista frontal y vista posterior en secuencia vertical.
- Web antes del cambio: pareja horizontal con hint de desplazamiento.
- Corrección: `.inspection-image-stack` con dos figuras apiladas, sin hint ni scroll.
- Estado: implementado; QA pendiente.

### Página 33 — baterías
- Fuente: diagramas de serie y paralelo juntos; debajo, una composición de dos fotografías reales.
- Web antes del cambio: diagramas apilados y la composición `m1_inspeccion_de_vehiculo_8.png` referenciada dos veces con recortes opuestos.
- Corrección: diagramas en dos columnas de escritorio y una en móvil; foto compuesta _8 referenciada una sola vez, sin recortes ni duplicación.
- Estado: implementado; QA pendiente.

### Página 34 — referencias de voltaje y probador
- Fuente: tablero → adaptador → toma de corriente → probador con luz tenue/intensa.
- Web antes del cambio: el par de probador precedía a las tres figuras y el orden de toma/adaptador estaba invertido.
- Corrección: grupo `.m3-voltage-visuals` con orden DOM tablero → adaptador → toma → pareja de probador. Tablero y probador ocupan fila completa; adaptador/toma comparten fila; en móvil se apilan.
- El relé permanece bajo el encabezado «Selección del relé adecuado».
- Estado: implementado; QA pendiente.

## Cambios de código
- HTML: `modulos/modulo3.html`, commit `0d851abdcddc71ebb08cbee1dd1a6c14b3aee9c2`.
- CSS: `assets/css/style.css`, commit `556a2391b9d6652488d362dd29d193aed8c45874`.
- Extractor: `scripts/integrar_infografia_m3.py`, commit `512203920cf30989f407cbc295bfc3b500a42d7e`; se permite el conteo existente de tres capas CSS (regla base, override móvil y límite global), evitando el bloqueo falso de extracción.

## Pendientes
- QA Chromium responsive en 320/360/390/430/768/850/1024/1440 px y revisión de capturas.
- La pareja de recepción p.23 y la pareja de probador p.34 continúan como SVG recortados de páginas fuente; recuperar medios originales de Word Parte III si el workflow de extracción los publica.
- Cotejar p.35 y confirmar que las figuras de relé quedan en su sección propia.

M3 permanece abierto hasta completar QA y la comprobación de medios originales.


## Refinamiento y bloqueo del extractor
- Las figuras _16–_19 y _21/_22 reciben `loading="lazy"` y `decoding="async"` para reducir carga inicial sin alterar su orden ni proporción; HTML commit `cb917bb8e89a647b91d9a451e2bd77d882866dbd`.
- El extractor se desbloqueó del conteo CSS obsoleto (tres capas legítimas) en `512203920cf30989f407cbc295bfc3b500a42d7e`; luego se sincronizó su ALT17 con el texto accesible vigente en `2260f82018fbce2219a2ac61facd39e2859b4400`.
- Run de extracción anterior `48190565031` falló en la validación del alt de image17, no en la extracción de medios. El nuevo run `48190983497` está pendiente de resultado.
