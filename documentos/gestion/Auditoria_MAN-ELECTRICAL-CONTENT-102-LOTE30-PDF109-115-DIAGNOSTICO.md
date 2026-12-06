# Auditoría — MAN-ELECTRICAL-CONTENT-102, lote 30 / PDF páginas 109–115

- Rama de trabajo: `redesign/manual-ux-2026-11-30`.
- Rama base protegida: `main` (sin modificaciones).
- Fuente: `Manual Borrador.pdf`, páginas PDF 109–115.
- Destinos: M9 §9.5 para reactivación (p.109) y M8 §§8.2–8.3 para revisión por falla (pp.110–115).

## Hallazgos
1. La reactivación y la preferencia REC ya estaban cubiertas en M9 §9.5.
2. M8 cubría la mayoría de los escenarios, pero faltaban detalles de pérdida de alimentación externa, trabajos posteriores en el vehículo, antena GPS externa, prueba de arranque tras aislar el GPS, terminales de relé aplicables, empalme de señal IGN descrito y fijación del botón de pánico.
3. El texto fuente incluye terminales 30/87a y una referencia cable blanco/café-pin85; son dependientes de la configuración y no deben generalizarse.

## Correcciones aplicadas a M8
- Se añadió el comportamiento temporal de la batería interna cuando se pierde alimentación externa.
- Se añadió la evaluación autorizada de reubicación protegida cuando personal externo haya desconectado o manipulado el dispositivo.
- Se añadió evaluación de antena GPS externa únicamente cuando cobertura y compatibilidad del modelo lo justifiquen.
- Se añadió aislamiento seguro del GPS y restauración de conexiones originales antes de reintentar arranque, sin recomendar desconexión de batería ni puentes.
- Se añadió verificación de 30/87a solo cuando el diagrama de instalación y el tipo de relé lo contemplen.
- Se añadió la referencia del cable blanco empalmado con cable café hacia pin 85, condicionada a la configuración descrita y con advertencia de no universalidad.
- Se añadieron adhesivo de fijación, conexiones expuestas, reubicación de cableado y sujeción con cinta/fajillas para el botón de pánico.

## Evidencia y límites
- Respaldo previo de `modulos/modulo8.html`: blob `addddcfd0ea55a5155b927f14a82be13d93e7f7b`.
- Nueva versión preparada: blob `9253ec5865d662d2ad2ae57d55162f21aef7c125`.
- Publicación y revisión estática pendientes de workflow.
- Las imágenes PDF de estas páginas se cotejarán mediante el inventario selectivo; no se declara todavía su migración.
- Esta auditoría es de cobertura textual, no de apariencia visual ni validación OEM/física.


## Hallazgo adicional de PDF p.115 — implementado (2026-12-06)
- Omisión confirmada: el HTML enumeraba batería, terminales, encendido, combustible, admisión e inmovilizador, pero no incluía el desarrollo individual de batería descargada, terminales defectuosas y batería dañada, ni las referencias a compresión/sincronización.
- Corrección: M8 §8.3 incorpora los tres subtítulos y sus descripciones; incluye revisión de voltaje en reposo sin desconectar batería, condiciones de terminales con mal contacto y falla interna de batería que impide almacenar carga. Se añade la referencia a compresión/sincronización.
- Respaldo: blob M8 9253ec5865d662d2ad2ae57d55162f21aef7c125.
- Nueva versión: blob M8 8e2760edec760546ff3ef772affdaad57bae9bb1.
- Revisión estática focalizada y HTML5/Pages pendientes del commit de integración.
