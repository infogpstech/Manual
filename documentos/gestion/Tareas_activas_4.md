

## MAN-UX-CONT-089 — cobertura editorial M6/M8/M9/M10
- **Estado general:** auditoría comparativa completada; implementación por módulos en curso, con validaciones técnicas pendientes.
- **Subfase M8:** desarrollar únicamente clasificación de síntomas y diagnóstico inicial no invasivo. No publicar pasos de fusibles, relés, corte, restauración de circuitos, medición de corriente en serie ni alimentación temporal por ignición sin revisión técnica aprobada.
- **Fuente:** Parte VII, «2. Fallas comunes de la instalación» y diagnóstico de problemas reportados por clientes.
- **Plan base:** documentos/gestion/Plan_implementacion_UX033.md.

## MAN-UX-EDT-143 — ampliar triage no invasivo de M8
- **Fase:** UX038 — diagnóstico por síntoma y límites de intervención.
- **Estado:** auditoría y respaldo completados; implementación pendiente.
- **Alcance:** ampliar M8 con el flujo general de diagnóstico y una tabla de síntomas/primera acción segura, basada en la Parte VII. Mantener las intervenciones eléctricas detalladas fuera de alcance.
- **Hallazgos:** M8 contiene solo dos filas («Sin GPS» y «No reporta»). La fuente incluye flujo de identificación, inspección, pruebas manuales, consulta con monitoreo y determinación de causa, además de síntomas de arranque, periféricos, ignición, botón de pánico, relay y batería.
- **Riesgos:** la fuente incluye procedimientos eléctricos que requieren revisión técnica: circuitos de corte/relé/fusibles, restauración de circuitos, corriente parasitaria con multímetro en serie, prueba temporal de alimentación por ignición y pruebas de batería. También presenta numeración duplicada «2.4» y un criterio de ±0,60 mA que no debe convertirse en límite universal.
- **Respaldo:** modulo8.html blob SHA edd42d335e336298392c93bc72ee5c87fc104ff9 (commit base 9ecffbf5aeca8517110bd67b542a407ed9f1cc97).
- **Restricciones:** no añadir valores, pinouts, instrucciones de relé/fusible, métodos de medición ni procedimientos de batería; no atribuir automáticamente una falla al GPS; derivar a monitoreo o técnico responsable cuando corresponda.
- **Plan:** documentos/gestion/Plan_implementacion_UX038.md.


## Resultado MAN-UX-EDT-143 — triage no invasivo M8
- **GitHub Pages:** build/deploy SUCCESS, run 46742053769 para el commit 16fc2c17847c038eb76d9da43443361f0fa00438. La prueba real responsive/teclado en navegador sigue pendiente.
- **Estado:** implementación completada y revisión estática PASS; GitHub Pages en ejecución; prueba real de navegador responsive/teclado pendiente.
- **M8:** se añadió el flujo inicial de seis pasos y se amplió la tabla de fallas de dos a ocho síntomas, con primera verificación segura y derivación a monitoreo/procedimiento autorizado.
- **Límites:** no se incluyeron pasos de fusibles, relés, corte, restauración de circuitos, medición de corriente, alimentación temporal por ignición ni procedimientos de batería.
- **Revisión estática:** 5 IDs, 0 duplicados, 0 desbalances de etiquetas; tabla con 9 filas HTML (1 encabezado + 8 síntomas). No se modificaron CSS, JS, imágenes, IDs ni navegación.
- **Commit:** 16fc2c17847c038eb76d9da43443361f0fa00438.

- **GitHub Pages:** build/deploy SUCCESS, run 46742053769 para el commit 16fc2c17847c038eb76d9da43443361f0fa00438. La prueba real responsive/teclado en navegador sigue pendiente.
