# Plan UX038 — triage no invasivo y diagnóstico por síntoma en M8

**Tarea:** MAN-UX-EDT-143  
**Tarea matriz:** MAN-UX-CONT-089  
**Checkpoint:** MAN-CP-UX-AUD-152  
**Rama:** redesign/manual-ux-2026-11-30  
**Commit base:** 9ecffbf5aeca8517110bd67b542a407ed9f1cc97

## Fuente y estado actual
- Fuente: Manual Borrador_parte VII.docx, «2. Fallas comunes de la instalación» y «3. Problemas reportados por el cliente».
- M8 actual: tabla de dos filas, «Sin GPS» y «No reporta».
- Respaldo M8: blob SHA edd42d335e336298392c93bc72ee5c87fc104ff9.

## Alcance permitido
1. Añadir un flujo inicial: confirmar y registrar síntoma/condiciones; inspección visual no invasiva; comprobar estado general del equipo sin alterar circuitos; consultar con monitoreo; determinar si existe evidencia de relación con GPS/instalación; escalar o intervenir solo bajo procedimiento aprobado.
2. Ampliar la tabla con síntomas de no arranque tras bloqueo, accesorio sin respuesta, movimiento con vehículo apagado, botón de pánico, descarga de batería y ruido/vibración de relay. La columna describirá solo la primera acción segura y el área a consultar, no una reparación.
3. Mantener «Sin GPS» y «No reporta» con redacción más precisa y no prescriptiva.

## Exclusiones y riesgos
No incorporar instrucciones para identificar/sustituir fusibles, manipular pines de relay, restaurar circuitos de ignición/bomba/ECU, medir corriente en serie, alimentar temporalmente por ignición, desconectar batería ni probar alternador/batería. No incluir valores de consumo como umbral universal. La fuente presenta numeración duplicada «2.4» y una referencia ±0,60 mA incompatible con su propia advertencia de que no hay valor universal; ambas quedan señaladas para revisión editorial/técnica.

## Verificación
Comparación exacta contra respaldo; estructura de tabla; IDs únicos; parser HTML; Code Review de límites de seguridad; Pages build. Prueba real responsive/teclado cuando haya entorno autorizado.


## Resultado de implementación — MAN-CP-UX-AUD-153
M8 incorpora un flujo inicial de seis pasos y una tabla de ocho síntomas con primeras verificaciones seguras. Se mantiene el diagnóstico en fase de triage; no se incluyen pasos eléctricos de fusibles, relés, cortes, restauración de circuitos, corriente en serie, alimentación temporal por ignición ni pruebas de batería.

Revisión estática: 5 IDs, 0 duplicados, 0 desbalances de etiquetas; tabla con 9 filas HTML. CSS/JS/medios/navegación intactos. GitHub Pages y prueba real de navegador responsive/teclado pendientes.


## Verificación GitHub Pages — MAN-CP-UX-AUD-154
GitHub Actions run 46742053769 concluyó `success` para el commit 16fc2c17847c038eb76d9da43443361f0fa00438. La prueba real responsive/teclado en navegador sigue pendiente.
