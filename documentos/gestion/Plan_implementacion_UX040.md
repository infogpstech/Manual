# Plan UX040 — normalizar particularidades de fabricantes en M10

**Tarea:** MAN-UX-EDT-145  
**Checkpoint:** MAN-CP-UX-AUD-156  
**Rama:** redesign/manual-ux-2026-11-30  
**Commit base:** 61ba35d91de85e16a7cd24e0879c18119f8aeafe

## Fuente y auditoría
- M10 contiene tres notas específicas: gestión de energía/sleep VAG; DC/DC y arranque auxiliar Toyota/Lexus; accesorios activos 15–20 minutos BMW/Mini.
- No se encontró documentación OEM específica para esos datos en las fuentes del proyecto.
- Parte V solo menciona bomba temporizada en algunos vehículos europeos; Parte VI §6.5.6 señala que vehículos de alta gama pueden requerir método de bloqueo comprobado; Parte VII §11 exige detener y consultar si no hay información técnica suficiente.

## Respaldo
M10 original blob SHA 1b85816a3525fa4df7f8284d0270ea34745cf688.

## Cambio delimitado
Sustituir los tres párrafos por criterios generales: confirmar modelo/año/versión, consultar manual/diagrama/boletín OEM, no asumir estados de alimentación o reposo por marca, no intervenir HV/propulsión y no aplicar bloqueo sin procedimiento específico comprobado.

## Exclusiones
No incorporar valores, tiempos de reposo, características DC/DC, instrucciones de arranque auxiliar, pinouts, métodos de corte ni afirmaciones por fabricante sin fuente OEM verificable.

## Verificación
Comparación inversa, 0 IDs duplicados, balance de etiquetas, headings y contenido anterior fuera de los tres párrafos preservado; Code Review, Pages y navegador real cuando sea posible.


## Resultado de implementación — MAN-CP-UX-AUD-158
M10 reemplaza las afirmaciones de gestión de energía/sleep VAG, DC/DC y arranque auxiliar Toyota/Lexus y tiempo de 15–20 minutos BMW/Mini por advertencias generales de consulta OEM por modelo/año/versión, sin generalizar comportamientos ni introducir procedimientos. Comparación inversa contra el respaldo: PASS; 7 IDs, 0 duplicados, 0 desbalances de etiquetas. GitHub Pages y navegador real pendientes.


## Verificación GitHub Pages — MAN-CP-UX-AUD-159
GitHub Actions run 46743132684 concluyó `success` para el commit 5828ffa0c760f8d182377117331f84cae02bf0d3. La prueba real responsive/teclado en navegador sigue pendiente.
