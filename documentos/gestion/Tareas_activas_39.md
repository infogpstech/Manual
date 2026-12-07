# Registro de tareas activas — continuación 39

## MAN-QA-VISUAL-FUNCIONAL-002 — auditoría visual comparativa por módulos
- **Rama:** `redesign/manual-ux-2026-11-30`.
- **Fase:** auditoría observacional; no modificar ni corregir código, contenido, estilos, imágenes o estructura.
- **Auditoría única:** `Auditoria_QA_Visual_Funcional_2026-12-07.md`.
- **Normas:** `NORMAS_DESARROLLO.md` y `Normas_repositorio.md`.

### Criterio de cierre vigente
La auditoría visual consiste en comparar el manual web con las fuentes y registrar hallazgos. Un módulo se cierra cuando todas sus secciones y medios dentro del alcance fueron comparados y los hallazgos quedaron documentados. No se exige corregir incidencias, validar decisiones técnicas ni completar pruebas Beta para cerrar la auditoría visual. Las correcciones se ejecutarán en una fase posterior autorizada. Toda evidencia no obtenida debe declararse como pendiente, nunca aprobarse por suposición.

### Estado
- **M1: CERRADO — QA-VIS-055.** Comparados introducción, presaberes, competencias, glosario, fundamentos 1.2.1–1.2.10 y HTML convertido páginas 5–9. Los hallazgos QA-VIS-001/002/003/004/024/025/029/032/033/034/041/044 y verificaciones Beta conservan sus estados individuales; no bloquean el cierre visual.
- **M2: EN CURSO — QA-VIS-056–068.** Comparación visual de páginas fuente 9–13 y recursos web. Se detectó diferencia de agrupación/orden CalAmp/GMT100 y de acercamiento de etiquetas GV300; se identificaron equivalentes para conectores, mapa de pines, GV58 B1 y GV75W. Los PNG fuente manual009–manual013 fueron inspeccionados.
- **Limitación M2:** no hay captura Chromium renderizada de M2 en la evidencia consultada. No afirmar posición final, escala CSS ni responsive. Continuar con DOCX/PDF y las secciones restantes para completar el cotejo.

### Próximos pasos
1. Completar el cotejo de M2 2.2 (modelos/pines) con PDF, Word y HTML convertido, incluidos recortes de etiquetas y tabla de pines.
2. Continuar con M2 2.3 (periféricos: botón de pánico, antena, micrófono, parlante, buzzer y sensores) y verificar procedencia, orden y ubicación de cada figura.
3. Obtener una vista renderizada de M2 móvil/escritorio mediante un método disponible; si no es posible, dejar la posición responsive expresamente pendiente y seguir auditando los recursos comparables.
4. Registrar hallazgos en el único archivo de auditoría, actualizar Beta y checkpoint y continuar al siguiente bloque sin detenerse.

### Restricciones
- No aplicar correcciones ni cambios productivos durante esta fase.
- No bloquear el cierre de un módulo por defectos que ya estén registrados.
- No iniciar implementación hasta una fase posterior con autorización expresa.


### QA-VIS-057 — periféricos M2 (2026-12-07)
- Fuentes visuales: HTML convertido manual055/056 (botón de pánico) y manual084–090 (antena, micrófono, parlante, buzzer y sensores).
- Botón de pánico: los cuatro sujetos de la fuente existen en web, pero el orden DOM de los tres primeros no coincide con la secuencia visual fuente.
- Antena externa, micrófono, parlante, buzzer y sensores de temperatura/nivel de combustible: imágenes/diagramas presentes en las páginas fuente y sin referencias equivalentes en el HTML de M2. Hallazgo visual confirmado.
- Sin captura Chromium M2; posición/escala/responsive pendientes. No se realizan correcciones.
- **Siguiente:** continuar el cotejo de M2, rastrear los recursos de periféricos contra los DOCX correspondientes y revisar las secciones restantes. M1 permanece cerrado.


### QA-VIS-058 — refinamiento de recursos GV300/GV58 (2026-12-07)
- Las vistas de etiquetas GV300W/GV300LAU sí están presentes en archivos web independientes; la sospecha provisional de omisión de QA-VIS-056 queda descartada.
- Los recursos de arnés GV300/GV58 corresponden visualmente a figuras de la fuente de ensamble de arnés (HTML p.40), pero se ubican dentro de los apartados de modelos de M2: registrar diferencia de contexto/ubicación.
- El recurso GV58 con portafusible 5A no tiene equivalente exacto identificado en las páginas revisadas y aparece junto al aviso fuente de ausencia de fusible aéreo: registrar ambigüedad de contexto, sin interpretación técnica.
- M2 sigue abierto; no hay captura Chromium renderizada. Continuar cotejo de las demás secciones y medios, sin corregir.


### QA-VIS-059 — jerarquía y tablas M2 (2026-12-07)
- La fuente p.9 presenta introducción, clasificación/capacidades y unidades descontinuadas; la web distribuye estos contenidos entre acordeones 2.1/2.2 y amplía la introducción.
- Las tablas fuente de p.11–13 se representan en web con diagramas y listas. Se verificó que el HTML enumera los pines 1–16 GV300; se registra diferencia de formato/jerarquía, no omisión automática.
- M2 sigue abierto. Pendiente captura Chromium para evaluar presentación final y responsive; continuar con el resto de secciones/medios.


### QA-VIS-060 — cotejo textual/visual de periféricos M2 (2026-12-07)
- Fuente: manual.html, páginas impresas 9–15 (manual084–manual090); inspección visual de las siete páginas y comparación con M2 2.3.2–2.3.6.
- Antena: M2 no conserva explícitamente conector tipo F roscado ni su procedimiento de ajuste.
- Micrófono: falta asignación fuente rojo→pin 1 MICP y dorado→pin 2 AGND; la redacción genérica de no usar colores/pinout puede entrar en conflicto con la referencia específica. Se registró también la diferencia de recomendación de soldadura/cola de rata y la adición de «representante formalmente autorizado» en la coordinación del servicio.
- Parlante: M2 conserva pines y colores, pero no reproduce claramente alimentación preferente desde arnés GPS ni preparación previa soldada de señales.
- Temperatura: fuente presenta módulo adicional como requisito; M2 lo formula como posibilidad.
- CAN/BCM: el texto añadido al bloque de sensor de combustible no aparece en ese pasaje fuente; referencias separadas existen en otros contextos (CAN page15 y BCM page69). Trazabilidad pendiente.
- Imágenes: antena, micrófono/pinout/ubicaciones, parlante/cableado/ubicación, buzzer y sensores de temperatura/combustible, además de triángulos amarillos en páginas 9,10,12,13,14, no tienen referencias en los bloques M2 correspondientes.
- Sin captura Chromium M2; posición/escala/responsive pendiente. Sin correcciones productivas.


### QA-VIS-061/062 — botón de pánico y modelos/pines M2 (2026-12-07)
- QA-VIS-061: páginas fuente 55–57 comparadas con 2.3.1; se conservan cuatro ubicaciones, pero M2 omite la condición de pulsador dañado, condensa detalles y añade «Naranja en la mayoría de modelos» sin que esa sección fuente lo indique.
- QA-VIS-062: diferencia de pin 10 GV300 (fuente morado/línea blanca; web morado/línea negra); pin 6 omite chasis/borne negativo; GV58 omite precauciones de versiones sin conector y fusible aéreo; GV75W presenta diferencia sobre empalmes directos al arnés y protección contra humedad.
- Mantener discrepancia GV75W sin resolver hasta validación técnica posterior. M2 sigue en auditoría; no modificar código.


### QA-VIS-063 — triángulos amarillos de precaución M2 (2026-12-07)
- Fuente páginas 12–13: triángulo amarillo de aproximadamente 75–80 px sobre página de 918 px, junto a marcos de aviso.
- Web: `.warning-icon` fijado a 34×34 CSS px; aviso dentro de recuadro gris con borde lateral. Diferencia estática registrada; tamaño renderizado/responsive pendiente de captura Chromium.
- No equiparar estos triángulos amarillos a iconos rojos de riesgo eléctrico.


### QA-VIS-064 — configuración de instalación estándar M2 (2026-12-07)
- El bloque posterior a 2.3.1 recomienda medir antes de cortar, cortar en diagonal los conductores no usados y conservar longitud de reserva.
- No se encontraron coincidencias ni variantes textuales en todo el HTML fuente convertido. Pendiente cotejo DOCX para descartar redacción alternativa.
- Mantener el contenido sin cambios hasta completar la evidencia; M2 continúa en auditoría.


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
