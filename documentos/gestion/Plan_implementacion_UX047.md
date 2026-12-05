# Plan UX047 — recuperar higiene y limpieza en M4

**Tarea:** MAN-UX-AUD-034  
**Checkpoint de inicio:** MAN-CP-UX-AUD-034-START  
**Rama:** redesign/manual-ux-2026-11-30  
**Commit base:** aa51796bd70b378dd832079f2302d54a145458e3

## Fuente
Manual Borrador.pdf, página impresa 37, apartado 4.4 «Higiene y Limpieza Durante y Después de la Instalación».

## Auditoría y destino
M4 contiene «Verificación Post Instalación» y un apartado parcial «5. Herramientas y limpieza». Se amplía ese bloque porque ya representa el control final antes de la entrega del vehículo; las reglas de higiene durante el trabajo se incluyen ahí como requisitos del proceso, sin duplicar la seguridad general de herramientas de M5.

## Alcance
- Durante la instalación: manos limpias y guantes adecuados cuando sea necesario; protección de asientos, alfombras, paneles y superficies delicadas; herramientas ordenadas y sin apoyarlas sobre superficies vulnerables; no colocar tornillos/clips/conectores sobre asientos o tablero; no consumir alimentos/bebidas; retirar de inmediato cables, cinta, plásticos, termocontráctil, empaques y residuos.
- Al finalizar: inspección visual y limpieza antes de entregar; retirar residuos, herramientas y piezas; eliminar huellas, polvo y suciedad; revisar tablero, puertas, asientos, alfombras, consola y zonas intervenidas; retirar restos de adhesivos/materiales temporales; comprobar que paneles/superficies queden en condiciones similares a las iniciales.
- Usar productos y métodos adecuados para cada superficie, evitando manchas, decoloración o daños; entregar el vehículo limpio, ordenado y libre de residuos de instalación.
- Conservar y complementar el checklist existente de herramientas y limpieza.

## Exclusiones
No recomendar químicos, marcas, disolventes ni métodos específicos no incluidos en la fuente. No cambiar procedimientos de instalación eléctrica ni imágenes.

## Respaldo
Copia exacta de modulos/modulo4.html en documentos/gestion/respaldo/2026-12-01_MAN-UX-AUD-034/modulos__modulo4.html. Blob original: 22f97696bd7d6f46b830bb04eadba54a765fdd52.

## Pruebas
Comparación inversa, presencia de todas las medidas fuente, checklist previo preservado, IDs únicos, HTML balanceado y Code Review estático. No declarar QA visual real ni Beta.


## Resultado de implementación
M4 ahora incluye las medidas de higiene durante el trabajo y el procedimiento de limpieza y verificación antes de la entrega. El checklist original se conserva. Comparación inversa y revisión estática PASS; QA real de navegador pendiente.
