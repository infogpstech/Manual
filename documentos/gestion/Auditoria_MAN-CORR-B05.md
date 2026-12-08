# Auditoría — MAN-CORR-B05: cobertura del alternador entre PDF y DOCX

- **Fecha:** 2026-12-07.
- **Hallazgos:** QA-VIS-025 y QA-VIS-043.
- **Web:** modulos/modulo1.html, apartado 1.2.5.

## Evidencia documental
- **PDF consolidado:** la búsqueda en el texto completo extraído no localizó «alternador», «regulador» ni «sistema de carga».
- **DOCX Parte VII:** párrafos 1266–1291 incluyen «Diagnóstico del sistema de carga y del alternador». Contienen causas posibles (alternador, regulador, correa, conexiones, terminales, cableado/fusibles principales, carga inteligente y batería); medición de tensión con motor apagado/en marcha; comparación con especificaciones del fabricante; intervalo orientativo de 13,8–14,7 V para sistemas convencionales; advertencia de que alternadores inteligentes pueden variar y una lectura aislada no basta; comprobación de corriente con pinza amperimétrica.
- **Web M1 1.2.5:** ofrece una introducción general: alternador convierte energía mecánica en eléctrica, salida rectificada, regulador de tensión, componentes de carga, problemas de correa/conexiones y estrategias de carga inteligente. No publica un rango de voltaje y remite el diagnóstico detallado al módulo.

## Evaluación
La sección web tiene respaldo sustantivo en DOCX Parte VII, aunque es una síntesis y no reproduce el procedimiento de diagnóstico. No existe contradicción técnica directa entre el texto web y el DOCX; la diferencia es que el PDF consolidado no incorpora el contenido de alternador. Las normas declaran Word y PDF fuentes de verdad, pero no establecen cuál prevalece cuando difieren en cobertura.

## Decisión requerida
- **Opción recomendada:** aprobar DOCX Parte VII como fuente vigente para el tema alternador, conservar 1.2.5 como resumen conceptual y programar la actualización del PDF consolidado.
- **Opción alternativa:** limitar el contenido web al alcance del PDF y retener la ampliación hasta que se actualice el PDF.

## Restricción
No se modifica el contenido web ni los documentos fuente hasta decisión expresa. No inventar precedencia por fecha o conveniencia.

## Estado
BLOQUEADA por decisión editorial/técnica. Siguiente tarea independiente: MAN-CORR-C04.
