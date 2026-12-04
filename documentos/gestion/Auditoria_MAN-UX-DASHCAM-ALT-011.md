# Auditoría — MAN-UX-DASHCAM-ALT-011, limpieza de figuras en verificación M12

- Fecha: 2026-12-04.
- Rama: `redesign/manual-ux-2026-11-30`; HEAD de inicio: `99707da43ae2cb2cffecc7de58da1be43e71fdc6`.
- Archivo: `modulos/modulo12.html`, blob fuente `ee311e8ac661061c3700653f7f47529b6123284d`.
- Respaldo exacto no referenciado: blob `ee311e8ac661061c3700653f7f47529b6123284d`.

## Hallazgos confirmados

| Línea | Estado actual | Evidencia fuente | Corrección delimitada |
|---:|---|---|---|
| 88–89 | Dos figuras consecutivas usan el mismo asset `dashcam_3e069ce2677dd5c8.webp` y el mismo alt extenso | DOCX Parte Dashcam, párrafo 258, contiene image27 e image29 con SHA-256 idéntico `3e069ce2677dd5c8fa3dc4ccc494a0c6f6cc63ebd7d82019926f256934e99329` | Mantener una sola referencia; describir la escena visible como carretera arbolada en entorno montañoso. |
| 87 | El párrafo de comunicación celular inicia con texto OCR «XC4000-07405Live VideoG4 Jing Gang Ao Gao Su» duplicado antes del texto técnico | El texto extraído del DOCX contiene solo el párrafo de verificación de comunicación; el texto «XC4000-07405 / Live Video» aparece en la capa de texto de PDF asociada a la imagen/elemento gráfico, no en el párrafo DOCX | Retirar únicamente la cadena OCR ajena al párrafo; conservar íntegro el texto de verificación del DOCX. |
| 90 | El alt del asset `dashcam_fae3a425bd805255.webp` repite el texto OCR de comunicación celular | Inspección visual de image30.png (855×566) muestra la unidad JC371 y tres indicadores etiquetados Red, Green y Blue | Sustituir por alt descriptivo de la unidad y sus indicadores LED rojo, verde y azul. |

## Verificación visual de contexto
- image27/image29: duplicado visual exacto, 340×262; escena de carretera arbolada/montañosa. La repetición en dos figuras contiguas no añade información.
- image30: diagrama de la unidad JC371 con indicadores LED identificados Red/Green/Blue; no es una fotografía de la carretera ni un texto de verificación.
- La cadena «XC4000-07405 Live Video» no forma parte del párrafo DOCX; es ruido de extracción OCR de la fuente PDF.

## Alcance autorizado
1. Eliminar una sola figura duplicada consecutiva (sin eliminar el asset del repositorio).
2. Corregir el alt de la figura restante y el alt de image30 para describir el contenido visible.
3. Retirar la cadena OCR ajena al párrafo y mantener exactamente el texto técnico original del DOCX.
4. No cambiar imágenes, pasos eléctricos, pinouts, valores ni instrucciones de instalación.
5. No modificar otros alt de M12 en esta subfase.

## Riesgos y controles
- No se declara que las imágenes tengan procedencia OEM confirmada. La corrección solo mejora correspondencia/alternativa textual y elimina una repetición exacta.
- El respaldo se conserva como blob exacto `ee311e8ac661061c3700653f7f47529b6123284d`; comparación posterior obligatoria.
- QA responsive, errores JS, imágenes rotas y axe deben ejecutarse después del cambio. Beta/lector de pantalla manual permanece pendiente.



## Resultado de implementación y QA — 2026-12-04
- Commit funcional M12: `eaebd33fd8ab5a3049017f50def3c098062b867b`; blob final `3b8b18632e4621cbaebe9a1a3ca3a4046a946c4e`.
- Diff frente al respaldo: únicamente `modulos/modulo12.html`, +4/-4 líneas. Se elimina la segunda figura consecutiva idéntica, se limpia la cadena OCR del párrafo y se corrigen dos alt. No se cambia texto técnico fuente.
- Revisión estática: 23 IDs únicos; HTML balanceado (332 tags de apertura/cierre); 28 referencias de imagen, 28 nombres únicos, todas las rutas existen; una sola referencia al asset de carretera; cadena OCR retirada del párrafo/alt objetivo.
- QA run `47355223257` SUCCESS: 84 ejecuciones, 0 incidencias. M12 a 390/768/1366 px: HTTP 200, sin overflow, 28 imágenes, 0 rotas, 0 alt ausentes, 0 errores de página/consola. Navegación/teclado SUCCESS.
- axe-core del mismo run: 0 violaciones y 0 hallazgos críticos/serios. M12 móvil conserva un `incomplete` de `color-contrast` porque axe no puede determinar el fondo de celdas parcialmente cubiertas por la tabla/scroll; M12 escritorio 0 incomplete. No es una violación confirmada ni fue introducida por este cambio.
- Pages run `47355222269` SUCCESS.
- Beta/lector de pantalla manual sigue pendiente. MAN-UX-DASHCAM-ALT-011 cerrada para esta corrección puntual.


## Revalidación de cierre (2026-12-04)
- HEAD M12 conserva una sola referencia a la carretera y el alt descriptivo; el diagrama LED tiene alt contextual y la cadena OCR no aparece en el párrafo ni en los alt objetivo.
- QA run `47374643241`: M12 390/768/1366 sin overflow, imágenes rotas, alt ausentes ni errores; axe sin violaciones ni hallazgos fatales, con una comprobación incompleta de contraste de tabla móvil; Pages `47374639636` SUCCESS.
