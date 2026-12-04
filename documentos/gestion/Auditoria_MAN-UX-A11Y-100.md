# Auditoría MAN-UX-A11Y-100 — comprobación explícita de contraste en casos axe incomplete

Fecha: 2026-12-04  
Rama: `redesign/manual-ux-2026-11-30`  
HEAD auditado: `17d556c337423d40fa853e1ddcdd7d278037d2c4`

## Hallazgos previos
El run de axe-core `47436016441` completó 26 escaneos en index y M1–M12 a 390/1366 px, con cero violaciones y cero hallazgos fatales. Axe dejó reglas `color-contrast` como incomplete en M2, M8, M10 y M12 porque no pudo determinar el fondo al detectar elementos parcialmente superpuestos.

El harness ya calcula contraste de las celdas de tablas en M8/M10:
- M8: 44 celdas por viewport; contraste mínimo observado 13.57:1.
- M10: 10 celdas por viewport; contraste mínimo observado 13.57:1.
- M12: 119 celdas por viewport en el reporte, contraste mínimo observado 13.57:1, pero el umbral no se aplicaba como criterio bloqueante.
- M2: dos leyendas de imagen; el texto hereda `#25282b` y el fondo opaco del panel es blanco, contraste teórico 14.82:1; faltaba una medición runtime explícita.

## Brecha
Los incomplete de axe no demuestran por sí mismos un defecto de contraste, pero tampoco deben marcarse como PASS sin una comprobación independiente y reproducible. Falta aplicar el umbral a M12 y medir las leyendas de M2, además de conservar la información de posible cobertura de otros elementos.

## Cambio autorizado
- Extender el harness Playwright para medir color de texto y fondo opaco efectivo de las dos leyendas M2 y de celdas de tablas M8/M10/M12.
- Registrar ratio, colores computados y si el centro del elemento está cubierto por otro elemento.
- Exigir contraste mínimo 4.5:1 para texto normal y reportar cobertura/ambigüedad.
- No modificar HTML, CSS, contenido técnico ni recursos productivos.
- Mantener `frame-tested` de M7 como revisión externa/manual: axe no puede auditar el contenido interno cross-origin del iframe.

## Criterios
1. M2 mide las dos leyendas; M8/M10/M12 registran todas las celdas.
2. Ningún elemento comprobado queda por debajo de 4.5:1.
3. Si un centro aparece cubierto o el fondo no puede determinarse, el resultado queda marcado para revisión, no se declara aprobado.
4. El informe JSON conserva datos detallados y el resumen Markdown separa resultados automatizados de límites manuales.
5. Sin cambios de producción.
