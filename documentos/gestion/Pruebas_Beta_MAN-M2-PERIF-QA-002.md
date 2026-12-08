# Pruebas Beta — MAN-M2-PERIF-QA-002

Fecha: 2026-12-08  
Rama: `redesign/manual-ux-2026-11-30`

## Servicio y ubicación del micrófono

- [x] Confirmar compatibilidad documentada GV300W/GV310LAU.
- [x] Confirmar rojo MICP pin 1 y dorado AGND pin 2 según Parte VI.
- [x] Confirmar las dos ubicaciones de referencia de Parte VII y la advertencia de evaluación por vehículo/airbags.
- [x] Confirmar confidencialidad y solicitud del titular.
- [x] Cargar y decodificar las 37 imágenes del documento.
- [x] Verificar 18 figuras en 7 galerías, incluidos cinco recursos del micrófono.
- [x] Inspeccionar fullPage móvil 390 px y escritorio 1440 px; figuras visibles y en orden.
- [x] PASS en 320/360/390/430/768/850/1024/1440 px; cero overflow y errores.


## MAN-AUDIT-M1-M12-RESTART-001 — modelos GPS M2

- [x] Confirmar que el compuesto \`m1_modelos_de_gps_y_sus_funciones_1.png\` contiene GV55/GV100, GV300 y CalAmp.
- [x] Confirmar que \`m1_modelos_de_gps_y_sus_funciones_2.png\` presenta GMT100.
- [x] Detectar que el archivo \`_1.png\` estaba referenciado dos veces en recortes distintos y que la secuencia generaba scroll/clipping.
- [x] Sustituir por dos imágenes originales completas, una referencia por archivo, sin recorte.
- [ ] Chromium 320/360/390/430/768/850/1024/1440: dos imágenes cargadas, proporción preservada, sin secuencia ni scroll interno/global.
- [ ] Inspeccionar capturas enfocadas de modelos a 390 y 1440 px.
- Resultado final pendiente de QA y revisión visual.


## MAN-AUDIT-M1-M12-RESTART-001 — QA de dos grupos de modelos M2

- [x] Primer grupo (página fuente 9): GV55/GV100, GV300, CalAmp y GMT100; dos imágenes originales completas, sin duplicación ni recorte.
- [x] Segundo grupo (página fuente 10): GV300W, GV310LAU, GV58LAU y GV75W; dos imágenes originales completas, sin secuencia horizontal.
- [ ] En 320/360/390/430/768/850/1024/1440 px: ambos grupos cargan dos imágenes, proporción preservada y scroll interno igual a cero.
- [ ] Confirmar que cada archivo \`_1.png\` a \`_4.png\` aparece exactamente una vez.
- [ ] Revisar capturas enfocadas de ambos grupos a 390 y 1440 px.


## MAN-AUDIT-M1-M12-RESTART-001 — ajuste de proporción M2

- [x] Ambos grupos sin scroll interno en ocho anchos.
- [x] Cuatro recursos cargados una sola vez.
- [ ] Corregir y verificar proporción de GV75W a 768/850/1440.
- [ ] Repetir QA completo y revisar capturas focalizadas.


## MAN-AUDIT-M1-M12-RESTART-001 — M2 PASS (2026-12-08)

- [x] Dos grupos de modelos estáticos, dos imágenes completas cada uno.
- [x] Recursos \`_1.png\` a \`_4.png\`: una referencia por archivo, cargados y con proporción preservada.
- [x] 8 viewports: 320/360/390/430/768/850/1024/1440; cero overflow global e interno.
- [x] 36 imágenes cargadas; 7 galerías; 18 figuras; cero errores.
- [x] Capturas de ambos grupos revisadas a 390 y 1440 px.
- Evidencia: run 48175178327, job 147863191320, artifact 16223878738.
- Resultado: PASS. M2 cerrado para revisión visual y responsive.
