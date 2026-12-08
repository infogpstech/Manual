# Verificación de imágenes — M1

- Fecha: 2026-12-08.
- Rama: `redesign/manual-ux-2026-11-30`.
- Módulo: M1.
- Fase: verificación de imágenes posterior a la migración textual.
- Alcance: elementos gráficos presentes en `modulos/modulo1.html`; no se revisan módulos posteriores en esta actividad.

## Inventario del módulo

M1 contiene dos elementos `img`, ambos iconos de aviso:
- `assets/images/warning_icon.png`: triángulo amarillo con signo de exclamación.
- `assets/images/warning_icon1.png`: triángulo rojo con signo de exclamación.

Ambos archivos son PNG válidos, 1798 × 1963 px, con proporción aproximada 0.916:1. Los iconos se usan dentro de bloques de aviso acompañados por texto, por lo que `alt=""` es correcto como recurso decorativo y no duplica la información textual.

## Correspondencia semántica y ubicación

1. El icono amarillo acompaña «REGLA DE FUSIBLES». Su uso corresponde a una nota importante que requiere atención.
2. El icono rojo acompaña «Importante: la ubicación no es universal» y la instrucción de confirmar el circuito en el diagrama eléctrico antes de intervenir. La advertencia se relaciona con el riesgo de daño al sistema eléctrico si se ignora.

La asignación de colores coincide con el criterio del proyecto: amarillo para notas importantes; rojo para advertencias cuya omisión puede provocar daños eléctricos.

## Hallazgo dimensional y corrección

La regla general `.warning-icon` fijaba ambos recursos en 34 × 34 px. Como el archivo fuente tiene proporción 1798:1963, esa regla deformaba ligeramente el triángulo al forzar una altura cuadrada.

Corrección aplicada solo a M1:
- Se añadió la clase `.warning-icon--m1` a los dos iconos.
- Se conserva el ancho de 34 px y el espacio flex de 34 px.
- La altura pasa a `auto`, manteniendo la proporción original (aprox. 37.1 px a 34 px de ancho).
- No se cambiaron colores, archivos, orden ni contenido de los avisos.

## Comparación con fuente

El HTML de referencia contiene 115 páginas. Las páginas 5–8, que incluyen la introducción, presaberes, competencias y glosario de M1, apuntan a PNG de 4,946 bytes con el mismo SHA de marcador `86198cf2377bcb49ce9d61f5cdf5984548e822bf`; la página 5 inspeccionada es un marcador prácticamente vacío. Por tanto, esas páginas no aportan evidencia visual fiable para cotejar figuras del M1.

M1 no contiene figuras técnicas de contenido que requieran correspondencia fuente→web; sus únicos recursos gráficos son los dos iconos de aviso. Se registra la limitación del HTML fuente sin inventar equivalencias visuales.

## Observación editorial no modificada

El texto «Use siempre Add-a-Fuse» en el bloque de fusibles no aparece localizado literalmente en las fuentes DOCX/PDF revisadas y está registrado como afirmación universal sin respaldo directo. Se conserva sin alteración en esta fase; requiere decisión editorial/técnica separada. No se interpreta como fallo del icono amarillo.

## Resultado

- Inventario de imágenes M1: completado.
- Identidad, color y semántica de iconos: verificados.
- Proporción corregida en código.
- Figuras de contenido fuente: no hay figuras M1 publicadas; páginas de referencia 5–8 no permiten cotejo visual.
- QR en M1: no se identificaron.
- Pendiente: QA de navegador responsive de esta corrección y continuación con M2.

## Rectificación del inventario M1 y QA global (2026-12-08)

- El inventario anterior de dos elementos `img` quedó desactualizado. El HTML actual `modulos/modulo1.html`, blob `25412ed5d6e3799b389b86010d7d0de4832dbdc4`, contiene tres iconos:
  - Dos triángulos amarillos `warning_icon.png`, líneas 60 y 71, junto a notas importantes sobre red CAN y secuencias de encendido.
  - Un triángulo rojo `warning_icon1.png`, línea 149, junto a la advertencia de intervención del sistema eléctrico.
- Los tres iconos están acompañados por texto; `alt=""` es apropiado para su función decorativa.
- La regla global conserva 34 px de ancho y altura automática, manteniendo la proporción natural. El run global `48134449441` terminó con `chromium-responsive` success.
- No se ejecutó un job focalizado de geometría M1 en el run nuevo. El QA responsive global está aprobado; se conserva pendiente la decisión técnica/editorial registrada sobre la afirmación «Use siempre Add-a-Fuse».


## Cotejo Word Parte I y QA M1 vigente — 2026-12-08

- Se inspeccionaron `manual005.png`–`manual008.png`: los cuatro recursos tienen SHA idéntico `86198cf2377bcb49ce9d61f5cdf5984548e822bf` y muestran páginas prácticamente en blanco con marcadores azules; no son evidencia visual válida de las secciones M1.
- Como alternativa, se consultó `Manual Borrador_parte I.docx` mediante el artefacto `fuentes-texto-trazabilidad` ID `16214746499`. Los párrafos 114–157 contienen presaberes, fundamentos, componentes y conocimientos básicos; el inventario de medios no registra imágenes técnicas dentro de esas secciones. Las dos imágenes iniciales del DOCX son recursos de portada.
- HTML vigente M1 (`modulos/modulo1.html`, blob `2c7d407de1311f8c44a5849c3a411febe73e3d14`): tres iconos de aviso (dos amarillos y uno rojo), una tabla de ubicación de componentes; no contiene el glosario. El glosario se trasladó a M12 mediante commit `1c2b5c803a5ce01f260e4c75f6bac60733f55faf`.
- QA global run `48164736819` (commit del traslado): no se reportan fallos M1; el workflow general falla por incidencias M3/M6/M7/M10. La revisión anterior `48162724041` midió los tres iconos a 34×37 px (proporción natural 1798×1963), cero imágenes rotas/alt ausentes, cero overflow de página y cero errores JS. No hubo cambios CSS en el commit de traslado.
- Resultado: inventario/semántica/proporción de iconos M1 CERRADOS; el cotejo textual integral sigue PARCIAL por la limitación de páginas renderizadas, aunque el Word aporta el contenido fuente. La afirmación «Use siempre Add-a-Fuse» continúa abierta para decisión técnica/editorial.


## Reinicio MAN-AUDIT-M1-M12-RESTART-001 — inventario de fuente y geometría (2026-12-08)

- La referencia prioritaria \`documentos/fuentes/manual/manual.html\` enlaza una imagen de página por cada página 5–8; los cuatro PNG comparten SHA \`86198cf2377bcb49ce9d61f5cdf5984548e822bf\`. No se identifican fotografías, diagramas o figuras técnicas independientes en esas páginas.
- El texto fuente se distribuye en p.5 (introducción), p.6 (presaberes), p.7 (conocimientos y habilidades) y p.8 (términos/glosario). El glosario permanece trasladado al final de M12; no debe reinsertarse en M1.
- Inventario web vigente: tres iconos de aviso, dos amarillos y uno rojo, todos dentro de \`.warning-box\`. Recursos de 1798×1963 px; CSS de 34 px de ancho con altura automática, sin deformación por regla estática.
- No se confirma ninguna imagen fuente omitida ni fuera de contexto en M1. La validación de tamaño, alineación y flujo responsive queda pendiente de capturas comparativas PDF/Word/web.
- Se incorpora captura web focalizada en el workflow existente; manifiesto de geometría y capturas de 390/1366 px pendientes de ejecución e inspección.


## MAN-AUDIT-M1-M12-RESTART-001 — resultado renderizado (2026-12-08)

- PDF p.5–8 y Word Parte I p.6–9 inspeccionados visualmente: no contienen fotografías, diagramas ni figuras técnicas independientes.
- Web M1 a 1366/390 px: tres iconos cargados dentro de sus bloques, 34×37.11 px, proporción natural preservada (error 0.00029), sin overflow horizontal del documento ni errores de consola.
- La tabla móvil mantiene scroll interno accesible (520/308 px) sin desbordar la página; no es una secuencia de imágenes.
- No hay omisión ni reubicación de imágenes fuente confirmada. Inspección de capturas viewport independientes de advertencias pendiente por control sticky en fullPage.


## MAN-AUDIT-M1-M12-RESTART-001 — M1 cerrado (2026-12-08)

- Fuente PDF p.5–8 y Word Parte I p.6–9: cero imágenes técnicas/fotografías/diagramas; no hay recursos visuales fuente omitidos.
- M1 web: tres iconos de advertencia, dos amarillos y uno rojo, todos cargados y contextualizados, 34×37.11 px, proporción preservada.
- Capturas individuales móviles confirman que los iconos son visibles. No se detecta superposición del control de navegación en la vista normal.
- Cero overflow de documento en 1366/390 px y cero errores de consola. La tabla mantiene scroll interno en móvil.
- No se necesita cambio productivo por imágenes en M1.
