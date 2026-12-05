# Auditoría parcial — MAN-IMG-GROUPS-AUDIT-003

- Fecha: 2026-12-03.
- Rama: `redesign/manual-ux-2026-11-30`.
- Evidencia principal: QA responsive run `47197732692`, commit probado `3e2fa1c61e569ff0aa41f45f38cd22d8afa1f7f1`, artefacto `qa-visual-manual-102` ID `15769619067`.
- Validación adicional tras lote 2C: run `47198210320`, commit `35be35b093e14002f5b216427f91f7a4fced0db3`, artefacto `qa-visual-manual-103`: PASS 69/69.

## Hallazgos M3 — testigos Check Engine y EPC
- La composición usa `.dashboard-warning-layout` con dos columnas, `minmax(0,1fr)` y columna EPC acotada; los contenedores establecen `min-width:0`, `max-width:100%`.
- En móvil 390 px, la lámina de siete testigos se renderiza a 228×101 px y el testigo EPC a 72×30 px. En escritorio 1366 px, la lámina se renderiza a 564×250 px y el EPC a 72×30 px.
- No se detecta overflow horizontal del documento en ninguno de los dos viewports (documentWidth 390/390 y 1366/1366).
- El grupo no utiliza scroll horizontal; la composición compacta mantiene la proporción natural de la lámina y deja EPC en una columna independiente.

## Otros grupos M3
- Tres secuencias de imágenes: 3, 2 y 4 imágenes, cada una en región con nombre accesible contextual y texto de indicación para desplazamiento.
- En 390 px, los grupos conservan altura de imagen de 260 px y usan scroll interno con hint; el documento no desborda.
- La pareja exterior de imágenes 21/22 tiene `role=region`, nombre accesible, foco por teclado y hint móvil. En 390 px: scrollWidth 812/clientWidth 308; en 1366 px cabe en 914/914 y el hint queda oculto.

## Cobertura automatizada adicional
El informe productivo identifica grupos de imágenes en M2 (4), M3 (3), M4 (4), M5 (7) y M7 (3), con regiones etiquetadas y hints. El ancho del documento coincide con el viewport en las pruebas productivas. No se detectaron imágenes rotas, atributos alt ausentes ni errores JS.

## Estado y límites
- **PASS automatizado:** no hay scroll horizontal no deseado del documento; los grupos con scroll interno tienen etiquetas y hints.
- **Revisión visual manual pendiente:** cotejar cada grupo M1–M11 con el texto y las fuentes, confirmar que el orden de imágenes sea correcto y que el scroll interno se justifique por legibilidad. No cerrar MAN-IMG-GROUPS-AUDIT-003 solo con la prueba automatizada.
- Punto de atención: M3 grupo 2 mide 924 px de scrollWidth frente a 914 px de clientWidth en escritorio; diferencia pequeña que debe confirmarse visualmente antes de cambiar el contenedor.


## Revalidación posterior
- Run `47198693799`, commit `59306d848f2e5948bdc85d90cb12872e78d68d5e`: 69/69 PASS, cero incidencias.
- La limpieza editorial M3 §3.1.1 no introduce overflow ni errores. El hallazgo de scrollWidth 924/clientWidth 914 en M3 grupo 2 escritorio permanece como observación visual menor para cotejo manual.
