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
