# Registro de tareas activas — continuación 59

## MAN-CORR-B01 — restituir competencias de instalación M1

- **Fecha:** 2026-12-07.
- **Fase:** 2 — M1: contenido y trazabilidad didáctica.
- **Prioridad:** media.
- **Rama:** redesign/manual-ux-2026-11-30.
- **Base protegida:** main — NO MODIFICAR.
- **Estado:** IMPLEMENTACIÓN Y PREVISUALIZACIÓN LOCAL COMPLETADAS; integración del sitio completo pendiente de red.
- **Checkpoint de inicio:** MAN-CP-MAN-CORR-B01-INICIO-127.

### Fuentes
- PDF consolidado p.7, «2. Conocimientos para la instalación de GPS».
- DOCX Parte I p.8, párrafos 140–163.
- Artefacto textual run 47842603679 / artifact 16070121595.
- Artefacto de render run 47893102337 / artifact 16091319603.
- PDF SHA 2fb4f9e24421a53108803d5e1a4c140c560a8def; DOCX Parte I SHA 49f85292df0ae2eabe6e7ec538f9025ef462ce84.

### Correcciones obligatorias
1. Fundamentos de Electricidad Vehicular: recuperar V, A, Ω, flujo de energía, conexiones seguras y prevención de sobrecargas.
2. Familiaridad con el Sistema Eléctrico y Mecánico: recuperar identificación de batería, caja de fusibles, arranque/ignición y capacidad de operar transmisiones manual y automática para pruebas de seguridad y movilidad.
3. Manejo de Herramientas de Diagnóstico y Corte: recuperar alicates, desarmadores, pelacables y destreza en multímetro para validar señales antes de empalmar.
4. Interpretación de Diagramas y Esquemas: recuperar diagramas eléctricos, mapas de cableado y puntos exactos B+, ACC e Ignición recomendados por fabricante.
5. Seguridad y Prevención de Riesgos: recuperar prevención de cortocircuitos, daños ECU y accidentes personales; priorizar aislamiento correcto.
6. Comunicación y Documentación: recuperar interacción profesional, reporte del estado inicial y documentación mediante OT o fotografías.
7. Diagnóstico y Resolución de Problemas: recuperar identificación y resolución de fallas durante/después y comprobación de que los sistemas originales sigan operando.

### Aclaraciones web que pueden permanecer como complemento
- Referencia al M5 para uso/limitaciones del probador de línea y herramientas.
- No asumir colores universales ni seleccionar conexiones por suposición.
- Seguir procedimiento autorizado y mantener conexiones protegidas.
- Detener trabajo y solicitar apoyo técnico cuando la anomalía no pueda resolverse con la información disponible.
Estas aclaraciones no deben sustituir ni resumir el contenido fuente ni convertirse en nuevos procedimientos.

### Alcance
- Archivo: modulos/modulo1.html, acordeón 1.3.
- No modificar PDF/DOCX fuente, tablas, glosario ni otros módulos.
- No introducir valores de voltaje, secuencias, pines adicionales o especificaciones que no estén en esta fuente.

### Criterios de aceptación
1. Los siete títulos y todos los detalles fuente aparecen completos.
2. Las aclaraciones web se conservan solo como complemento claramente separado.
3. No se añaden procedimientos ni valores técnicos nuevos.
4. Se compara el contenido final con PDF p.7 y DOCX p.8.
5. Respaldo exacto, diff, Code Review y previsualización 390/1366 registrados.

### Resultado de implementación y previsualización
- Respaldo exacto: modulos/modulo1.html SHA 53991a019d890830a71643bf825087b4d9dbe52f; archivo actualizado SHA 445240b1d1557297855a0a066de01fd8778be8c5.
- Se restauraron los siete títulos y detalles de PDF p.7/DOCX Parte I p.8: V/A/Ω, flujo de energía y sobrecargas; batería/caja de fusibles/arranque y transmisiones manual/automática; alicates/desarmadores/pelacables y multímetro antes de empalmar; diagramas/mapas y puntos B+/ACC/Ignición; cortocircuitos/ECU/accidentes y aislamiento; reporte inicial/OT/fotografías; diagnóstico y continuidad de sistemas originales.
- Se conservaron como complementos las precauciones para pruebas, referencia M5/probador de línea, no asumir colores universales, procedimiento autorizado/protección de conexiones y detención/solicitud de apoyo.
- Code Review estático: PASS; 7 competencias, sin valores de voltaje ni pinouts añadidos, sin nuevos pasos de instalación.
- Mockup Playwright 1.57.0 / Chromium 144.0.7559.96: 390×844 y 1366×900; 7 elementos, scrollWidth igual a viewport, títulos y texto legibles. Capturas revisadas.
- Comparación fuente: todos los detalles requeridos presentes; PDF/DOCX originales no modificados.

### Siguiente tarea
MAN-CORR-B02 — restituir glosario y terminología fuente M1.
