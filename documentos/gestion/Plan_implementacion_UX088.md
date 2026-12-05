# Plan UX088 — cotejo visual y textual de herramientas M5

**Tarea:** MAN-SRC-011-G-TOOLS  
**Rama:** redesign/manual-ux-2026-11-30  
**Commit de inicio:** cadceba1224f67f874cce66dc422e6163cfb5b81

## Fuentes
- Parte I líneas 176–224: multímetro y probador de línea.
- Parte II líneas 1–132: desarmadores, cutter, pelacables, remachadora, herramientas y preparación logística.
- Artifact 15602995648; SHA-256 ZIP a0a66e1644477cd272bea430ed4e591263d592e7c645402b8115e5c8051e34a4.

## Resultado visual
33 medios: 28 raster y 5 WDP/WMF/EMF convertidos para inspección. Se reconocen herramientas, formularios, procedimientos de recepción, controles del vehículo, terminales, materiales, iconos y relé. Hay duplicados visuales ya identificados; preservar una única referencia cuando la identidad sea inequívoca.

## Cobertura M5
- Descritos: desarmadores, multímetro básico, probador de línea, cutter, pelacables y remachadora.
- Incompleto: Otras Herramientas (solo imágenes); Otros materiales utilizados (vacío).
- Brechas de seguridad: probador incandescente sin límites específicos; multímetro sin método de corriente/continuidad seguro; no copiar el procedimiento de pinchar conductores ni medición de corriente del fuente sin revisión técnica.
- Medios sin destino: image6 adhesivo, image7 terminales, image8 relé gris, image9 materiales.

## Decisión
No editar M5 hasta cerrar auditoría global. No integrar el relé gris sin modelo/pinout OEM. No recomendar adhesivos ni terminales sin especificación. Preparar checklist logístico condicionado a OT/modelo para aprobación posterior.

## Verificación
Cotejo de los 33 medios, contraste por párrafo y registro de brechas; sin cambios de código.

## Resultado
- Matriz actualizada con 33 medios Parte II inspeccionados y cobertura de herramientas M5.
- Se mantienen pendientes las descripciones de herramientas, materiales, checklist logístico y aprobación de métodos de medición.
- Sin cambios de código.
