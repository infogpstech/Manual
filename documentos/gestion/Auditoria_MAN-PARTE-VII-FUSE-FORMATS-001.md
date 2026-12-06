# Auditoría — MAN-PARTE-VII-FUSE-FORMATS-001

Fecha: 2026-12-06  
Rama: `redesign/manual-ux-2026-11-30`  
Fuente: `Manual Borrador_parte VII.docx`, imagen 23 junto al apartado «Tipos de fusibles» (párrafo 838).  
Destino: `modulos/modulo7.html`, sección «Localización documental de fusibles, relés y circuitos», después de «Cómo localizar la caja de fusibles y leer su leyenda».

## Hallazgo

La fuente incluye una clasificación visual de formatos físicos de fusibles automotrices: Micro2, Micro3, Low Profile Mini, Mini Blade/ATM, ATO/ATC Blade, Maxi Blade y PAL (terminal hembra). M7 ya explica cómo localizar fusibles y leer la leyenda del vehículo, pero no enumera estos formatos.

La imagen 22 de la misma fuente contiene una tabla de colores/amperajes y asigna sistemas concretos a cada valor. Esa asignación no es universal y puede inducir a identificar circuitos por color o amperaje. M7 ya advierte que el color es solo una referencia y que deben confirmarse el tipo, el valor impreso y la especificación del fabricante.

## Clasificación y decisión

- **Omisión confirmada:** falta la clasificación física de formatos.
- Migrar como referencia descriptiva: Micro2, Micro3, Low Profile Mini, Mini Blade/ATM, ATO/ATC Blade, Maxi Blade y PAL (terminal hembra).
- No migrar la tabla de color/amperaje y «elemento que protege» de la imagen 22 como regla general: requiere validación por estándar, tipo de fusible y documentación OEM de cada vehículo.
- No seleccionar, reemplazar ni identificar un circuito únicamente por el color del fusible.
- No sugerir intercambiar formatos diferentes aunque compartan amperaje.

## Evidencia y respaldo

- HEAD al iniciar: `6d99740d90377e58338dde17261284bbb8ca301b`.
- `main` protegida: `9371492ebe968f9b4f6913d1d6f5e319c5e063e9`; no se modifica.
- Respaldo exacto previo de `modulos/modulo7.html` (blob): `a10c1cdd7c96551f43e013beae98ad637981a3c9`.
- M7 no contiene actualmente los nombres de estos formatos; sí contiene una advertencia expresa contra identificar circuitos por color.
- La fuente original no se modifica.

## Verificación prevista

1. Insertar la lista después del procedimiento para localizar la caja de fusibles.
2. Comparar el diff contra el backup y confirmar que solo se agregue la lista y su advertencia.
3. Code Review focalizado para evitar equivalencias de amperaje/color o compatibilidad no verificadas.
4. Añadir prueba Beta de lectura de la lista y tabla en móvil/escritorio.

**Estado:** auditoría y plan completados; implementación pendiente.


## Cierre de implementación — 2026-12-06

- M7 incorpora los siete formatos físicos de fusibles enumerados en la fuente: Micro2, Micro3, Low Profile Mini, Mini Blade/ATM, ATO/ATC Blade, Maxi Blade y PAL (terminal hembra).
- Se advierte que el formato no confirma compatibilidad ni capacidad; se debe comprobar formato, amperaje y especificación OEM.
- No se incorporó la tabla de colores/amperajes y cargas protegidas de la imagen 22.
- Diff contra backup `a10c1cdd7c96551f43e013beae98ad637981a3c9`: bloque nuevo de lista y advertencia; ninguna línea previa eliminada o modificada fuera del punto de inserción.
- Code Review focalizado: **PASS**.
- Pendiente: validación Beta de lectura en móvil/escritorio.
- Commit de implementación: `d3147433f112b90d6c2f90c0ddeaaa9f0a5d8220`.

**Estado:** migración textual implementada; Beta pendiente.

- Workflow HTML5 conformance: run `47708996207`, conclusión **success**.
- QA visual responsive: run `47708996131`, en ejecución al registrar esta auditoría.
