# Auditoría MAN-ELECTRICAL-CONTENT-102 — lote 10, Parte I (unidades obsoletas)

- Fecha: 2026-12-05.
- Rama: redesign/manual-ux-2026-11-30; HEAD auditado: a6e78b40a311dec379b512660ae2dff0f10a0132.
- Fuente primaria: documentos/fuentes/Manual Borrador_parte I.docx, sección II, apartados 1.1 «Unidades Descontinuadas y Reemplazo Técnico» y 1.2 «Protocolo ante Unidades Obsoletas».
- Destino: modulos/modulo2.html, bloque «Unidades Descontinuadas», línea 58 y párrafo inmediato, SHA 114b1b08eaabbf52754737103224598bab58ec37.
- Método: comparación de extracción textual DOCX contra HTML vigente y revisión del contexto inmediato. No se modificó producción durante esta auditoría.

## Hallazgo confirmado

El HTML vigente define las unidades descontinuadas como dispositivos retirados del catálogo para nuevas instalaciones, pero no contiene el protocolo operativo que sí aparece en la fuente: ante una unidad descontinuada con fallas de comunicación, reinicios constantes o daños físicos, reportar el hallazgo a Central de Monitoreo y a un superior, y gestionar el reemplazo por un modelo vigente en lugar de plantear la reparación como procedimiento estándar.

- Evidencia de fuente: Parte I, §II.1.2. La fuente indica que el procedimiento estándar no es la reparación sino el reemplazo total por un modelo vigente, después de reportar el hallazgo a Central de Monitoreo y a un superior.
- Estado en HTML: ausente; el apartado solo define qué significa «Unidades Descontinuadas».
- Dependencias: catálogo y compatibilidad de modelos vigentes; registro en Orden de Trabajo; comunicación con Central de Monitoreo y superior.
- Impacto: falta trazabilidad operativa y puede dejar al técnico sin criterio documental ante un equipo obsoleto con fallas.
- Riesgo editorial: no agregar condiciones de garantía, autorizaciones, tiempos, responsables nominales ni excepciones que la fuente no define.

## Comprobaciones de cobertura de Parte I

- M1 cubre los presaberes, componentes GNSS/GSM, diferenciación entre navegación y rastreo, competencias y glosario operativo. La fuente usa «Ubicación (Pooling)»; M1 emplea «Consulta de ubicación» con definición equivalente. No se fuerza el término «Pooling» porque la fuente no aclara si es una denominación intencional o una errata.
- M2 cubre unidades descontinuadas, modelos en uso GV300W/GV310LAU, GV58LAU y GV75W, variantes, funciones, conexión rápida y tablas de pines. La documentación de tensión y pines se condiciona a modelo/revisión y etiqueta del equipo.
- No se detecta en este alcance otra omisión textual que justifique reescribir M1/M2 o duplicar contenidos ya cubiertos.
- Los bloques de herramientas de Parte I y recepción/instalación repartidos en Partes II–IV tienen auditorías focalizadas previas; no se reabren en este lote.

## Acción derivada

Añadir un párrafo acotado bajo «Unidades Descontinuadas» que reproduzca el criterio de reporte a Central de Monitoreo y superior y el reemplazo por modelo vigente cuando se presenten los síntomas enumerados. Mantener intactos modelos, tablas de pines, imágenes y demás procedimientos.

## Respaldo exacto

- Archivo: modulos/modulo2.html.
- Blob previo a modificación: 114b1b08eaabbf52754737103224598bab58ec37.
- Coincide con el archivo del HEAD auditado a6e78b40a311dec379b512660ae2dff0f10a0132.

Estado: auditoría completada; implementación, comparación, Code Review y QA pendientes.

 
## Implementación
- M2 recibe un único párrafo inmediatamente después de la definición de «Unidades Descontinuadas».
- El texto incluye únicamente fallas de comunicación, reinicios constantes o daños físicos, reporte a Central de Monitoreo y a un superior y reemplazo por un modelo vigente como procedimiento estándar.
- No se agregan condiciones de garantía, tiempos, autorizaciones ni excepciones.
- Comparación post-cambio, Code Review y QA pendientes.

 
## Cierre de lote 10 — Parte I / M2 (2026-12-05)
- Estado: **COMPLETADO** para implementación, comparación, Code Review y QA automatizado.
- HEAD funcional validado: beef7a4d78320f7575867fd905f1efbc710df0fb.
- Diff funcional: una única inserción en M2 bajo «Unidades Descontinuadas», sin eliminaciones; backup previo exacto `114b1b08eaabbf52754737103224598bab58ec37`.
- Code Review: favorable. Texto limitado a los síntomas de fuente (fallas de comunicación, reinicios constantes, daños físicos), reporte a Central de Monitoreo y superior y reemplazo por modelo vigente. Sin condiciones inventadas.
- HTML5 run `47459474065`: SUCCESS; 154 mensajes informativos, 0 errores y 0 warnings.
- CSS tinycss2: 0 errores.
- Responsive Chromium run `47459474102`: SUCCESS, 136 ejecuciones, 0 incidencias.
- Navegación/teclado: SUCCESS, 200/200.
- axe-core: SUCCESS, 26 escaneos, 0 violaciones, 0 críticas/serias; quedan 7 comprobaciones incomplete en M2/M7/M8/M10/M12, incluyendo el iframe externo de M7. REVIEW/incomplete no se presenta como certificación WCAG.
- GitHub Pages run `47459472964`: build, report y deploy SUCCESS; URL publicada: https://infogpstech.github.io/Manual/.
- `main` permanece intacta en `9371492ebe968f9b4f6913d1d6f5e319c5e063e9`.
- Beta físico y lector de pantalla siguen pendientes según `Pruebas_Beta_Manual.md`; son validaciones manuales externas y no se consideran ejecutadas.
- Siguiente: continuar el cotejo de contenido fuente aún no verificado en Partes I–IV, evitando duplicar los lotes/auditorías cerrados y respetando las exclusiones técnicas de OEM.
