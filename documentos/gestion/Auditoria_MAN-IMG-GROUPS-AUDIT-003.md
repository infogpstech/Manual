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


## Reauditoría visual sobre HEAD `bbf4f49c6fd76f45a8f4785f8872612f71ba7404` — 2026-12-05

### M3 — par exterior de inspección
- Se abrieron individualmente los assets `m1_inspeccion_de_vehiculo_21.png` (blob `6678b183b77388fe1c7768ec45b84cb75ac534f8`) y `m1_inspeccion_de_vehiculo_22.png` (blob `4626ee27613e557bc40ca4feb8874b6b062f73f0`). El primero muestra la vista frontal/lateral del vehículo y el segundo la vista posterior/lateral, ambos con anotaciones de inspección. Orden y complementariedad: PASS.
- HTML M3 §3.1.8.1: contenedor `.inspection-image-pair`, región con nombre accesible, foco por teclado y hint para desplazamiento móvil.
- CSS actual: flex sin wrap, gap 16 px, scroll interno horizontal, imagen a 260 px de alto con proporción natural. No hay indicios de recorte o deformación en los assets inspeccionados.
- La medición previa 924/914 no se reproduce mediante el CSS/medidas actuales; no se aplica un override especulativo. La suite responsive run `47523880703` está en curso y se añadirá su resultado cuando termine.

### Inventario del markup actual
- Revisión de clases de imágenes en M1–M12: no se encuentra uso actual de `.image-sequence`; M3 mantiene `.inspection-image-pair`; M5 `.figure-block-horizontal` contiene una sola figura con caption.
- Los conteos previos de secuencias/grupos del informe de 2026-12-03 deben considerarse históricos hasta cotejar los bloques consecutivos de imágenes del HEAD actual.
- Sin cambios HTML/CSS/assets en esta reauditoría.

### Pendiente
Cotejar bloques consecutivos de imágenes en M2/M4/M5/M7 con su texto y fuente, y revisar el resultado responsive actual antes de cerrar MAN-IMG-GROUPS-AUDIT-003.


## M2 — hallazgo de orden en la secuencia GV300 (2026-12-05)
- En `modulos/modulo2.html`, el grupo contiguo de líneas 116–120 muestra primero `m1_modelos_de_gps_y_sus_funciones_6.png`, cuyo propio rótulo es «IMAGEN 3», y después `m1_modelos_de_gps_y_sus_funciones_5.png`, que contiene «IMAGEN 1» y «IMAGEN 2».
- La fuente `Manual Borrador_parte I.docx` confirma que el texto presenta primero las imágenes 1 y 2 de la disposición de pines del conector y después la infografía lateral identificada como Imagen 3. Evidencia: artifact `15933674195`, archivo `docx_image_context.tsv` y extracción textual de la Parte I.
- Se crea MAN-IMG-GROUP-ORDER-004 para invertir únicamente el orden de esos dos contenedores. No se cambia el contenido ni se interpreta el pinout.


## Continuidad — cierre de MAN-UX-DASHCAM-ALT-016 y hallazgo M2
- MAN-UX-DASHCAM-ALT-016 queda completada en alcance automatizado: responsive 136/136, navegación 230/230, HTML5 SUCCESS, axe 28 escaneos/0 violaciones/0 críticas-serias (REVIEW por incomplete), Pages SUCCESS.
- M2 grupo GV300: corregido el orden de imagen 1/2 antes de imagen 3 mediante MAN-IMG-GROUP-ORDER-004. Code Review favorable; QA Chromium del commit funcional en curso.
- M3 par exterior ya inspeccionado. Pendiente reauditar bloques consecutivos en M4/M5/M7 y confirmar el resultado de QA del commit M2.


## Revisión visual manual — cierre 2026-12-05

### Funcionamiento real del agrupador
`assets/js/image-layout.js` procesa los hijos directos de `.text-block` y `.panel`. Cada secuencia de dos o más `.img-container` consecutivos se envuelve dinámicamente en `.image-sequence`, con `role=region`, nombre contextual, `tabIndex=0` y hint de desplazamiento. Por eso no se encuentra la clase en el HTML estático; el inventario de grupos del informe anterior sigue siendo válido.

### M2
- Cuatro grupos revisados: familias de unidades GPS retiradas; modelos vigentes; conectores GV300; botón de pánico físico/instalado. Todos tienen relación contextual.
- En el grupo de conectores, el orden original estaba invertido. MAN-IMG-GROUP-ORDER-004 corrigió a IMAGEN 1/2 antes de IMAGEN 3; QA completo PASS.

### M3
- Tres secuencias dinámicas revisadas: consumibles/terminales/adhesivo (1–3); collages de funciones y controles (14/15); vistas interiores y diagrama de asiento/herramientas (16–19). Todas son pertinentes y complementarias.
- La secuencia 14/15 mide 449 + 459 + 16 = 924 px, frente a 914 px disponibles en escritorio. El desplazamiento interno de 10 px es pequeño; ambas láminas contienen etiquetas y varias funciones, por lo que reducir la altura podría perjudicar legibilidad. Se conserva 260 px; no se cambia CSS.
- El par exterior 21/22 es un componente independiente con scroll interno en móvil; en escritorio ocupa aproximadamente 812 px y cabe en 914 px. La composición de testigos Check Engine/EPC mantiene su layout dedicado.

### M4
Cuatro secuencias revisadas: empalme y trenzado; arnés/encintado; tipos de terminal; aplicaciones de terminales en arnés, chasis y batería. Orden y relación visual aceptables; sin cambios.

### M5
Siete secuencias revisadas: herramientas; medidas de seguridad; herramientas aisladas/probador; tablero y uso de destornillador/protección de superficies; conectores y cables trenzados; herramientas/plásticos/desmontaje; palanca/panel de fusibles/desmontaje. Orden visual coherente; sin cambios.

### M7
Tres secuencias revisadas: relé y vista de terminales; conector de ejemplo y diagrama; diagrama para motocicleta e interruptor corta corriente. Parejas complementarias; sin reordenar contenido técnico.

### Resto de módulos
M1, M6 y M8–M11 no presentan secuencias de `.img-container` consecutivos que active este agrupador. No se añaden wrappers manuales ni CSS.

## Resultado
- Revisión manual completada para el inventario productivo indicado.
- No se detectan otros errores de orden o agrupación que justifiquen cambios.
- QA del commit funcional M2: HTML5 SUCCESS; responsive 136/136, 0 incidencias; navegación 230/230; axe 28 escaneos, 0 violaciones/0 críticas-serias (REVIEW por incomplete); Pages SUCCESS.
- **Estado:** COMPLETADA. No se modificó CSS ni JS.
