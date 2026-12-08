# Auditoría visual M10 — MAN-M10-VISUAL-001

## Alcance
Comparación de `modulos/modulo10.html` con las páginas fuente 66–73 y 94–98 indicadas por `scripts/qa/visual-m10.cjs`, además de inspección de las secciones y recursos visuales.

## Estado del módulo web
- M10 contiene cuatro acordeones: VAG, Toyota/Lexus, BMW/Mini y glosario.
- El HTML no contiene elementos `img`; no hay fotografías ni diagramas embebidos en el módulo.
- El contenido visible es principalmente texto técnico, listas y tablas de referencia.

## Hallazgos de las fuentes
- Página 66: QR y testigos de tablero (candado, EPC y Check Engine).
- Páginas 67–68: esquema y fotografía de fusilera Ford Territory.
- Páginas 69–73: diagramas/fotografías de relés y ejemplos de instalación en vehículos.
- Páginas 94–98: fotografías de conectores, arneses y componentes de instalación.
- La relación exacta de esas figuras con las tres subsecciones actuales de M10 no está establecida. Algunas parecen corresponder a módulos M6/M7, por lo que no deben insertarse en M10 sin confirmar su contexto.

## Riesgo y decisión
- Existe una brecha entre las páginas fuente capturadas por la prueba M10 y el HTML actual sin imágenes.
- No se considera confirmado que todas las 13 páginas sean contenido visual propio de M10; la lista de páginas puede contener material de otros módulos.
- No se insertan sustitutos ni se reutilizan imágenes de M6/M7 hasta mapear cada figura con su encabezado, fabricante y texto fuente.

## QA
- Workflow: `qa-visual-m10.yml`; script: `scripts/qa/visual-m10.cjs`.
- La prueba renderiza 13 páginas fuente (66–73, 94–98) y M10 web en 360, 390, 768 y 1366 px; comprueba carga de fuentes, acordeones, errores JS, imágenes rotas, overflow y solapamiento de navegación.
- Resultado pendiente de ejecución.


## Resultado de renderizado M10 — PASS técnico / mapeo pendiente

- Run: `48134253218`; artifact `qa-visual-render-m10-2`, ID `16200753919`.
- Se renderizaron 13 páginas fuente (66–73, 94–98) y cuatro capturas web (360, 390, 768 y 1366 px).
- Resultado: cero imágenes rotas, cero overflow, cero errores JS/consola, cinco acordeones, sin solapamiento del encabezado con el control de navegación.
- Corrección del inventario: M10 tiene cinco acordeones, no cuatro, y cero imágenes en el HTML.
- La inspección de páginas 66–73 confirma que incluyen imágenes de fusilera, relés, motocicleta, empalmes y conexiones que coinciden con material ya presente en M7/M4/M6. Las páginas 94–98 también muestran conectores/arneses y equipo de instalación, con posible correspondencia a M6.
- Por tanto, la lista `SOURCE_PAGES` de `visual-m10.cjs` es contextual y no puede tratarse como fuente exclusiva de M10. No se insertan esas figuras en M10 ni se duplican en otros módulos.
- Pendiente: identificar en la fuente Word/PDF la ubicación exacta de los contenidos VAG, Toyota/Lexus y BMW/Mini, o corregir el mapeo de páginas del workflow. M10 queda abierto solo por esta correspondencia documental; la presentación responsive del HTML está aprobada.

## MAN-M10-SOURCE-001 — correspondencia de contenido y páginas fuente (2026-12-08)

- HTML actual: `modulos/modulo10.html`, blob `913c8c361546e354a7f9885f2fdae0d017ee00bc`.
- Se cotejaron las páginas 6–11, 66–76 y el registro de páginas 94–98 en `documentos/fuentes/manual/manual.html`.
- La prueba visual M10 que usa páginas 66–73 y 94–98 mezcla contenido de otros módulos: las páginas 66–73 contienen material de bomba/relés, señales y casos ya asignados principalmente a M7; las páginas 75–76 corresponden a vehículos no aptos y restricciones tratadas en M9. Las páginas 94–98 incluyen material visual de conectores/arneses y no constituyen una fuente exclusiva de M10. No deben insertarse estas figuras en M10 por el mero hecho de estar listadas en `visual-m10.cjs`.
- El HTML M10 no contiene elementos `img`; la revisión visual confirma que no hay figuras embebidas ni recursos faltantes identificables para sus secciones VAG, Toyota/Lexus y BMW/Mini. Esos tres apartados no se localizaron con esos nombres en el texto extraído de la fuente HTML consultada; tratarlos como contenido ampliado de la versión web pendiente de validación editorial, no como figuras omitidas.
- El glosario web de M10 contiene 19 entradas. La fuente p.8 contiene 14. Se observan cambios de numeración y ampliaciones; el concepto «Pruebas de Plataforma» (entrada 12 de la fuente) no aparece como entrada independiente en el glosario web. M10 añade «Datos de Orden de Trabajo» y desarrolla otras definiciones. Registrar para conciliación de contenido, no como error visual.
- La sección 10.5 «Control documental y versiones» describe versiones del PDF y del sitio web, es decir, el historial editorial del propio manual y no contenido técnico para el instalador. Revisar su pertinencia conforme a la norma de pureza del contenido y economía del lenguaje.
- Estado: ABIERTO para conciliación de fuente y revisión editorial. No se modificó HTML/CSS/JS ni recursos.

## MAN-M10-EDIT-001 — metatexto en control documental (2026-12-08)

- La sección 10.5 «Control documental y versiones» y la fila «Documento PDF: creación del manual…» describen la historia editorial y la estructura del documento, no un procedimiento o concepto técnico del instalador.
- Recomendación: retirar del contenido formativo web o trasladar a un registro de gestión/versionado fuera del manual de consulta, si el proyecto requiere conservar ese historial.
- Estado: ABIERTO.

## QA vigente de M10

- Run `48134253218`, artefacto `qa-visual-render-m10-2`, ID `16200753919`.
- Renderizó 13 páginas fuente y capturas web en 360/390/768/1366 px; cero imágenes rotas, cero overflow, cero errores JS/consola y sin solapamiento del encabezado con la navegación.
- Se confirma inventario correcto de cinco acordeones y cero imágenes en el HTML. QA responsive del contenido web aprobado; la correspondencia de fuente permanece abierta.

## Implementación M10 — retiro del historial editorial — 2026-12-08

- Se retiró el acordeón 10.5 «Control documental y versiones» del contenido técnico.
- La tabla de versiones se conservó en `documentos/gestion/Historial_versiones_manual.md`.
- El módulo mantiene cuatro acordeones formativos y el glosario de 19 términos.
- Verificación manual: no queda el encabezado 10.5; 12 div abiertos y 12 cerrados.
- Commits: historial `f149e3a7e01555f565c3baa65a1133977ad6f651`; módulo `9fad5aca2d5ed5e15ec29ffed88ba2530cb26bad`.



## Implementación MAN-M10-GLOSSARY-001 — retirar glosario duplicado — 2026-12-08

- El glosario de referencia está en M1: se verificó que los 14 términos originales de la página 8, incluida «Pruebas de Plataforma», permanecen en `modulo1.html`.
- M10 repetía 19 términos en el acordeón 10.4; se retiró ese bloque completo para evitar duplicación y mantener la ubicación del glosario en M1.
- Se conservaron los tres apartados de fabricantes. Su trazabilidad sigue abierta porque el HTML fuente contiene ejemplos de fabricantes en otros módulos, pero no se localizaron los tres encabezados con esos nombres.
- M10 queda con tres acordeones; 9 div abiertos y 9 cerrados.
- Commit: `7fa73d98fc333d155f296b3704acb4fa1fe92aae`.


## Trazabilidad con Word Parts V–VI — 2026-12-08

- Parte V menciona Audi, Volkswagen, Mercedes-Benz y BMW en el apartado de bombas de combustible con alimentación temporizada.
- Parte VI menciona BMW, Mercedes-Benz y Porsche en la recomendación de no intervenir sistemas de bloqueo cuando no exista un método seguro y comprobado.
- No se localizaron menciones de Toyota, Lexus ni Mini en el texto extraído de las partes I–VII.
- Los tres apartados actuales de M10 son advertencias generales y no contienen pinouts ni instrucciones específicas de conexión. Se conservaron sin atribuirles respaldo documental no localizado.
- Estado: trazabilidad parcial; confirmar si Toyota/Lexus y Mini son ampliaciones aprobadas o si deben retirarse en una etapa autorizada.


## Aclaración de alcance — 2026-12-08

- Se ajustó el párrafo introductorio de M10 para indicar que las tres secciones contienen precauciones generales y no procedimientos específicos por marca/modelo ni sustituyen documentación OEM.
- Se mantienen los apartados VAG, Toyota/Lexus y BMW/Mini sin pinouts ni instrucciones de conexión. La trazabilidad de Toyota/Lexus y Mini sigue sin respaldo textual localizado en Partes I–VII.
- Commit HTML: `35f2699a5cabd420101d40821574b56b69ce6aee`.
- Estado: PARCIAL; la aclaración reduce el riesgo de interpretar los apartados como procedimientos OEM, pero falta confirmar si las marcas no citadas son ampliaciones aprobadas.


## MAN-M10-QA-002 — contraste y estructura sin tabla (2026-12-08)

- El módulo M10 vigente contiene tres acordeones y cero elementos <table>/<td>. La auditoría de contraste esperaba diez celdas en una tabla que ya no existe; produjo dos falsos bloqueos (390 y 1366 px).
- Se retiró únicamente la expectativa de celdas para M10. Se mantiene la comprobación de contraste de las tablas reales M8/M12 y el escaneo axe-core de M10.
- Run 48155733631: 28 escaneos, cero violaciones axe-core; dos bloqueos de expectativa M10 corregidos. Las reglas incomplete color-contrast y frame-tested siguen requiriendo revisión manual.


## MAN-M10-SOURCE-004 — páginas 66–73 y 94–98 descartadas como fuentes M10 (2026-12-08)

- Artefacto qa-visual-render-m10-12: las páginas 66–73 son apartados de combustible/ignición/relés/motocicletas de M7; las páginas 94–98 contienen pruebas manuales, automáticas, documentación y monitoreo de M3.
- Por tanto, la selección anterior de 13 páginas no acredita contenido de M10 y no debe utilizarse para mover ni duplicar figuras.
- M10 web: tres acordeones (VAG, Toyota/Lexus, BMW/Mini), sin imágenes ni tablas. Render en cuatro viewports PASS, cero overflow/roturas/errores.
- Siguiente método: extraer texto de todos los Word/PDF fuente y generar índice con número de página, método de OCR, tablas y medios. Buscar términos de fabricante y cotejar página antes de cambiar M10.
- Estado: fuente exacta M10 NO LOCALIZADA; sin cambios de contenido hasta obtener evidencia.


## MAN-M10-TRACE-002 — cotejo exhaustivo de texto y contexto visual (2026-12-08)

- Fuente de extracción: workflow `Extraccion de fuentes del manual`, run 48157394134 SUCCESS; artifact `fuentes-texto-trazabilidad`, ID 16214746499. Incluye texto extraído de Manual Borrador.pdf y Word Partes I–VII, con índice de imágenes y coincidencias Word→HTML.
- Hallazgos textuales confirmados:
  - Parte V, párrafo 82 y PDF p.66: menciona Audi, Volkswagen, Mercedes-Benz y BMW en el contexto de bomba de combustible con alimentación temporizada. El procedimiento detallado y sus figuras pertenecen al bloque de instalación/corte de M7; no constituyen una sección independiente M10.
  - Parte VI, párrafo 34 y PDF p.75: menciona BMW, Mercedes-Benz y Porsche dentro de una precaución general para vehículos de alta gama/exóticos cuando no existe un método de bloqueo comprobado; el contexto pertenece a M9.
  - No se localizaron Toyota, Lexus, Mini ni Seat en el texto de las Partes I–VII ni en la extracción textual del PDF completo. Seat solo aparece en el encabezado web «Grupo VAG (Volkswagen, Audi, Seat)», sin mención fuente localizada.
- Implicación editorial: los apartados M10.1–10.3 son ampliaciones precautorias de la web; solo Audi/VW/BMW tienen menciones fuente relacionadas, pero en otros módulos y contextos. Toyota/Lexus, Mini y Seat no tienen respaldo textual localizado. No retirar ni reescribir sin decisión editorial; conservar su carácter de precaución general y no presentarlos como procedimientos OEM.
- Cotejo visual: el artefacto anterior 16212423284 capturó páginas 66–73 y 94–98, que mezclan material de M7/M3 y no prueban omisiones gráficas de M10. El HTML M10 contiene tres acordeones de texto, sin imágenes ni tablas. Las capturas mobile 390 y desktop 1366 muestran tarjetas legibles, secuencia coherente y sin overflow. No se identifican figuras de M10 que deban añadirse; no duplicar diagramas de M7/M9.
- Corrección auxiliar: `scripts/qa/visual-m10.cjs` se actualizó para renderizar únicamente páginas contextuales 66 y 75, y rotularlas como referencias cruzadas de M7/M9, no como páginas fuente exclusivas de M10. Run actualizado 48160079099 en ejecución al registrar esta nota; completar evidencia y resultado en la siguiente actualización.
- Estado: paridad gráfica M10 sin omisiones identificables; trazabilidad de las ampliaciones por marca parcialmente no sustentada y requiere decisión editorial. No se modificó el contenido productivo de M10.


## MAN-M10-TRACE-002 — render contextual corregido y cierre de cotejo visual (2026-12-08)

- Workflow `qa-visual-m10.yml`, run 48160079099, job 147809956802 SUCCESS; artifact `qa-visual-render-m10-14`, ID 16214258110, generado desde commit `4f1876c05a100a582bd2db6b7e5b6a1b28da9314`.
- El artifact contiene solo dos páginas fuente contextuales: PDF/HTML p.66 y p.75, ambas cargadas a 918×1188 px. La nota del reporte aclara que p.66 es contexto VAG de M7 y p.75 es contexto de vehículos de alta gama de M9; no son páginas exclusivas de M10.
- M10 web renderizado en 360/390/768/1366 px: tres acordeones; cero imágenes y tablas; cero imágenes rotas, cero overflow, cero errores JS/consola y cero solapamiento del encabezado con el control de navegación.
- Inspección de capturas móvil y escritorio: jerarquía de título, párrafo introductorio y tres acordeones legible; botones con ancho disponible, párrafos contenidos y secuencia consistente. No se identifican imágenes fuente correspondientes a estas tres precauciones generales ni omisiones gráficas demostrables. No insertar QR, diagramas de relés, fusileras o arneses de M7/M3.
- Se descarta como evidencia de paridad M10 el artifact anterior 16212423284 (13 páginas 66–73/94–98): mezclaba secciones de M7/M3.
- Resultado visual: PASS para la presentación actual de M10 y para el mapeo de páginas contextuales. Trazabilidad editorial: PARCIAL; Toyota/Lexus, Mini y Seat no se localizaron en el texto fuente, y BMW/VAG aparecen en contextos de otros módulos. Requiere decisión del responsable antes de retirar o ampliar contenido.
- No se modificaron `modulos/modulo10.html`, CSS, JS ni recursos productivos.


## MAN-QA-EXPECTATIONS-002 — aserción de scroll M10 obsoleta (2026-12-08)

- El run global `48162724041` reportó una incidencia en M10/390: falta una indicación visible de desplazamiento horizontal.
- La inspección del HTML productivo y del resultado del mismo run confirma que M10 tiene tres acordeones (VAG, Toyota/Lexus y BMW/Mini), cero imágenes y cero tablas; `tables=[]` y `tableScrollHints=[]`. No existe un bloque desplazable que requiera indicación.
- La captura `production-module-m10-390.png` muestra los tres acordeones completos, sin overflow horizontal y sin contenido recortado.
- Clasificación: expectativa de QA obsoleta; el indicador solo debe exigirse cuando exista una tabla o contenedor desplazable. No se requiere modificación productiva de M10.
