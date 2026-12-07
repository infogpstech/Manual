# Registro de tareas activas — continuación 40

## MAN-QA-VISUAL-FUNCIONAL-002 — auditoría visual comparativa por módulos
- **Rama:** `redesign/manual-ux-2026-11-30`.
- **Fase:** auditoría observacional; no modificar ni corregir código, contenido, estilos, imágenes o estructura.
- **Auditoría única:** `Auditoria_QA_Visual_Funcional_2026-12-07.md`.
- **Normas:** `NORMAS_DESARROLLO.md` y `Normas_repositorio.md`.
- **Criterio de cierre:** cerrar cada módulo cuando todas sus secciones y medios dentro del alcance hayan sido comparados y sus hallazgos registrados. Las correcciones y pruebas Beta son posteriores y no bloquean el cierre de auditoría.

### Estado
- **M1: CERRADO — QA-VIS-055.** Hallazgos abiertos permanecen en sus registros individuales y no bloquean el cierre visual.
- **M2: EN CURSO — QA-VIS-056–068.** Comparados los bloques de modelos y periféricos descritos en las entradas QA-VIS-056–068. Falta consolidar la evidencia de todas las secciones y no existe captura Chromium renderizada; no afirmar responsive ni posición final.

### Continuación de hallazgos recientes
### QA-VIS-065 — micrófono y parlante M2 2.3.3–2.3.4 (2026-12-07)
- Fuente pp.10–11: micrófono rojo→pin 1 MICP; dorado→pin 2 AGND/cable gris línea negra. La web no conserva la asignación específica como referencia.
- Fuente p.11 exige micrófono oculto/no visible y firmemente sujeto; web mantiene ubicación protegida y captación, pero suaviza la condición de invisibilidad.
- Fuente p.12 limita comunicación del servicio al titular del contrato y establece discreción/confidencialidad. Web añade representante formalmente autorizado, personal autorizado y «normativa aplicable»; cotejar con norma editorial vigente.
- Parlante: las cuatro conexiones fuente (rojo/positivo, negro/GND, blanco/pin 9, azul/pin 10) y criterios principales de ubicación se conservan.
- No modificar el manual durante auditoría; imágenes ya trazadas en QA-VIS-057/060.


### QA-VIS-066 — figuras de periféricos M2 2.3.4–2.3.6 (2026-12-07)
- Fuente p.14: ilustración de ubicación del parlante y fotografía del buzzer; fuente p.15: conjunto de sensor de temperatura y sensor de nivel de combustible.
- Los bloques web no contienen referencias de imagen. QA-VIS-057/060 registran ausencia general; este hallazgo identifica las cuatro figuras y su función.
- Distinguir ilustración didáctica de fotografías de componentes. Restitución pendiente de fase de implementación; sin cambios durante auditoría.


### QA-VIS-067 — buzzer y sensores M2 2.3.5–2.3.6 (2026-12-07)
- Se confirma que la web conserva buzzer negro→GND y rojo→salida programable (referencia pin 7/café), con advertencias de confirmar modelo/revisión.
- Se conserva la necesidad de módulo adicional y configuración del sensor de temperatura; la fuente no define pinout en ese apartado.
- Se conservan GV300W/GV310LAU, baja frecuencia y variabilidad del sensor de combustible. Sin omisión textual sustantiva identificada.
- Figuras ausentes: QA-VIS-066. Sin cambios de código durante auditoría.


### QA-VIS-068 — figuras de modelos GPS M2 2.1 (2026-12-07)
- Fuente p.9: GV55/GV100 → GV300/GV300N/GV300L → GMT100 → CalAmp. Web: CalAmp se integra en la primera figura compuesta y GMT100 aparece en la segunda; orden invertido de los dos últimos grupos.
- Fuente p.10: GV300W, GV310LAU, GV58LAU y GV75W; los cuatro modelos están representados en los recursos web.
- Revisar dimensiones/alineación responsive en navegador; sin reordenar durante auditoría.


### QA-VIS-069 — verificación DOCX del bloque de configuración estándar M2
- Se revisaron las extracciones textuales de las siete partes DOCX originales (run 47842603679; SHA-256 981d64e6e6563f7000d72b20e6aaaacf7a8d24d6bb768cf3ed4120ec327ffc19).
- No se localizaron las instrucciones generales de medir antes de cortar, cortar en diagonal conductores no utilizados ni conservar longitud de reserva.
- Parte IV, párrafo 155, solo recomienda elegir la ubicación del botón de pánico antes de cortar/ajustar el cable del pulsador; no respalda el bloque general.
- QA-VIS-064 queda complementado. No modificar el bloque durante auditoría.
- Pendiente M2: inspección visual renderizada móvil/escritorio de posición, escala, flujo, recortes y responsive.
