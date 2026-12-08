# Verificación de imágenes — M2

- Fecha: 2026-12-08.
- Rama: `redesign/manual-ux-2026-11-30`.
- Módulo: M2.
- Fase: verificación de imágenes posterior a la migración textual.
- Alcance: recursos de `modulos/modulo2.html`, comparación directa con páginas 9–13 del HTML de referencia y revisión contextual de galerías de periféricos.

## Inventario estático

- 36 elementos `img` en M2.
- 33 rutas de imagen únicas.
- Las 36 referencias apuntan a archivos existentes en `assets/images/`; no se detectaron rutas ausentes.
- Los tres elementos sin texto alternativo son iconos de advertencia con `alt=""`, acompañados por texto que comunica la advertencia; se consideran decorativos.
- No hay elementos `iframe`/`video` ni referencias a QR/YouTube en M2.

## Cotejo de modelos — fuente PDF/HTML páginas 9–13

| Página fuente | Elementos visibles | Destino web | Resultado |
|---|---|---|---|
| 9 | GV55/GV100, GV300, GMT100 y CalAmp | `m1_modelos_de_gps_y_sus_funciones_1.png`, `_2.png` | Correspondencia presente |
| 10 | GV300W, GV310LAU, GV58LAU y GV75W | `_3.png`, `_4.png` | Correspondencia presente |
| 11 | Conector 1–8/9–16, etiqueta/pinout GV310LAU y referencia de tierra | `_5.png`, `_6.png`, `_7.png`, `m2_arnes_gv300_conexiones_fuente.png` | Correspondencia temática presente |
| 12–13 | Etiquetas y arneses GV58LAU/GV75W | `_8.png`, `_11.png` y figuras de arnés | Correspondencia presente |

### Recortes del compuesto de modelos de página 9

La referencia `m1_modelos_de_gps_y_sus_funciones_1.png` aparece dos veces. No es una duplicación accidental: las clases `.m2-model-order-crop--front` y `.m2-model-order-crop--rear` muestran recortes distintos del mismo compuesto. El primero presenta GV55/GV100 y GV300; el segundo, CalAmp. La figura GMT100 usa `_2.png`. Se conservaron ambas apariciones porque reproducen la composición y el orden del documento fuente.

## Periféricos

- Botón de pánico: cuatro imágenes muestran el pulsador, variantes de botón, empalme y ejemplo instalado; los contenidos coinciden con sus textos alternativos.
- Antena GPS: la antena externa y el conector de la unidad están representados; las imágenes coinciden con el contenido descrito.
- Micrófono: accesorio, conductores MICP/AGND, conector, tabla de pines y dos ejemplos de ubicación están presentes.
- Parlante: accesorio, asignación de conductores/pines y ubicación en cabina están representados.
- Buzzer, sensor de temperatura y sensor de nivel de combustible: las figuras corresponden a los periféricos descritos.

## Hallazgo de seguridad pendiente

Las dos imágenes de ubicación del micrófono muestran áreas próximas al pilar A/parabrisas y al conjunto de luz de cabina. Es necesario validar la zona de despliegue de airbags frontales y de cortina para cada vehículo antes de considerar esas ubicaciones como instrucciones universales. No se movieron ni editaron las imágenes; la validación OEM y la política de aviso/consentimiento de audio permanecen como dependencias técnicas y de privacidad.

## Iconografía

Los tres avisos de M2 utilizan el triángulo rojo para precauciones sobre alimentación, identificación de conductores y conectores dañados. La consecuencia potencial de ignorar esas advertencias puede afectar el equipo o el sistema eléctrico; la clasificación es coherente con la regla de iconografía del proyecto. Se mantiene el recurso decorativo con texto alternativo vacío, porque el mensaje está escrito junto al icono.

## Verificación responsive

- El test focalizado `Chromium · QA focalizado de periféricos M2` del workflow `QA visual responsive del manual` concluyó PASS.
- El test valida las galerías y los ocho anchos definidos por el proyecto.
- No se modificó el código productivo de M2 durante esta revisión.

## Resultado y siguiente paso

- Cotejo de imágenes de modelos de páginas 9–13: completado.
- Periféricos y correspondencia con textos alternativos: inspeccionados.
- Recursos ausentes: ninguno.
- Duplicaciones: las dos apariciones del compuesto de modelos y los tres iconos de aviso tienen función contextual; no se eliminan.
- Pendiente: validación OEM de las ubicaciones del micrófono y política de privacidad de audio.
- QR/YouTube: no hay QR en M2.
- Continuar con M3. El fallo del test de secuencia de imágenes de baterías M3 se revisará en esa etapa.


## Reauditoría de modelos GPS — MAN-AUDIT-M1-M12-RESTART-001 (2026-12-08)

- Fuente visual: \`documentos/fuentes/manual/manual.html\`, página 9 (imagen de página \`manual009.png\`). Presenta GV55/GV100, GV300, GMT100 y CalAmp en el mismo bloque, después de la descripción y antes del protocolo de reemplazo.
- El recurso \`m1_modelos_de_gps_y_sus_funciones_1.png\` es un compuesto completo que ya incluye GV55/GV100, GV300/GV300L/GV300N y CalAmp. \`m1_modelos_de_gps_y_sus_funciones_2.png\` presenta GMT100.
- La implementación previa referenciaba el mismo archivo \`_1.png\` dos veces mediante recortes CSS \`front/rear\`, intercalando \`_2.png\`. Aunque los recortes mostraban partes distintas, el recurso se repetía y la secuencia se convertía en una fila horizontal desplazable.
- Evidencia visual web previa: run \`48162724041\`, artefacto \`16218815661\`; a 1440 px el recorte CalAmp queda parcialmente fuera del área visible; a 390 px solo se ve la primera parte y aparece el aviso «Desliza horizontalmente». La prueba anterior solo comprobaba overflow del documento y no detectaba el scroll interno de esta secuencia.
- Hallazgo confirmado: el grupo no cumple la instrucción del responsable de mostrar las unidades sin scroll horizontal, ni la norma de no recortar/reencuadrar imágenes fuente.
- Corrección inmediata: retirar los dos recortes y la segunda referencia de \`_1.png\`; mostrar el compuesto original \`_1.png\` una sola vez y \`_2.png\` una sola vez en una cuadrícula estática 2:1, con proporción natural y ancho limitado al contenido. El alt de \`_1.png\` describe también el CalAmp incluido en el compuesto.
- La solución conserva completos ambos archivos originales, elimina la repetición, evita el recorte y no genera \`.image-sequence\` ni scroll interno. En móvil las imágenes se reducen proporcionalmente dentro del ancho disponible.
- Respaldo exacto antes de implementar: \`modulos/modulo2.html\` blob \`01eef5bea88d250213e8d1b5615d0d9f9b4cf60f\`; \`assets/css/style.css\` blob \`8440ad63507985c427530fa2b7a7da8f6b7d07e8\`; \`scripts/qa/m2-peripherals.cjs\` blob \`55a7abe047f2dbdc002b2c6646af208f3154b967\`.
- QA ampliado: 8 anchos (320, 360, 390, 430, 768, 850, 1024, 1440); valida dos imágenes originales, una referencia por archivo, proporción, ausencia de secuencia/scroll interno y capturas enfocadas a 390/1440 px. Ejecución pendiente.


## Segundo grupo de modelos GPS — reauditoría (2026-12-08)

- Fuente HTML página 10: GV300W, GV310LAU, GV58LAU y GV75W aparecen como conjunto de modelos vigentes.
- Web previa: \`m1_modelos_de_gps_y_sus_funciones_3.png\` y \`_4.png\` estaban como dos \`.img-container\` adyacentes; \`image-layout.js\` los convertía en una secuencia horizontal. En la captura de 390 px aparecía el hint «Desliza horizontalmente» y el GV75W quedaba fuera del primer campo visible; en escritorio el grupo no mostraba ambos recursos completos en el ancho del contenido.
- Corrección: ambos recursos completos pasan a un segundo \`.m2-models-overview\` estático, misma cuadrícula 2:1; sin recortes, sin secuencia y con proporción natural.
- QA ahora exige dos grupos, dos imágenes por grupo y una sola referencia de cada recurso \`_1.png\` a \`_4.png\`, sin scroll interno en ocho anchos.


## Resultado QA M2 — ajuste de proporción (2026-12-08)

- Run \`48174686692\`, job \`147861457868\`, artefacto \`16224805532\`.
- Las ocho anchuras confirmaron cero overflow global, cero scroll interno en ambos grupos, carga de los cuatro recursos, dos grupos de dos imágenes y galerías/figuras esperadas.
- Fallaron únicamente tres comprobaciones de proporción: 768, 850 y 1440 px. Causa: \`width:100%\` combinado con \`max-height:240px\` estiraba la imagen vertical GV75W (\`_4.png\`) al limitar su altura.
- Corrección: \`width:auto; max-width:100%; height:auto; max-height:240px\`, centrando la imagen en su columna. Así se limita la altura sin deformar el recurso.
- No se modifica ningún archivo de imagen ni el HTML. Repetir QA completo y revisar capturas 390/1440.


## Cierre de reauditoría M2 — MAN-AUDIT-M1-M12-RESTART-001 (2026-12-08)

- Se corrigieron ambos conjuntos de unidades de las páginas fuente 9 y 10. Cada conjunto muestra dos imágenes originales completas en cuadrícula estática 2:1; no hay recortes, repetición de recursos ni secuencias horizontales.
- Los cuatro archivos \`m1_modelos_de_gps_y_sus_funciones_1.png\` a \`_4.png\` aparecen exactamente una vez en el módulo y conservan proporción.
- QA final M2: run \`48175178327\`, job \`147863191320\`, artefacto \`16223878738\`, conclusión del job \`success\`.
- Ocho anchos (320, 360, 390, 430, 768, 850, 1024, 1440): cero overflow horizontal del documento; scrollWidth igual a clientWidth en ambos grupos; cero secuencias de imágenes.
- 36 imágenes cargadas, 7 galerías, 18 figuras; cero errores de página/consola. Error máximo de proporción de los cuatro recursos: 0.000284.
- Capturas enfocadas de los dos grupos a 390 y 1440 px inspeccionadas: todas las unidades visibles, sin hint de deslizar ni deformación.
- CSS conformance run \`48175178461\` y HTML5 conformance run \`48175178414\`: \`success\`.
- M2 queda CERRADO para auditoría visual de imágenes y responsive. El job global de responsive del workflow \`48175178327\` sigue en ejecución y se registrará aparte; no invalida el PASS focalizado de M2.
