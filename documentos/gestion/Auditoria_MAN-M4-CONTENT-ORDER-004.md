# Auditoría — MAN-M4-CONTENT-ORDER-004
- Fecha: 2026-12-09
- Rama: `redesign/manual-ux-2026-11-30`
- HEAD inicial verificado: `dd781c19df8c40d09aab257d8a27c42f1608d71a`
- Archivo de producción: `modulos/modulo4.html`
- Respaldo íntegro previo del HTML (blob): `de65747b6334a4585d38b3d936344957140cc891`
- Fuente de cotejo: `documentos/fuentes/manual/manual.html`, misma edición del PDF/Word.

## Alcance
Revisar exclusivamente el orden del contenido del Módulo 4, el contexto de las menciones a herramientas y la relación de las figuras con sus instrucciones. No modificar módulos distintos, estilos globales, scripts, botones, acordeones ni panel lateral.

## Hallazgos confirmados
1. **Identificación del voltaje y selección del relé.** El contenido equivalente de la fuente aparece en las páginas 32–35, antes del bloque de ensamble del arnés de la página 40. En el HTML web, la identificación del voltaje se encuentra después del ensamble, extensión, distribución y selección de cables. La secuencia no coincide.
2. **Tipos de cables y circuitos sensibles.** La fuente desarrolla coaxial, fibra óptica, cableado común y conductores sensibles en las páginas 35–36, antes de higiene (p. 37) y ensamble (p. 40). El bloque web aparece después del contenido de ensamble. Debe adelantarse, conservando la prohibición de probar, cortar o empalmar cables coaxiales/fibra y la precaución con circuitos de seguridad.
3. **Uso de herramientas en el procedimiento.** La fuente p. 34 menciona el probador de línea como referencia complementaria al identificar voltaje. El HTML web menciona el multímetro, pero no conserva esa referencia de uso dentro del procedimiento de identificación. Se incorporará allí, sin convertir el brillo en medición definitiva ni desplazar al multímetro. La prohibición de utilizar el probador en coaxial/fibra permanecerá junto a la identificación de esos cables.
4. **Advertencias mezcladas.** La nota actual combina la precaución de no desconectar la batería con la prohibición de intervenir circuitos de airbags/sensores. Son contextos diferentes: la primera pertenece a la identificación eléctrica; la segunda debe acompañar la identificación de cables y circuitos sensibles.
5. **Imágenes y secuencia ya corregidas.** Se conserva la implementación previa MAN-M4-VISUAL-002: GV300, distribución/tendido, calibres, empalmes escalonados, empalmes tipo T y encintado. No se repite ni revierte ese trabajo. Continúa sin identificarse inequívocamente el recurso original de la secuencia fotográfica de p. 51; no se sustituirá por una imagen aproximada.
6. **Herramientas.** Las menciones a organización y recogida de herramientas permanecen en higiene/limpieza; alicates, remachadora y herramientas de prueba se mencionan únicamente dentro de los procedimientos en que la fuente las utiliza. La selección general, descripción y mantenimiento de herramientas no se duplicarán en M4, conforme a la distribución de contenidos ya registrada para M5.

## Implementación prevista
- Adelantar la identificación de voltaje/relé y la identificación de cables especiales al comienzo del contenido de 4.1, antes del ensamble.
- Incorporar la referencia al probador de línea en el procedimiento de identificación de voltaje, manteniendo el multímetro como instrumento de confirmación.
- Separar la advertencia de batería de la advertencia sobre circuitos sensibles y ubicar cada una junto al procedimiento correspondiente.
- Mantener el orden, tamaño, proporción y ubicación de las imágenes ya corregidas; revisar el orden DOM tras mover bloques.
- No cambiar los controles, la navegación, los acordeones, el panel lateral ni otros módulos.

## Verificación pendiente
- Comparación del diff con el blob de respaldo.
- Conteo de bloques e imágenes, orden DOM, rutas y ausencia de duplicados.
- Revisión estática de HTML y estructura de controles.
- QA visual de navegador solo se declarará si existe captura renderizada verificable.
- Recurso de p. 51: pendiente de localizar; no recrear ni sustituir.


## Resultado de implementación — 2026-12-09
- Se reubicó el bloque completo de higiene y limpieza (fuente: página 37) antes del contenido de ensamble, inmediatamente después de identificar cables especiales y circuitos sensibles.
- El encabezado se normalizó a «Higiene y limpieza durante y después de la instalación», sin numeración 4.4.5 fuera de su posición fuente.
- El checklist final «5. Higiene y limpieza» se conserva como verificación resumida de entrega.
- Orden DOM verificado: voltaje/relé → cables especiales → higiene → ensamble → extensión → distribución/tendido → selección de cables y terminales.
- Sin cambios en los cuatro acordeones, botones, panel lateral, CSS, JavaScript, imágenes ni otros módulos.
- Respaldo: blob `895e83199e2fcf39d85b81f97ff8a067dfa49e5c`. QA estático PASS; no se obtuvo nueva captura renderizada de navegador.
- Pendiente independiente: recurso fotográfico de página 51 continúa abierto en MAN-M4-VISUAL-002.


## Corrección de prueba focalizada — 2026-12-09
- El run `48332105898` detectó 7 fallos idénticos en la aserción de título de higiene. La prueba buscaba el título antiguo `4.4.5. Higiene y limpieza`, aunque la implementación MAN-M4-CONTENT-ORDER-004 ya había colocado el bloque de página 37 antes del ensamble y normalizado el encabezado a `Higiene y limpieza durante y después de la instalación`.
- La fuente y el orden vigente confirman: cables especiales → higiene/limpieza → ensamble del arnés. No se debe exigir el número 4.4.5 ni mover el bloque al final.
- Se actualizó el test para comprobar el título actual y su posición entre `#m4-sensitive-cables` y el encabezado `Ensamble del arnés`. El icono amarillo y las cinco figuras estáticas ya pasaban.
- Backup del test anterior: `f74d39057a2014432054e1b35dc750aa9075713d`. No se modificó el HTML de M4.

- Reejecución en run `48333274186`: QA visual M4 PASS. La expectativa corregida valida el título de higiene actual y el orden cables sensibles → higiene → ensamble. El icono amarillo y las figuras estáticas también pasan.
