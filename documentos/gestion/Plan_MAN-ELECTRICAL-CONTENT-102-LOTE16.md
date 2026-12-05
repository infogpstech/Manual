# Plan MAN-ELECTRICAL-CONTENT-102 — Lote 16: cotejo final de Partes V–VII

## Fase 1 — Reconciliar auditorías existentes
- Contrastar lotes 4, 6, 8 y 9 y auditorías de periféricos/medios con las secciones fuente para evitar duplicidad.
- Marcar como cubiertas las secciones con correspondencia en M2–M9; conservar exclusiones OEM y de medios.

## Fase 2 — Detectar brechas no cubiertas
- Cotejar puesta en marcha, pruebas manuales, documentación, monitoreo, protección/reinstalación, desinstalación, reactivación y diagnóstico.
- Diferenciar requisitos generales de secuencias/pinouts dependientes de modelo, firmware, servicio o documentación OEM.

## Fase 3 — Implementación puntual
- M4 §4.4.2: añadir el criterio de verificar indicadores del dispositivo según documentación exacta del modelo y configuración del servicio.
- No publicar secuencias universales de LED ni tiempos/colores sin soporte por modelo.
- No importar listas fotográficas por servicio sin cotejar formularios y proceso operativo vigente.

## Fase 4 — Revisión proporcional
- Inspección estática del punto de inserción, estructura de lista, diff y ausencia de cambios fuera del alcance.
- Para esta inserción textual no repetir suites responsive, navegación y axe completas; reservar suites transversales para cambios estructurales o regresiones relevantes.
- Registrar limitaciones y pendientes sin declarar pruebas no ejecutadas como aprobadas.

## Criterios de aceptación
1. Los lotes previos quedan reconciliados sin reabrir trabajo cerrado.
2. Toda brecha nueva queda implementada o documentada con razón verificable.
3. No se generalizan pinouts, estados LED, ubicaciones o procedimientos específicos.
4. Se preservan las normas de desconexión de batería y seguridad eléctrica vigentes.
5. Auditoría, plan, tareas, changelog y checkpoint quedan sincronizados.


## Lote 16 — adenda fotográfica de servicios (2026-12-05)
- Fuente primaria Parte VII §8.3 recuperada del artefacto de trazabilidad: listas distintas para Tracklink y ControlCar confirmadas.
- M4 §4.4.7 incorpora los requisitos resumidos por servicio y referencia el formulario vigente; no se inventa el formato ControlCar.
- Por ser público el repositorio, los IMEI/SIM, formularios, ubicación precisa del GPS y del botón de pánico se tratan como evidencia interna restringida. No se publican imágenes ni detalles que permitan localizar equipos.
- Revisión estática focalizada del HTML; sin cambios de CSS, imágenes o scripts. No repetir suites completas para el cambio textual.


## Cierre del Lote 16 — 2026-12-05
- Reconciliación de Partes V–VII completada en el alcance documentado; listas fotográficas Tracklink/ControlCar cotejadas con Parte VII §8.3 e integradas de forma resumida en M4 §4.4.7.
- Evidencia sensible protegida: IMEI/SIM, formularios, ubicación precisa del GPS y botón de pánico solo en sistemas internos autorizados y restringidos. No se publican ejemplos sensibles en el repositorio público.
- HTML5 run 47522222484 SUCCESS: Nu HTML Checker 154 informativos, 0 errores, 0 warnings; CSS 0 errores.
- Sin suites responsive/axe repetidas para este cambio textual. No se declara Beta física ni lector de pantalla como ejecutados.
- Las exclusiones OEM y de medios sin procedencia/licencia/compatibilidad verificadas permanecen en sus auditorías independientes.


## Evidencia final de QA — Lote 16
- Responsive 136 ejecuciones/0 incidencias; navegación/teclado 230/230; axe 28 escaneos, 0 violaciones/0 críticas-serias (REVIEW por incomplete, sin declarar WCAG global).
- HTML5 154 informativos/0 errores/0 warnings; CSS 0 errores; Pages build/deploy SUCCESS.
- Artefacto visual de ~245 MB conservado en Actions, sin descarga local.
