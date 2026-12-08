# Auditoría de contenido — MAN-SRC-097 / ubicación de montaje JC371

## Alcance
Cotejo del apartado 4.4 de M12 con `documentos/fuentes/Dashcam_JC371_Manual_v2.docx`, manual de fabricante Jimi IoT para JC371. No es auditoría visual.

## Respaldo
- HEAD previo: `2a92948c51fca4ea705d42493019b97e5c0c9f67`.
- Blob previo M12: `8ac81748e00ba34bfd50c63b79f78719cad8ae32`.
- Fuente DOCX: `Dashcam_JC371_Manual_v2.docx`, blob SHA `f3af699eb8876715f2050c60f182b7ebf817ce67`.

## Hallazgo
La fuente OEM contiene dos instrucciones de ubicación distintas dentro de la misma sección: una recomienda la parte inferior central del parabrisas; otra indica la parte superior central detrás del retrovisor y que la cámara 2 no quede obstruida. El recorrido de cableado también se dirige a la parte central inferior. No existe base para escoger una de las dos como regla universal sin aclaración del fabricante.

## Implementación
- Se reemplazó la instrucción inicial por una nota explícita de discrepancia.
- Se condicionó el cierre del recorrido del cable y la fijación de la base a la confirmación de la variante/revisión exacta con Jimi IoT.
- Se conservó la advertencia de no obstruir la cámara 2.
- Se indicó que la posición confirmada no debe obstruir la visibilidad del conductor ni el campo de visión de las cámaras.

## Exclusiones
No se eligió la ubicación superior ni la inferior como definitiva. No se modificaron los valores eléctricos (9–30 V), la lista de accesorios, las pruebas LED ni el alcance de servicio. Se mantiene la instrucción de no instalar SOS/relé de apagado remoto como parte de este servicio.

## Verificación
Revisión estática de los tres párrafos de ubicación y cotejo con el DOCX OEM. Sin navegador ni QA visual.
