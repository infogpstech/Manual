# Plan de implementación — MAN-M4-CONTENT-ORDER-004

## Objetivo
Reorganizar exclusivamente el contenido del Módulo 4 para que los procedimientos y sus referencias a herramientas aparezcan en el orden y contexto que corresponden a la fuente original.

## Base y respaldo
- Rama: `redesign/manual-ux-2026-11-30`
- HEAD inicial: `dd781c19df8c40d09aab257d8a27c42f1608d71a`
- Archivo: `modulos/modulo4.html`
- Blob exacto previo: `de65747b6334a4585d38b3d936344957140cc891`

## Fases
1. **Preinstalación y verificación eléctrica:** mover identificación de voltaje/relé y tipos de cables/circuitos sensibles antes del ensamble, en correspondencia con las páginas 32–36.
2. **Herramientas dentro del procedimiento:** incorporar la referencia de la fuente al probador de línea en la identificación de voltaje como apoyo complementario; conservar el multímetro para confirmar la lectura. Mantener las prohibiciones de uso del probador en cables coaxiales/fibra junto a ese apartado.
3. **Advertencias por contexto:** separar la advertencia de batería de la advertencia sobre airbags/sensores y colocar cada una junto al procedimiento correspondiente.
4. **Fidelidad visual:** conservar el trabajo previo de las imágenes de las páginas 40–50; comprobar el orden de las figuras después del movimiento. No inventar el recurso faltante de p. 51.
5. **Integridad funcional:** conservar los cuatro botones/acordeones existentes, IDs de navegación, panel lateral y enlaces internos. No modificar CSS, JS ni otros módulos.

## Criterios de aceptación
- Los bloques de páginas 32–36 aparecen antes del ensamble de la página 40.
- Las herramientas se explican/usan dentro del procedimiento pertinente y no como contenido suelto dentro de una advertencia.
- Se conservan todas las instrucciones, advertencias y figuras existentes; no se duplica contenido.
- Botones, acordeones y panel lateral permanecen intactos.
- Diff limitado a M4 y a los registros documentales necesarios.

## QA
- Comparar contra el respaldo exacto.
- Revisar orden de encabezados, bloques, imágenes y referencias.
- Verificar estructura HTML, IDs y controles.
- Registrar explícitamente cualquier prueba visual de navegador no ejecutada.


## Resultado de ejecución — 2026-12-09
- Fase 1: completada. Voltaje/relé y cables especiales están antes del ensamble.
- Fase 2: completada. La referencia del probador de línea permanece en el procedimiento de voltaje como complemento del multímetro; su prohibición en coaxial/fibra permanece junto a esos conductores.
- Fase 3: completada. La advertencia de batería permanece en voltaje y la de circuitos de seguridad junto a los cables sensibles.
- Fase 4: completada para el orden. La sección fuente de higiene (p.37) se trasladó antes del ensamble; las figuras previamente corregidas se conservaron. La figura pendiente de p.51 permanece registrada en la tarea visual independiente.
- Fase 5: PASS. Se conservan los cuatro acordeones, IDs y navegación; sin cambios de CSS/JS u otros módulos.
- QA: orden DOM y unicidad del bloque de higiene PASS; checklist final conservado. Captura de navegador no ejecutada.
- Estado: implementación de orden completada.


## Ajuste de QA — 2026-12-09
- Se corrigió la expectativa obsoleta del test focalizado: ahora valida el encabezado de higiene vigente y su posición después de cables sensibles y antes del ensamble, de acuerdo con la página 37.
- Se conserva la comprobación del icono amarillo de calibre y las cinco figuras estáticas.

- QA focalizado M4 reejecutado: PASS tras alinear el test con el título y orden fuente del bloque de higiene (p.37). Sigue pendiente la imagen original de p.51.
