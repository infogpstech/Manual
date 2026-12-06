# Tareas activas — continuación 37

Repositorio: infogpstech/Manual
Rama: `redesign/manual-ux-2026-11-30`
Base protegida: `main` (NO MODIFICAR).

## MAN-PARTE-VII-NOSTART-FUSE-001 — diagnóstico de no arranque y revisión de fusibles
- **Fase:** migración textual Parte VII → M7 §7.1.
- **Fuente:** Parte VII, bloques de paridad 479–508.
- **Brecha confirmada:** M8 contiene solo triage y remisión al procedimiento autorizado; M7 no desarrolla el diagnóstico técnico de un vehículo que no enciende después de intervenir el circuito de bloqueo.
- **Requisitos derivados:** identificar causas posibles sin atribución automática al GPS; inspeccionar circuito intervenido; localizar fusibles mediante manual/leyenda/fuente confiable; medir ambos lados en el estado eléctrico requerido; no medir continuidad con circuito energizado; reemplazar solo por tipo y amperaje especificados; no puentear ni sobredimensionar; detenerse si el fusible vuelve a abrirse.
- **Auditoría:** `Auditoria_MAN-PARTE-VII-NOSTART-FUSE-001.md`.
- **Plan:** `Plan_MAN-PARTE-VII-NOSTART-FUSE-001.md`.
- **Estado:** auditoría y plan completados; implementación pendiente.


### Cierre MAN-PARTE-VII-NOSTART-FUSE-001 — diagnóstico de no arranque y fusibles
- [x] Incorporar causas posibles y revisión del circuito intervenido sin atribución automática al GPS.
- [x] Añadir identificación y comprobación de fusibles con interpretación de ambos lados.
- [x] Prohibir continuidad en circuito energizado, puentes y fusibles de mayor capacidad.
- [x] Exigir reemplazo por mismo tipo/amperaje y detenerse si vuelve a abrirse.
- [x] Comparación exacta contra respaldo PASS; Code Review focalizado PASS.
- [ ] Validación Beta visual/práctica pendiente.
- **Implementación:** commit `6bc518aee963177ae0fe6ef250ccc9572fe66748`.
- **Estado:** migración textual implementada.


## MAN-PARTE-VII-BATTERY-IGN-TRIAL-001 — prueba temporal de alimentación por ignición
- **Fase:** migración textual Parte VII → M8 §8.4.4.
- **Fuente:** Parte VII, bloques de paridad 706–720.
- **Brecha confirmada:** M8 cubre la comparación de consumo y el diagnóstico de batería/carga, pero no documenta la prueba temporal opcional de alimentar el GPS desde una línea de ignición verificada ni la coordinación con Monitoreo para comandos de ahorro.
- **Requisitos derivados:** prueba solo autorizada y compatible con modelo/firmware; advertir pérdida de funciones de estacionamiento y alertas; coordinar cambios con Monitoreo; no convertirla en configuración permanente; restaurar y verificar funciones al finalizar.
- **Auditoría:** `Auditoria_MAN-PARTE-VII-BATTERY-IGN-TRIAL-001.md`.
- **Plan:** `Plan_MAN-PARTE-VII-BATTERY-IGN-TRIAL-001.md`.
- **Backup:** M8 blob `8e2760edec760546ff3ef772affdaad57bae9bb1`.
- **Estado:** auditoría y plan completados; implementación pendiente.


### Cierre MAN-PARTE-VII-BATTERY-IGN-TRIAL-001 — prueba temporal de alimentación
- [x] Añadir prueba opcional condicionada al modelo, firmware y procedimiento autorizado.
- [x] Incluir coordinación con Monitoreo y advertir sobre funciones de estacionamiento/alertas.
- [x] Exigir restaurar configuración y verificar funciones antes del cierre.
- [x] Comparación exacta contra respaldo PASS; Code Review focalizado PASS.
- [ ] Validación Beta visual/práctica pendiente.
- **Implementación:** commit `0d635eb5bc6bc2b39f7637848b1aecda61611eb4`.
- **Estado:** migración textual implementada.


## MAN-PARTE-VII-DIAGNOSTIC-TRIAGE-002 — cotejo de periféricos, no arranque y descarga de batería
- **Fase:** conciliación textual Parte VII → M2/M4/M7/M8.
- **Fuente:** Parte VII, bloques 522–808.
- **Resultado:** bloques 522–533 cubiertos en M2/M4/M8; 535–571 cubiertos en M8 con las brechas de fusibles y zumbido ya migradas a M7; 572–592 con cobertura general en M2/M4/M7/M8, quedan pendientes referencias de cable blanco/café/pin 85 por configuración exacta; 593–808 cubiertos mayoritariamente en M8 §8.4, con la prueba temporal por ignición integrada.
- **Decisiones:** no duplicar texto; no generalizar pinout de arnés; no usar ±0,60 mA como umbral universal; no recomendar desconexión de batería en el vehículo como prueba general.
- **Auditoría:** adenda en `Auditoria_MAN-PARIDAD-PARTE-VII-001.md`.
- **Estado:** triage textual de estos grupos completado; cotejo gráfico y revisión por modelo pendientes.



## MAN-PARTE-VII-PARKING-AREA-CLEANUP-001 — limpieza del área de estacionamiento
- **Fase:** migración textual Parte VII → M4 §4.4.5.
- **Fuente:** Parte VII, párrafos 536–539; el párrafo 539 exige retirar restos de cable del área donde estuvo estacionado el vehículo.
- **Brecha:** M4 ya cubre residuos dentro del vehículo y limpieza de superficies, pero no identifica expresamente el área exterior de estacionamiento.
- **Migración prevista:** añadir un único punto en la lista de limpieza final para revisar esa zona y retirar recortes/restos de cable de la instalación.
- **Auditoría:** `Auditoria_MAN-PARTE-VII-PARKING-AREA-CLEANUP-001.md`.
- **Plan:** `Plan_MAN-PARTE-VII-PARKING-AREA-CLEANUP-001.md`.
- **Backup M4:** blob `fbe99e9e3eb87f7a5a662ad5a803ae8bd4cbf1c2`.
- **Estado:** auditoría y plan completados; implementación pendiente.


### Cierre MAN-PARTE-VII-PARKING-AREA-CLEANUP-001 — limpieza del área de estacionamiento
- [x] Añadir la revisión del área donde estuvo estacionado el vehículo y retirar restos de cable.
- [x] Mantener intacta la lista de limpieza interior y el resto del módulo.
- [x] Comparación exacta contra backup PASS: una línea agregada y cero eliminaciones.
- [x] Code Review focalizado PASS.
- [ ] Validación Beta visual/operativa pendiente.
- **Estado:** migración textual implementada.
