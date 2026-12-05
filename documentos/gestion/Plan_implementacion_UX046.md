# Plan UX046 — completar inspección física exterior M3

**Tarea:** MAN-UX-AUD-033  
**Checkpoint de inicio:** MAN-CP-UX-AUD-033-START  
**Rama:** redesign/manual-ux-2026-11-30  
**Commit base:** 685729376417e99d3c0480254b7151b67035be3b

## Fuente
Manual Borrador.pdf, página impresa 31, sección 10.2 «Revisión de la Carrocería» e infografía frontal/posterior.

## Auditoría
M3 ya contiene las imágenes exteriores y criterios generales de carrocería, faros, retrovisores, insignias, llantas y registro. Faltan componentes y puntos de revisión concretos de la fuente.

## Alcance
Ampliar el bloque existente en M3 §8 con una lista clara que incluya: parabrisas delantero y trasero; VIN; faros delanteros, traseros y antiniebla; insignias; defensas delantera y trasera; retrovisores; guardafangos; neumáticos y copas; esquinas y paneles de carrocería por rayones, golpes, abolladuras o piezas faltantes; luces de freno y reversa. Mantener el registro de detalles en la orden de trabajo.

## Exclusiones
No añadir pruebas mecánicas, mediciones, procedimientos ni diagnósticos no presentes en la fuente. No crear, mover ni duplicar imágenes; conservar las vistas existentes.

## Respaldo
Copia exacta de modulos/modulo3.html en documentos/gestion/respaldo/2026-12-01_MAN-UX-AUD-033/modulos__modulo3.html. Blob original: e1e45fbcc6754a24bb7254cf073f6e05d4b82151.

## Pruebas
Comparación inversa, presencia de todos los criterios fuente, IDs únicos, HTML balanceado, imágenes existentes preservadas y Code Review estático. No declarar QA visual de navegador ni Beta.


## Resultado de implementación
M3 §8 incorpora los criterios de inspección exterior que faltaban en PDF p.31. Comparación inversa PASS, imágenes existentes preservadas y revisión estática favorable. QA real de navegador queda pendiente.
