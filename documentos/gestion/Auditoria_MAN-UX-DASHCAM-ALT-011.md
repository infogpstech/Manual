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
