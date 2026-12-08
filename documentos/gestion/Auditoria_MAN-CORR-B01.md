# Auditoría focalizada — MAN-CORR-B01: competencias de instalación M1

- **Fecha:** 2026-12-07.
- **Rama:** redesign/manual-ux-2026-11-30.
- **Checkpoint:** MAN-CP-MAN-CORR-B01-INICIO-127.
- **Hallazgo:** QA-VIS-002.

## Fuentes verificadas
- PDF consolidado p.7, sección «2. Conocimientos para la instalación de GPS», subapartado «2.1. Conocimientos y Habilidades Básicas».
- DOCX Parte I p.8, párrafos 140–163.
- Artefacto de extracción textual: run 47842603679 / artifact 16070121595.
- Artefacto de render fuente: run 47893102337 / artifact 16091319603.
- PDF blob SHA 2fb4f9e24421a53108803d5e1a4c140c560a8def; DOCX I blob SHA 49f85292df0ae2eabe6e7ec538f9025ef462ce84.

## Comparación fuente → web

| Competencia fuente | Detalle que debe restituirse | Estado web actual |
|---|---|---|
| 1. Fundamentos de Electricidad Vehicular | Voltaje (V), corriente (A), resistencia (Ω), flujo de energía en circuito automotriz, conexiones seguras y prevención de sobrecargas. | Generaliza a conceptos y comportamiento de circuitos; omite flujo, conexiones seguras y sobrecargas. |
| 2. Familiaridad con el Sistema Eléctrico y Mecánico | Batería, caja de fusibles, arranque/ignición; operar vehículos manuales y automáticos para pruebas de seguridad y movilidad. | Sustituye la capacidad de operar/pruebas por conocer precauciones de transmisión. |
| 3. Manejo de Herramientas de Diagnóstico y Corte | Alicates, desarmadores, pelacables y destreza en multímetro para validar señales antes de empalmes. | Generaliza herramientas y destaca probador de línea, omitiendo la lista fuente y la validación previa al empalme. |
| 4. Interpretación de Diagramas y Esquemas | Diagramas eléctricos, mapas de cableado y puntos exactos B+, ACC e Ignición recomendados por fabricante. | Generaliza a documentación técnica y selección por diagrama; no enumera los puntos. |
| 5. Seguridad y Prevención de Riesgos | Evitar cortocircuitos, daños ECU y accidentes personales; priorizar aislamiento correcto. | Conserva intención, pero no enumera claramente todas las consecuencias fuente. |
| 6. Comunicación y Documentación | Trato profesional, reporte del estado inicial y documentación detallada mediante OT o fotografías. | Conserva intención; usar Orden de Trabajo y evidencias como complemento. |
| 7. Diagnóstico y Resolución de Problemas | Identificar y resolver fallas durante/después y asegurar funcionamiento de todos los sistemas originales. | Sustituye la capacidad de resolución y comprobación por saber cuándo detener y pedir apoyo. |

## Decisión editorial/técnica
Restituir la formulación fuente completa. Las aclaraciones actuales (probador de línea y referencia M5, evitar colores universales, procedimiento autorizado, protección de conexiones y detención/solicitud de apoyo) se conservan únicamente como complemento separado al final de la competencia correspondiente. No se añaden instrucciones de instalación, valores eléctricos, secuencias ni pinouts.

## Archivo afectado
- modulos/modulo1.html, acordeón 1.3, líneas 316–330.
- No hay dependencia de CSS ni JS.

## Estado
Auditoría de contenido terminada; implementación autorizada. No se modificó código durante esta auditoría.


## Resultado de implementación y previsualización — 2026-12-07

- **Respaldo exacto:** modulos/modulo1.html SHA `53991a019d890830a71643bf825087b4d9dbe52f`.
- **Archivo actualizado:** modulos/modulo1.html SHA `445240b1d1557297855a0a066de01fd8778be8c5`.
- **Contenido restaurado:** siete títulos y todos los detalles fuente de PDF p.7/DOCX Parte I p.8: V/A/Ω, flujo de energía, conexiones seguras/sobrecargas; batería, caja de fusibles, arranque/ignición y transmisiones manual/automática para pruebas; alicates, desarmadores, pelacables y multímetro antes de empalmes; diagramas/mapas y puntos B+, ACC, Ignición; prevención de cortocircuitos, daño ECU y accidentes con aislamiento; trato profesional, estado inicial, OT/fotografías; diagnóstico/resolución y continuidad de sistemas originales.
- **Aclaraciones conservadas:** precauciones para pruebas, referencia al M5/probador de línea, evitar colores universales, procedimiento autorizado/protección de conexiones y detener/solicitar apoyo. Permanecen como complementos, no sustituyen la fuente.
- **Code Review estático:** PASS; siete elementos, sin valores eléctricos específicos, pinouts adicionales ni pasos de instalación nuevos. Solo se modificó el acordeón 1.3.
- **Previsualización:** Playwright 1.57.0 / Chromium 144.0.7559.96 en 390×844 y 1366×900. Siete competencias; documentElement.scrollWidth coincide con viewport. Capturas móvil y escritorio inspeccionadas.
- **Fidelidad:** los detalles fuente están representados; no se modificaron PDF/DOCX.
- **Limitación:** mockup focalizado PASS; render integrado del sitio completo pendiente por falta de red.
