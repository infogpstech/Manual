# Auditoría focalizada — MAN-CORR-A04: propósito y economía editorial M1

- **Fecha:** 2026-12-07.
- **Rama:** redesign/manual-ux-2026-11-30.
- **Checkpoint:** MAN-CP-MAN-CORR-A04-INICIO-121.
- **Hallazgos base:** QA-VIS-029 y QA-VIS-034.

## Evidencia y decisiones

| Archivo | Ubicación | Observación | Decisión |
|---|---|---|---|
| modulos/modulo1.html | líneas 28–34 | El bloque #m1-introduccion tiene clase text-block y contiene cuatro párrafos de propósito. | Conservar los cuatro párrafos y su orden. |
| assets/css/style.css | línea 162 | #m1-introduccion aplica text-align:left y prevalece sobre .text-block{text-align:justify}. | No hay aprobación registrada para la excepción; el changelog la mantiene como hallazgo pendiente. Cambiar a text-align:justify. |
| modulos/modulo1.html | línea 316 | «1.3. Conocimientos y habilidades básicas para la instalación». | Acortar a «1.3. Conocimientos y habilidades básicas», alineado con el concepto fuente y sin redundancia contextual. |
| modulos/modulo1.html | línea 330 | Primera oración remite a módulos concretos; segunda explica que la sección es guía y no sustituye procedimientos. | Conservar la referencia concreta y retirar la segunda oración metatextual. |
| modulos/modulo1.html | línea 334 | «1.4. Glosario de términos operativos». | Conservar: la especificidad operativa añade valor. |
| modulos/modulo1.html | línea 370 | Frase final remite de forma genérica a procedimientos desarrollados en otros módulos. | Retirar: repite la estructura del manual y no define términos. |

## Norma aplicable
Normas_repositorio.md establece que el texto del manual debe presentarse justificado. El registro de CHANGESLOGS.md para QA-VIS-029 aclara que la alineación izquierda fue registrada como excepción/hallazgo pendiente y que no se modificó CSS; no constituye aprobación.

## Previsualización comparativa
Se compararon los cuatro párrafos actuales en 390 y 1440 px, con alineación izquierda y justificada. La versión justificada respeta la norma; en móvil presenta espacios interpalabra más amplios, propios del algoritmo de justificación, pero conserva legibilidad y no genera overflow. No se cambia la regla general ni se añade una excepción móvil.

## Alcance y riesgos
- Solo cambia una propiedad CSS, un título y dos frases editoriales.
- No modificar los cuatro párrafos del propósito ni las siete competencias.
- No retirar la referencia concreta a M5 en el listado de competencias ni otras referencias útiles.
- No alterar definiciones, tablas, imágenes, numeración ni contenido fuente.

## Estado
Auditoría completada; implementación autorizada. No se modificó código durante la auditoría.


## Resultado de implementación y previsualización — 2026-12-07

- **Respaldos exactos:** modulos/modulo1.html SHA `7fc4a477d16c1226cf6201041f414b2a82ab8208`; assets/css/style.css SHA `280911fcd324d01654477f3e0ff58c43c55da2fe`.
- **HTML:** título 1.3 acortado a «Conocimientos y habilidades básicas»; la frase concreta de referencia a módulos se conserva; retirada únicamente la segunda oración metatextual de 1.3; retirada la frase final genérica de 1.4. Título y primer párrafo del glosario conservados.
- **CSS:** #m1-introduccion pasa de text-align:left a text-align:justify conforme a la norma; no se añade una excepción móvil.
- **Comparación con respaldo:** cuatro párrafos de propósito y siete competencias permanecen idénticos; definiciones y filas del glosario sin cambios.
- **Code Review estático:** PASS; dos archivos, tres cambios de contenido puntuales y una propiedad CSS.
- **Previsualización:** Playwright 1.57.0 / Chromium 144.0.7559.96 a 390×844 y 1440×1000. Computed text-align=justify; cuatro párrafos del propósito; título 1.3 breve; documentElement.scrollWidth coincide con viewport. Capturas inspeccionadas.
- **Limitación:** mockup focalizado PASS; la página completa del repositorio no pudo cargarse por falta de red. Integración visual real pendiente.
