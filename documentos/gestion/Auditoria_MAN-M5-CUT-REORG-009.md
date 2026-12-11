# Auditoría — MAN-M5-CUT-REORG-009

## Alcance autorizado
- Rama: `redesign/manual-ux-2026-11-30`.
- Rama protegida: `main` — no modificar.
- Módulo 5: reorganizar el bloque de motocicletas sin trasladar su texto introductorio; retirar de M5 el apartado «Estrategias de Inmovilización».
- Módulo 7: recibir «Estrategias de Inmovilización» y su lista en el contexto de tipos de cortes.
- CSS: reglas específicas para las dos composiciones horizontales de motocicletas en M5. No alterar estilos globales.

## Hallazgos
1. `modulos/modulo5.html`, líneas 283–305: «Estrategias de Inmovilización» y su lista de tres métodos están al final del bloque de configuración de relé. Su contenido corresponde a los apartados de corte a bomba, corte de ignición y bloqueo de arranque desarrollados en M7.
2. `modulos/modulo7.html`, líneas 373–488: ya contiene los apartados «Corte a la bomba de combustible», «Corte de ignición» y «Bloqueo de arranque». El lugar contextual para el resumen es inmediatamente antes del desarrollo de los tipos de corte.
3. `modulos/modulo5.html`, líneas 306–331: el texto de motocicletas está separado de las imágenes en una secuencia horizontal. La imagen `moto_kill_switch_referencia.webp` conserva caption; `m2_empalmes_1.png` no tiene actualmente figcaption.
4. `moto_rele_pulso_negativo.webp` aparece también en el desarrollo de motocicletas de M7; mantenerla en M5 duplica el mismo recurso en dos módulos.
5. `m2_empalmes_1.png`, `moto_kill_switch_referencia.webp`, `moto_rele_pulso_negativo.webp` y `m2_empalmes_2.png` existen en `assets/images/`. En el bloque M5 actual, cada ruta aparece una vez; no hay una segunda etiqueta de imagen de `m2_empalmes_1.png` en ese bloque.

## Riesgos y dependencias
- La lista resume tres métodos; se trasladará sin reescritura para evitar pérdida de contenido.
- No se modificará el desarrollo técnico ya existente en M7.
- Las composiciones deben colapsar a una columna en pantallas estrechas y mantener captions legibles.
- No se alterarán los estilos globales de `.image-sequence--m7`.

## Tareas
1. Respaldar íntegramente M5, M7 y CSS.
2. Mover el encabezado y lista de estrategias desde M5 a M7, antes de «Corte a la bomba de combustible».
3. En M5, añadir el subtítulo «Algunos modelos de moto» y conservar el texto que comienza «Relay para algunos modelos de motocicletas...».
4. Crear una fila con texto e imagen Kill Switch a la izquierda, conservando su caption.
5. Crear una segunda fila con el texto «Funcionamiento:...» a la izquierda y `m2_empalmes_1.png` a la derecha, agregando un figcaption descriptivo.
6. Retirar de M5 la figura `moto_rele_pulso_negativo.webp`, porque el mismo recurso ya está integrado en M7. Conservar `m2_empalmes_2.png` como recurso distinto y no duplicado, fuera de las dos composiciones solicitadas.
7. Validar estructura HTML, referencias únicas, CSS, comparación contra respaldos y Code Review. Registrar en changelog y checkpoint.

## Estado de auditoría
Hallazgos y tareas delimitados. No se han modificado archivos productivos durante la auditoría.

## Implementación y verificación
- M5: «Estrategias de Inmovilización» y sus tres elementos se retiraron del módulo sin alterar su texto; el apartado se trasladó a M7.
- M7: el resumen se incorporó en la línea 373, inmediatamente antes de «Corte a la bomba de combustible» y del desarrollo de los tipos de corte. Los tres elementos aparecen una sola vez.
- M5: se agregó el subtítulo «Algunos modelos de moto». El texto que comienza «Relay para algunos modelos de motocicletas» se conserva debajo del subtítulo y comparte fila con la figura `moto_kill_switch_referencia.webp` a la izquierda, con su caption original.
- M5: el texto «Funcionamiento» se conserva y comparte fila con `m2_empalmes_1.png` a la derecha; se añadió un figcaption descriptivo.
- `moto_rele_pulso_negativo.webp` se retiró de M5 porque el mismo recurso ya está presente en el apartado de motocicletas de M7. `m2_empalmes_2.png` se conservó como imagen distinta y con caption.
- CSS: reglas nuevas acotadas a `.m5-module`; las dos filas pasan a una columna en pantallas de hasta 700 px. No se modificaron reglas globales.
- Comparación con los respaldos: los únicos archivos productivos modificados fueron M5, M7 y CSS. Diff: M5 +25/-49 líneas; M7 +6/-0; CSS +47/-0. Los cambios corresponden al alcance auditado.
- Validación estática: PASS — M5 317 etiquetas balanceadas; M7 581 etiquetas balanceadas; CSS con llaves balanceadas; referencias únicas para las imágenes de la composición; estrategia ausente en M5 y presente una vez en M7; captions y párrafos comprobados.
- Code Review estático: PASS, sin blocking issues. No se detectaron cambios fuera del alcance. No se ejecutó QA visual real en navegador; queda pendiente confirmar el render final en móvil y escritorio.
- Los tres respaldos se crearon antes de editar, se utilizaron para la comparación y se eliminaron después del Code Review, conforme a la norma de limpieza.
- La rama protegida `main` no fue modificada.

## Estado
Implementación, auditoría, comparación, validación estática, Code Review y registros completados. QA visual en navegador pendiente.
