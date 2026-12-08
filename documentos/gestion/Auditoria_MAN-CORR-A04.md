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
