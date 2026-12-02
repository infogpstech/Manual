# Plan UX048 — normalizar jerarquía de prevención en M5

**Tarea:** MAN-UX-AUD-038  
**Checkpoint de inicio:** MAN-CP-UX-AUD-038-START  
**Rama:** redesign/manual-ux-2026-11-30  
**Commit base:** 3c30d0bd9a281fdd8e6b13039530a7dd595e5d23

## Auditoría
M5 presenta los acordeones 8 «Medidas de Seguridad Personal y Vehicular», 9 «Prevención de Accidentes» y después 8.1 «Prevención de Cortocircuito y Manejo de Herramientas». El apartado 8.1 desarrolla prevención de cortocircuitos, manejo de herramientas, identificación de cables sensibles y técnicas de desmontaje. El apartado 9 indica prestar atención a la siguiente sección.

## Decisión
El bloque 8.1 es una ampliación temática de «9. Prevención de Accidentes», no del apartado 8 sobre espacio, vestimenta y protección personal. Se mantiene su posición inmediatamente después del apartado 9 y se renombra como «9.1. Prevención de Cortocircuito y Manejo de Herramientas».

## Alcance
Cambiar únicamente el rótulo del acordeón 8.1 a 9.1. Conservar el ID m2_prevencion_de_corto_circuito, el contenido, imágenes, posición, CSS, JS y estructura. Verificar que el índice automático y enlaces se mantengan.

## Respaldo
Copia exacta de modulos/modulo5.html en documentos/gestion/respaldo/2026-12-01_MAN-UX-AUD-038/modulos__modulo5.html. Blob original: b6117bed414812f3879e522b51dc37dec3d2d249.

## Pruebas
Comparación inversa, secuencia 6/8/9/9.1, ID único y preservado, etiquetas HTML balanceadas, imágenes y contenido intactos, Code Review estático. No declarar QA real de navegador ni Beta.


## Resultado de implementación
El acordeón de prevención se renombra a 9.1 y permanece después de la sección 9. El contenido, ID, imágenes y orden no cambian. Comparación inversa y revisión estática PASS.
