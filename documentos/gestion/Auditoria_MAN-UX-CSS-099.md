# Auditoría MAN-UX-CSS-099 — conformidad CSS formal

Fecha: 2026-12-04  
Rama: `redesign/manual-ux-2026-11-30`  
HEAD auditado: `1debc3fc1eabd7844432c08b553753373dd60073`  
Archivo productivo: `assets/css/style.css`

## Alcance y evidencia
- El repositorio contiene una hoja de estilos productiva: `assets/css/style.css`.
- La comprobación existente con tinycss2 informó 0 errores de sintaxis.
- El workflow Nu HTML Checker ya invoca `--also-check-css`; la última validación HTML5 documentada obtuvo 0 errores y 0 warnings globales, pero el informe consolidado no desglosa de forma suficiente la conformidad CSS.
- No hay cambios productivos CSS autorizados ni necesarios para esta auditoría.

## Brecha
UX013-B sigue parcial: falta una evidencia independiente y explícita de conformidad CSS formal que identifique errores y advertencias, asociada al SHA exacto evaluado.

## Cambio autorizado
- Añadir un workflow CI dedicado que envíe la hoja CSS versionada en el SHA evaluado al W3C CSS Validation Service con perfil CSS3.
- Conservar respuesta JSON, resumen de errores/advertencias y URI/SHA evaluados como artifact.
- Fallar ante errores de conformidad; registrar advertencias sin convertirlas automáticamente en errores.
- No autoformatear, corregir ni modificar `assets/css/style.css`.

## Riesgos y límites
- El servicio W3C es externo; se aplicarán reintentos y timeout. Una indisponibilidad debe quedar diferenciada de una validación CSS fallida.
- El resultado cubre la hoja CSS enviada y el perfil CSS3 seleccionado; no sustituye revisión visual, compatibilidad de navegadores ni pruebas responsive.
- No modificar HTML, JS, recursos, contenido técnico ni la rama `main`.

## Criterios de aceptación
1. El workflow valida el CSS del SHA del evento, no una versión móvil de otra rama.
2. Se conserva JSON completo y un resumen legible como artifact.
3. Se reportan conteos de errores y advertencias.
4. La ejecución termina PASS si no hay errores de conformidad.
5. El diff productivo CSS es cero.


## Primer intento CI — run 47436953365
- El W3C CSS Validator respondió HTTP 500 en los cuatro intentos de consulta por URL remota. No se obtuvo un reporte de conformidad y no hay evidencia de errores CSS.
- El fallo corresponde al transporte/servicio externo, no a una evaluación negativa del CSS.
- Ajuste: cambiar el envío desde `uri=` remota a POST con el contenido local versionado mediante `text=`, incorporando checkout del SHA evaluado. Repetir validación.


## Segundo intento CI — run 47437161394
- El W3C CSS Validator volvió a responder HTTP 500 en cuatro intentos, incluso enviando el contenido CSS por POST. El servicio externo no entregó respuesta JSON.
- No se interpreta como fallo de CSS. Se sustituye el servicio remoto por análisis local con `css-tree` (parser y lexer de propiedades/valores) para obtener una validación reproducible dentro de CI.
- tinycss2 previo: 0 errores de sintaxis; Nu HTML Checker ya usa `--also-check-css`. La nueva suite complementa ambas evidencias y no toca CSS productivo.


## Primer análisis local css-tree — run 47437482770
- Parser: instalación correcta; 856 declaraciones inspeccionadas. Los 68 resultados fueron exclusivamente mensajes `Matching for a tree with var() is not supported`, originados por variables CSS legítimas del tema.
- No se identificó error de sintaxis CSS. Se adapta el cotejo para excluir valores con `var()` del matcher semántico sin excluirlos del parseo; el reporte separa cuántas declaraciones quedan omitidas del cotejo semántico.


## Resultado final — run 47437632529
- **PASS**. css-tree parseó `assets/css/style.css` y el lexer cotejó 788 declaraciones sin errores.
- 68 declaraciones con referencias `var()` se omitieron del matching semántico por limitación del lexer, pero su estructura fue parseada. El reporte distingue este conteo.
- Artifact `css-conformance-manual-4` ID `15895812769`: `errors=0`, `status=PASS`.
- tinycss2 previo: 0 errores; Nu HTML Checker con `--also-check-css`: run `47434486639`, 0 errores/0 warnings globales.
- W3C CSS Validator no fue utilizable (HTTP 500 repetido); el resultado se limita al parser/lexer local y no se presenta como certificación W3C.
- Diff de `assets/css/style.css`: cero.
- Estado: **COMPLETADA** para análisis local de sintaxis y gramática comprobable.
