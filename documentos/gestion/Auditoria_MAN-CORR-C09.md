# Auditoría — MAN-CORR-C09
- Fecha: 2026-12-08.
- Fase: 3 — responsive/navegación M1–M12.
- Rama: `redesign/manual-ux-2026-11-30`; `main` protegida, NO MODIFICAR.
- Hallazgos: QA-VIS-071 (M3), QA-VIS-073 (M4), QA-VIS-076 (M7), QA-VIS-077 (M8), QA-VIS-078 (M9), QA-VIS-080 (M11).
- M2 QA-VIS-070 se corrigió y validó por MAN-CORR-C08.

## 1. Hallazgos registrados
- M3: solapamiento sticky y tarjetas estrechas en móvil (QA-VIS-071).
- M4: solapamiento sticky (QA-VIS-073).
- M7: solapamiento sticky y espacios verticales excesivos de galerías (QA-VIS-076).
- M8: solapamiento sticky en móvil/tablet (QA-VIS-077).
- M9: solapamiento complementario registrado junto a M6/M9 (QA-VIS-078).
- M11: superposición sticky (QA-VIS-080).

## 2. Causa técnica común
El control `.manual-nav-toggle` permanece sticky en móvil/tablet (`top:8px`). La media query de `assets/css/style.css` aplica `scroll-margin-top:3.5rem` a `.manual-layout main [id]` y a `.manual-layout main .accordion`, pero no a encabezados h2/h3/h4 sin identificador. La inspección de HTML confirma encabezados sin ID en:
- M3: h3 «Datos de la orden de instalación» y «Registro de la información de instalación».
- M4: h2 de secciones y h3 «Selección de cables y terminales» / «Extensión del arnés».
- M7: h3 de funcionamiento general y diagnósticos.
- M8: h3 de diagnóstico y fallas comunes.
- M9: h3 de evaluación, localización, retiro/restauración, pruebas y registro.
- M11: h2 «Registro de IMEI y SIM» y «Pruebas con monitoreo».

La omisión del selector coincide con el tipo de elemento y el patrón visual reportado. No se requiere modificar cada encabezado ni asignar IDs artificiales.

## 3. Corrección propuesta
Extender la regla responsive existente para incluir `.manual-layout main h2`, `.manual-layout main h3` y `.manual-layout main h4`, con `scroll-margin-top:4.5rem`. El cambio se limita al breakpoint ≤850 px. El ID M2 incorporado por C08 se conserva como ancla estable; su regla específica puede integrarse en el selector compartido.

## 4. Pruebas requeridas
- M3/M4/M7/M8/M9/M11 en 390 y 768 px.
- Expandir todos los acordeones para incluir encabezados interiores.
- Desplazar cada h2/h3/h4 de `main` a `block:start` y medir separación con el borde inferior del botón sticky.
- Criterio: gap mínimo 8 px en todos los encabezados; sin error JS/consola.
- Confirmar que C08 M2 conserva gap ≥8 px en 320/360/390/430/768/850 y que el botón móvil sigue oculto en escritorio.
- Mantener pruebas de overflow y recursos en sus tareas existentes; C09 no reabre galerías ni contenido técnico.

## 5. Respaldos y alcance
- CSS previo a la implementación: blob SHA `18e130267b020ed6efdc3723b0b3714b22f022b7`.
- Los HTML de los seis módulos se inspeccionaron sin modificar.
- La implementación prevista afecta únicamente una regla CSS compartida y añade un script de QA. No se modifican fuentes DOCX/PDF, texto del manual ni `main`.

## 6. Estado
Auditoría completada; implementación pendiente. El cambio global se autoriza solo dentro del breakpoint móvil/tablet y con prueba geométrica por módulo. C08 permanece cerrada; C07 permanece bloqueada por aprobación técnica independiente.


## 7. Implementación — 2026-12-08
- Se amplió el selector móvil para incluir h2/h3/h4 en `main` y se unificó el offset en 4.5rem.
- Se retiró la regla específica M2 redundante; el ID M2 permanece como ancla.
- Se añadió `scripts/qa/sticky-heading-offset.cjs` y un job Chromium que mide todos los encabezados en M3/M4/M7/M8/M9/M11 a 390/768 px.
- `node --check`: PASS. Resultado Chromium posterior al commit pendiente.


## 8. Diagnóstico del primer QA Chromium — 2026-12-08
- Run `47982220142`, job `147194005663`, artifact `16132679258`: 12 páginas, 284 encabezados recorridos; todos los gaps geométricos fueron ≥31 px en M3/M4/M7/M8/M9/M11 a 390/768 px.
- El job quedó FAIL únicamente por dos avisos de consola `Permissions policy violation: compute-pressure is not allowed in this document` en M7, que contiene reproductores externos `youtube-nocookie.com`. No hubo encabezados solapados ni errores del código de navegación.
- Se ajustó el test para clasificar ese mensaje solo cuando el origen corresponde a un iframe YouTube presente; cualquier otro error de consola o JS sigue siendo bloqueante. Los avisos externos se conservan en el informe y no se ocultan.
- Se corrigió además la normalización de espacios en las etiquetas del reporte. QA focalizado de repetición pendiente.


## 9. Hallazgo adicional de título principal — 2026-12-08
La evidencia de M11 (run 47983357341, artifact 16134086355) detectó que el control sticky también se superpone al h1 del encabezado del módulo al navegar hacia él: botón top 8/bottom 56 px y h1 top 16/bottom 72 px en 360/390/768. El test anterior recorría h2/h3/h4 de main y no incluía h1; por eso no detectó esta superposición.
- Causa: `.container>header[id]` tiene scroll-margin, pero el objetivo real de `scrollIntoView` es `header h1`, que no heredaba el margen.
- Ampliación: incluir `.manual-layout .container>header h1` y `.manual-layout main h1` en el selector móvil.
- El test se amplía a M1–M12, 390/768 px, incluyendo títulos h1 y todos los h2/h3/h4.
- El workflow M11 ahora convierte `focus.overlap=true` en fallo, y se activa también cuando cambia el CSS.


## 10. Resultado final de QA — 2026-12-08
- Run `47983841176`, job `147199318625`: **PASS**, 24 páginas (M1–M12 en 390/768 px), 448 encabezados h1/h2/h3/h4 recorridos, 0 incidencias, 0 avisos externos. Artifact `16133677196`.
- Gap mínimo por módulo/viewport: 31 px; todos los encabezados quedaron al menos 8 px debajo del botón sticky.
- Run M11 `47983841371`, job `147199319559`: PASS, artifact `16134895107`; focus.overlap=false en 360/390/768/1366 px. M11: tres imágenes cargadas, cero rotas/alt ausentes, cero overflow y cero errores JS/consola.
- HTML5 run `47983841175` SUCCESS; CSS conformance run `47983841147` SUCCESS; navegación 230/230 PASS; QA M2 focalizado PASS.
- C09 COMPLETADA. Los hallazgos sticky QA-VIS-070/071/073/076/077/078/080 quedan corregidos en el alcance de solapamiento; diferencias de tarjetas/orden/espaciado no relacionadas permanecen en sus tareas originales.
