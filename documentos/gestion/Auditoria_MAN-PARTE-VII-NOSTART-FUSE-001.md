# Auditoría MAN-PARTE-VII-NOSTART-FUSE-001 — diagnóstico tras falla de arranque después del bloqueo

Fecha: 2026-12-06
Fuente: `Manual Borrador_parte VII.docx`, bloques de paridad 479–508.
Destinos revisados: `modulos/modulo7.html` y `modulos/modulo8.html`.

## Hallazgo

La Parte VII contiene una secuencia detallada para diagnosticar el caso en que el vehículo deja de encender después de intervenir el circuito de ignición o de la bomba de combustible. Incluye causas posibles, inspección del circuito intervenido, identificación y comprobación de fusibles, criterios para interpretar mediciones y sustitución del fusible únicamente por otro del mismo tipo y amperaje.

M8 incluye una fila de triage que indica confirmar con monitoreo el estado del bloqueo y derivar la revisión eléctrica al procedimiento autorizado; no contiene el procedimiento técnico de inspección de fusibles. M7 explica la configuración del relé y la protección de alimentación del GPS, pero no documenta este diagnóstico posterior a la intervención. Por tanto, la secuencia detallada constituye una brecha textual real.

## Alcance y límites de la fuente

- Bloques 479–485: causas posibles (cortocircuito, intervención con circuito energizado, conexión/restauración incorrecta, fusible abierto u otra alimentación) y revisión inicial del circuito intervenido.
- Bloques 486–490: identificación de fusibles mediante manual del propietario, leyenda de caja o fuente técnica confiable.
- Bloques 491–500: comprobación con instrumento adecuado, interpretación de ambos lados del fusible y advertencia de no medir continuidad en circuito energizado.
- Bloques 501–508: sustitución por mismo tipo/amperaje, revisión previa del cableado, detenerse si vuelve a fundirse e identificación visual orientativa.

## Riesgos y dependencias

- No recomendar desconectar la batería; se debe respetar el procedimiento del manual y las particularidades de cada vehículo.
- No utilizar un fusible de mayor capacidad ni puentear terminales.
- La ausencia de tensión en ambos lados no demuestra por sí sola que el fusible esté dañado; primero confirmar el estado en que el circuito debe estar energizado.
- No usar la función de continuidad en un circuito energizado.
- No trasladar el código de color como única forma de identificación: confirmar el valor impreso y la especificación del fabricante.
- La revisión técnica detallada debe quedar separada del triage de M8, que no autoriza modificaciones de relés o fusibles.

## Requisitos verificables

1. Añadir en M7 un procedimiento de diagnóstico acotado para el caso de no arranque posterior a la intervención del circuito de bloqueo.
2. Incluir causas descritas por la fuente sin atribuir automáticamente la falla al GPS.
3. Explicar identificación y comprobación de fusibles, estados de medición e interpretación sin falsos positivos.
4. Exigir reemplazo por mismo tipo y amperaje especificado; prohibir sobredimensionar o puentear.
5. Indicar revisión del cableado antes de energizar y detener la prueba si el fusible vuelve a abrirse.
6. Mantener intacta la instrucción de M8 de derivar el diagnóstico eléctrico al procedimiento autorizado.

## Respaldo

- M7: blob previo `df0916fce3ed9a38f902ef6c59b94377065e93a4` (después de la migración de diagnóstico del relé).
- M8: revisar blob actual antes de cualquier modificación; no se prevé editarlo.
- No se modifica ningún módulo durante esta auditoría.
