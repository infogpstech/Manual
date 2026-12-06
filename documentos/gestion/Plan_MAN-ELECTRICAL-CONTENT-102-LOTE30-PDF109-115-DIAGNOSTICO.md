# Plan — MAN-ELECTRICAL-CONTENT-102, lote 30 / PDF páginas 109–115: revisión por falla

- Rama: `redesign/manual-ux-2026-11-30`; `main` protegida.
- Fuente: Manual Borrador.pdf páginas 109–115, sección X «Revisión por Falla».
- Destino: M8 §§8.2–8.3.

## Auditoría
M8 ya cubría pérdida de ubicación, retrasos, relé, periféricos y no-arranque tras bloqueo. La fuente agrega preferencia REC, movimiento falso por señal IGN, fallas del botón de pánico y causas externas de arranque.

## Implementación
- Incorporar reemplazo preferente por REC tras confirmar descontinuación/daño.
- Añadir revisión segura de señal IGN para alertas de movimiento con vehículo apagado.
- Añadir causas y correcciones del botón de pánico.
- Añadir causas externas y criterios de derivación cuando la falla no se atribuya al GPS.
- Mantener aislamiento/restauración solo bajo procedimiento autorizado; sin pinouts ni reparaciones fuera de competencia.


## Ejecución de extracción y corrección del artefacto selectivo (2026-12-06)
- La extracción de fuentes y el inventario de medios completaron correctamente en el workflow `47672550114`: 752 filas, 330 medios PDF únicos, 261 medios DOCX auditados, 156 duplicados reutilizados y cero errores.
- Falló únicamente el paso que publica el artefacto selectivo de imágenes PDF de ST/Dashcam, porque el delimitador TSV se pasó como dos caracteres. Se corrigió el workflow para usar `delimiter=chr(9)`; publicación pendiente de la siguiente ejecución.


## Complemento PDF p.115 — diagnóstico externo detallado (2026-12-06)
- M8 ya enumeraba causas externas, pero no conservaba el desarrollo explicativo de la página 115.
- Se añade en M8 §8.3 el diagnóstico externo de energía eléctrica, combustible, aire, chispa, compresión y sincronización; subtítulos para batería descargada, terminales defectuosas y batería dañada; comprobación inicial de voltaje en reposo sin desconectar la batería; y persistencia de la falla ante carga.
- Se mantiene la derivación a taller/agencia cuando el diagnóstico excede el alcance del técnico GPS.
- Respaldo M8 previo: 9253ec5865d662d2ad2ae57d55162f21aef7c125; nueva versión preparada: 8e2760edec760546ff3ef772affdaad57bae9bb1.
