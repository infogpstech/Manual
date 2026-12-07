# Plan MAN-M7-QR-VIDEO-EMBED-001 — migración de QR a video integrado

## Objetivo
Sustituir las cinco apariciones QR de video en M7 por reproductores integrados, manteniendo su posición relativa y reproducción adaptable.

## Ejecución
1. Respaldar M7 y cotejar QR con destinos/IDs: completado.
2. Reemplazar las cinco apariciones por reproductores Privacy Enhanced Mode: completado.
3. Reubicar los reproductores de bomba tradicional/ignición junto a sus explicaciones y retirar bloques desplazados: completado.
4. Añadir reproductores en las posiciones de alimentación temporizada y Yamaha WR155; conservar repeticiones en contextos distintos: completado.
5. Comprobar seis iframes, cuatro IDs únicos, cero referencias QR y seis bloques responsive: PASS estático.
6. Confirmar reproducción real y presentación móvil/escritorio en Beta: pendiente.

## Criterios de aceptación
- M7 no muestra ni referencia imágenes QR de video.
- Se mantienen cinco contextos fuente y el reproductor Sleep Mode existente.
- Cada reproductor usa `youtube-nocookie.com`, título descriptivo, carga diferida, referrer policy y enlace alternativo.
- Se reutiliza el CSS responsive existente; no se eliminan archivos QR originales.
- La reproducción solo se marca PASS tras pulsar Play y confirmar salida de video/audio en Beta.
