# Auditoría — MAN-CORR-C08
- Fecha: 2026-12-08.
- Fase: 3 — M2: modelos, pinout, periféricos e imágenes.
- Rama: `redesign/manual-ux-2026-11-30`; base protegida `main` (NO MODIFICAR).
- Hallazgo de origen: QA-VIS-070, inspección visual M2 en 390×844 y 768×1024.
- Archivos auditados: `modulos/modulo2.html`, `assets/css/style.css`, `scripts/qa/m2-peripherals.cjs`.

## 1. Hallazgo y causa
El botón móvil «Contenido» se mantiene sticky (CSS `.manual-nav-toggle`, `position:sticky; top:8px; z-index:30`). El desplazamiento se compensa en la media query con `scroll-margin-top`, pero el selector solo alcanza elementos con `id` y botones de acordeón. El encabezado M2 «2.3.6. Sensores de temperatura y nivel de combustible» no tenía `id` (HTML, línea 451), por lo que no recibía el margen y podía quedar debajo del botón al navegar hasta él.

## 2. Alcance y riesgo
- CSS, línea 23 del bloque móvil: `.manual-layout main [id]` no selecciona un encabezado sin identificador.
- HTML M2, apartado 2.3.6: `h3` sin ancla estable.
- Riesgo: ocultación parcial del título en móvil/tablet y pérdida de contexto al llegar al apartado.
- No se requiere cambiar el comportamiento del menú, su posición sticky ni la navegación de otros módulos.

## 3. Corrección delimitada
1. Asignar el ID único `m2-sensores-temperatura-nivel` al encabezado 2.3.6.
2. Añadir dentro de la media query móvil una regla específica para ese ID con `scroll-margin-top:4.5rem`, dejando intactos los offsets existentes.
3. Ampliar el QA focalizado M2 para medir la separación real entre encabezado y borde inferior del botón sticky. Aceptación: al menos 8 px en 320/360/390/430/768/850 px.
4. Mantener los criterios M2 ya aprobados: cuatro acordeones, seis galerías, 14 figuras, carga/alt, overflow y errores JS/consola.

## 4. Respaldos exactos
- `modulos/modulo2.html`: blob SHA `6b6ba36df8fa01ee4ec57d58b8f8d9c665364c98`.
- `assets/css/style.css`: blob SHA `377129f57d2c64446cc270e485e0dae5cb69dfd4`.
- `scripts/qa/m2-peripherals.cjs`: blob SHA `0bd4cdc0f5e4c4644bb97d28d5189d6db2e9c818`.
- Los cambios se limitan al ID, una regla responsive específica y la aserción geométrica del test.

## 5. Code Review y verificación
- El ID se usa una sola vez y no altera texto ni jerarquía.
- La nueva regla se limita a un selector de M2 dentro del breakpoint móvil/tablet; no cambia el resto de módulos.
- La prueba compara rectángulos renderizados del encabezado y botón sticky.
- `node --check` del script actualizado: PASS.
- QA Chromium posterior al commit: pendiente.

## 6. Estado
Hallazgo confirmado y causa identificada. La implementación se limita al alcance descrito. No se modifican fuentes DOCX/PDF ni `main`.


## 7. Resultado de verificación — 2026-12-08
- Run `47981590596`, job `147191932137`: **QA M2 PASS, 8 viewports, 0 incidencias**. Artifact `16132737052`.
- En 320/360/390/430/768/850 px se midió la separación real entre el encabezado 2.3.6 y el borde inferior del botón sticky: 32/32/32/32/31/31 px, respectivamente. El botón conserva `position:sticky`; no hay superposición.
- En 1024/1440 px el botón móvil permanece oculto; las galerías, figuras, imágenes/alt, overflow y errores JS/consola mantienen los criterios aprobados.
- HTML5 run `47981590769` SUCCESS; CSS conformance run `47981590624` PASS; navegación job PASS 230/230; axe job SUCCESS y M2 sin violaciones.
- Capturas móvil/escritorio revisadas desde el artifact. C08 queda COMPLETADA.


## 8. Consolidación común posterior
El offset específico de M2 se consolidó en MAN-CORR-C09 dentro del selector compartido para h2/h3/h4. El ID `m2-sensores-temperatura-nivel` permanece estable; C08 ya está verificada con gap de 31–32 px y no depende de una regla CSS exclusiva.
