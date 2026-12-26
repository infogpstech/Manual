# Plan de continuidad — Integración del PDF al manual web

- ID: MAN-PDF-WEB-MIGRATION-002
- Fecha de inicio: 2026-12-26
- Repositorio: `infogpstech/Manual`
- Rama de trabajo: `redesign/manual-ux-2026-11-30`
- Rama protegida: `main` — no modificar.
- Fuente principal: `documentos/fuentes/Manual Borrador.pdf`
- Fuente de consulta y extracción visual: `documentos/fuentes/manual/manual.html` y `manual001.png`–`manual115.png`.
- Alcance: continuar la migración desde el contenido ya integrado. Los módulos 1–5 están cerrados y quedan fuera de alcance.

## 1. Objetivo y reglas de continuidad

Migrar el contenido del PDF al manual web como una secuencia de trabajo de campo: preparación, instalación, comprobación, documentación y cierre. Cada instrucción debe aparecer una sola vez en el lugar didáctico correcto. No se trasladan páginas completas como imágenes ni se duplican temas que ya estén desarrollados.

Conservar la información técnica del original. Se permite reorganizar, sintetizar repeticiones y corregir redacción, pero no inventar equipos, requisitos, procedimientos ni resultados. Aplicar las normas editoriales vigentes del usuario: criterios verificables, vocabulario consistente, Orden de Trabajo, Central de Monitoreo, lugar de instalación y canales explícitos (WhatsApp, Telegram o llamada telefónica).

## 2. Estado de la migración y mapa de páginas

| Fuente PDF | Estado web | Acción |
|---|---|---|
| Págs. 1–37 | Módulos 1–5 | Cerrados. No modificar. |
| Págs. 38–39 | Módulo 6, desmontaje de paneles | Integradas en M6. No duplicar. |
| Págs. 40–55 | Módulo 5, arnés, relés, empalmes, encintado y terminales | Integradas. No modificar M1–M5. |
| Págs. 56–90 | Módulo 5 (botón de pánico) y M7 (identificación de conductores, métodos de bloqueo, señales y periféricos) | Ya existe contenido web. Cotejar contra el PDF y registrar únicamente omisiones concretas; no reescribir por estilo sin hallazgo. |
| Págs. 91–93 | Requisitos y normas para instalación | Pendiente de consolidación en M7, junto a los criterios de verificación final. |
| Págs. 94–98 | Pruebas manuales, puesta en marcha, Orden de Trabajo, evidencias y pruebas con Central de Monitoreo | Pendiente de integración en M7 como continuación del proceso de instalación. |
| Pág. 99 | Recorrido, protección y aseguramiento del arnés/unidad | Pendiente de cotejo con M7. Integrar únicamente los criterios no cubiertos. |
| Pág. 100 | Reinstalación de paneles y componentes | M6 §6.6 ya cubre reinstalación y limpieza. Comparar y trasladar solo requisitos únicos; en M7 enlazar a M6, sin duplicar el procedimiento. |
| Págs. 101–103 | Checklist, requisitos de instalación en norma, pruebas, documentación y presentación | Pendiente de integrar en el cierre de M7, evitando repetir listas que ya estén cubiertas. |
| Págs. 104–108 | Desinstalación y reactivación | M9 §§9.4–9.5 ya integradas. Cotejar contra la fuente para localizar detalles omitidos. |
| Págs. 109–115 | Revisión por falla y diagnóstico externo | M8 ya contiene diagnóstico. Cotejar por contenido y registrar diferencias antes de modificar. |

Los módulos 10–12 son material complementario existente (casos por marca y documentación Dashcam). No se renumeran ni se alteran para forzar una correspondencia con capítulos del PDF que no sean su fuente.

## 3. Orden de implementación

### Fase A — Cotejo de contenido ya migrado
1. Comparar M7 con las páginas 56–93; registrar qué contenido ya está cubierto y qué omisiones concretas existen.
2. Comparar M8 con las páginas 109–115.
3. Comparar M9 §§9.4–9.5 con las páginas 104–108.
4. No modificar M1–M5. No duplicar el procedimiento de desmontaje/reinstalación ya incorporado en M6.

### Fase B — Cierre del proceso de instalación en M7
1. Integrar las normas de instalación de las páginas 91–93.
2. Incorporar las pruebas manuales y la puesta en marcha de las páginas 94–95.
3. Incorporar el registro en la Orden de Trabajo y la evidencia fotográfica de las páginas 96–97, diferenciando Tracklink y ControlCar conforme a la fuente.
4. Incorporar las pruebas con la Central de Monitoreo de las páginas 97–98. La verificación de ubicación debe comparar la posición física del vehículo con el reporte de la plataforma.
5. Incorporar los criterios de recorrido y protección de la página 99 que no estén ya cubiertos.
6. Enlazar con M6 §6.6 para la reinstalación de paneles; no copiar su lista completa.
7. Incorporar checklist y criterios de aceptación de las páginas 101–103, consolidando repeticiones.
8. Mantener el orden de escritorio y móvil mediante el CSS responsivo ya usado por el manual. Las figuras deben seguir el patrón de los módulos 1–5: texto y figura colocados junto al paso al que pertenecen en escritorio; apilado legible en móvil, sin scroll horizontal ni imágenes deformadas.

### Fase C — Validación y cierre
1. Verificar todas las referencias de imágenes y archivos.
2. Comprobar estructura HTML, IDs, orden de acordeones, enlaces internos y balance de etiquetas.
3. Comprobar reglas CSS nuevas y breakpoints móvil/escritorio.
4. Cotejar el texto final con las páginas originales y confirmar que no se perdió información.
5. Registrar QA estático y dejar QA visual real como pendiente si no existe navegador de prueba.
6. Actualizar auditoría, changelog y checkpoint con commit y SHA exactos.

## 4. Estrategia de imágenes

- Consultar la página visual de la fuente y los objetos/recursos originales del PDF. Comparar cada imagen con `assets/images` antes de extraer.
- Reutilizar un recurso existente solo si corresponde exactamente a la misma imagen y función.
- Si falta, extraer el objeto original del PDF, recortarlo sin alterar su contenido y renombrarlo según módulo, tema y secuencia. Guardar el archivo final en `assets/images`.
- No utilizar una página completa del PDF como sustituto de sus fotografías o diagramas individuales. Las páginas `manualNNN.png` son referencia visual, no recursos finales por defecto.
- No generar imágenes sintéticas para sustituir evidencia técnica del PDF.
- Registrar página, objeto fuente, nombre nuevo, dimensiones, posición de escritorio y comportamiento móvil.
- Si el binario del PDF no puede procesarse, no simular la extracción: usar la conversión HTML solo como fuente de consulta, probar el acceso binario por GitHub en base64 y el procesamiento local de un archivo materializado. Si esos caminos no están disponibles, registrar los objetos/páginas pendientes y continuar con el contenido textual y los recursos ya existentes.

## 5. Criterio de composición de imágenes según los módulos 1–5

La composición de los módulos nuevos debe seguir los patrones ya utilizados en M1–M5, seleccionando el formato según la función de cada figura y no aplicando un único tamaño a todas:

- **Ancho completo:** diagramas eléctricos, esquemas con texto pequeño, vistas generales, fotografías de ubicación o secuencias que necesiten detalle. Centrar la figura y permitir que utilice el ancho disponible del contenido.
- **Imagen junto al texto:** fotografías o ilustraciones que expliquen un párrafo o paso concreto. En escritorio pueden flotar a la izquierda o derecha o integrarse en una composición de columnas, conservando el orden de lectura y sin separar la imagen de su explicación.
- **Parejas y secuencias:** usar rejillas o filas de dos columnas cuando las imágenes sean comparables o formen una secuencia directa. Mantener el orden y las proporciones; no forzar dos columnas si los detalles dejan de ser legibles.
- **Móvil:** apilar texto e imagen cuando la columna resulte estrecha. Las figuras podrán ocupar el 100 % del ancho disponible cuando lo necesiten; las parejas podrán pasar a una columna o conservar dos columnas solo si siguen siendo claras. No permitir scroll horizontal de la página, deformación, recorte de información ni texto comprimido.
- **Jerarquía:** mantener cada figura inmediatamente después del texto que la introduce o junto al paso que ilustra. Los títulos permanecen encima de la composición correspondiente; las leyendas identifican el caso y sus límites.
- **Implementación:** reutilizar patrones/clases existentes cuando encajen; crear clases específicas y reutilizables solo si hace falta. Mantener CSS en assets/css/style.css; no añadir estilos inline ni JavaScript en HTML.
- **Control de calidad:** antes de mover o dimensionar una figura, revisar su contenido real, proporción, legibilidad y relación con el texto. No asumir que todas las imágenes de una sección deben tener la misma altura o ancho.

## 5. Diferencias entre escritorio y móvil

- Escritorio: mantener el flujo de lectura con imágenes al lado del párrafo o paso correspondiente, parejas o secuencias en columnas cuando el original lo justifique y figuras centradas cuando necesiten mayor detalle.
- Móvil: apilar los bloques que no puedan leerse en dos columnas; conservar proporciones; impedir recortes, deformaciones y desbordamiento horizontal. Las galerías pequeñas pueden conservar dos columnas únicamente si texto y figuras siguen siendo legibles.
- Aplicar clases CSS específicas y reutilizables. No insertar estilos inline ni JavaScript en HTML para resolver composición.
- No cambiar la composición de M1–M5 para adaptar los módulos siguientes.

## 6. Limitaciones técnicas: protocolo de recuperación

1. **PDF binario no disponible en el entorno:** consultar primero `manual.html` y sus páginas PNG; intentar descarga base64 del path exacto del PDF; si se obtiene el binario, materializarlo en el entorno y procesarlo localmente. Nunca afirmar que se extrajo un objeto si solo se consultó una captura de página.
2. **No hay navegador real:** realizar validación estática y registrar explícitamente QA visual pendiente. No declarar aprobado el render ni inventar capturas.
3. **No hay Apps Script, hoja de pruebas o servicios externos:** probar estructura, enlaces, rutas, CSS, JavaScript local y lógica independiente; documentar por separado las pruebas que requieren infraestructura externa.
4. **La fuente no permite verificar una instrucción:** conservar el texto original sin ampliar su alcance, marcar el punto para cotejo y no inventar una regla.
5. **Conector GitHub falla o no permite una operación:** buscar la herramienta exacta en `ALL_TOOLS`, volver a leer el archivo y su SHA, realizar operaciones secuenciales por archivo y verificar el resultado con una nueva lectura. No asumir que una escritura fallida se aplicó.
6. **Conflicto de SHA o cambio concurrente:** volver a leer rama y archivo, comparar cambios recientes y reconciliar antes de reintentar. No usar sobrescritura forzada para resolver un conflicto.
7. **Imágenes inaccesibles o extracción incompleta:** no usar imágenes ajenas ni recreaciones. Registrar nombres y objetos pendientes y continuar con las secciones textuales que sí puedan verificarse.
8. **Tiempo o sesión insuficiente:** actualizar este plan y `Checkpoint.md` con fase actual, último archivo/tema completado, archivo siguiente, SHAs de archivos/commits, pruebas ejecutadas, pendientes y limitación concreta. El siguiente turno debe reanudar desde ese punto, no repetir el trabajo.

## 7. Estado al iniciar este plan

- M1–M5: cerrados y protegidos contra cambios.
- M6: contenido de páginas 38–39 integrado; QA visual del módulo pendiente.
- M7: contiene el proceso de instalación y los temas de páginas 56–90; falta incorporar/cotejar el bloque de cierre de páginas 91–103.
- M8: contiene diagnóstico y descarga de batería; corresponde cotejarlo con páginas 109–115.
- M9: contiene desinstalación y reactivación; corresponde cotejarlo con páginas 104–108.
- M7 §7.7 «Verificación, pruebas y cierre de la instalación» implementado con los requisitos y procedimientos de PDF págs. 91–99 y 101–103; la reinstalación remite a M6 §6.6 para evitar duplicación.
- QA estático de M7 §7.7: 7 acordeones; IDs únicos; etiquetas balanceadas; enlace interno a M6 válido en estructura. Sin imágenes nuevas porque las páginas 91–103 de la conversión solo contienen capturas de página completa, no figuras independientes que deban insertarse.
- Pendiente: cotejo de M7 §§7.1–7.6 con págs. 56–93, cotejo de M8 con págs. 109–115 y M9 con págs. 104–108; QA visual de navegador.
- Siguiente acción: cotejar M7 §§7.1–7.6 y validar cobertura de páginas 56–93; después revisar M8 y M9.
- Último estado de rama conocido antes de este plan: commit `63a51fdbdce028c5fa5440f43d857a3c33127939`. Confirmar HEAD al reanudar.


## 8. Avance de cotejo — M7 y M8 (2026-12-26)

- M7 §§7.1–7.6 cotejados preliminarmente contra PDF págs. 56–93. La página 56 continúa el botón de pánico, ya tratado en M5; la página 77 desarrolla terminales de unión/remachado, cubiertas en M5. No duplicar esos procedimientos. El resto del bloque se corresponde con identificación de conductores, métodos de apagado, motocicletas y periféricos desarrollados en M7; el cierre de págs. 91–93 permanece en §7.7.
- Se aplicó una primera composición imagen-texto en M7 §7.2.3: el listado de señales del interruptor de encendido acompaña la fotografía de acceso al conjunto. Escritorio: columnas texto/figura; móvil: apilado con figura al 100 % del ancho del contenido.
- M8 cotejado contra PDF págs. 109–115. Los apartados de diagnóstico del dispositivo, fallas de instalación, causas externas y criterios de cierre están presentes. M8 amplía el contenido con un bloque de análisis de consumo de batería; no se elimina ni se fuerza una correspondencia artificial con el PDF.
- No se incorporaron imágenes de página completa ni se declararon extracciones nuevas. M8 contiene solo iconos de advertencia como recursos gráficos en su contenido actual; las páginas fuente consultadas no permiten acreditar figuras individuales adicionales para M8.
- Validación estática M7 posterior al cambio: HTML balanceado; IDs únicos; 58 referencias de imagen; nueva composición y reglas CSS responsivas presentes.
- QA visual real de navegador escritorio/móvil: pendiente.
- Siguiente fase: cotejar M9 §§9.4–9.5 contra PDF págs. 104–108; después revisar el resto de M9 si el plan de correspondencia lo requiere y continuar con QA visual.


## 9. Cotejo M9 — desinstalación y reactivación (2026-12-26)

- M9 §9.4 «Desinstalación del dispositivo GPS» cotejado con PDF págs. 104–107. Se confirma cobertura de localización del equipo, consulta de Orden de Trabajo y fotografías, identificación de accesorios, restauración de circuitos, consulta a personal técnico, pruebas posteriores, registro, evidencia, notificación y cierre.
- M9 §9.5 «Reactivación del servicio GPS» cotejado con PDF pág. 108. Se confirma cobertura de elegibilidad del servicio, evaluación de la unidad, diferencia entre modelos vigentes y descontinuados, reprogramación/reemplazo, pruebas y actualización documental.
- El manual web incorpora controles adicionales de seguridad y privacidad, como no publicar IMEI/SIM ni fotografías identificables y detener la intervención cuando no se pueda restaurar un circuito con certeza. Se conservan.
- No se identificaron imágenes individuales faltantes en estas páginas de la conversión; no añadir capturas completas ni figuras inventadas.
- No se requieren cambios de contenido para esta correspondencia en la revisión actual.
- Siguiente fase: revisar visualmente M7–M9 en escritorio y móvil cuando haya navegador verificable; luego cerrar auditoría de migración y comprobar enlaces, recursos y consistencia general.


## 10. Cotejo detallado final — M7 §§7.1–7.6 vs. PDF págs. 56–93 (2026-12-26)

### Resultado
- Se completó el cotejo de las páginas 56–93 utilizando el texto por página de `documentos/fuentes/manual/manual.html` y la estructura vigente de `modulos/modulo7.html`. No se identificó una omisión sustantiva que requiera añadir contenido nuevo a M7 §§7.1–7.6.
- Las páginas 56 y 77 no se trasladan a M7: la pág. 56 continúa el botón de pánico, integrado en M5; la pág. 77 trata terminales de unión/remachado, cubiertas en M5.
- Las páginas 91–93 contienen requisitos y criterios de cierre que ya están consolidados en M7 §7.7.

### Correspondencia comprobada
| Páginas PDF | Contenido de origen | Ubicación web / decisión |
|---|---|---|
| 56 | Continuación de botón de pánico | M5; no duplicar. |
| 57–60 | Identificación de positivo, ACC, IGN y START; corte de ignición y extremos | M7 §§7.2.3, 7.3, 7.4 y 7.5. La configuración del relé se consulta en M5 §5.1.7 desde M7 §7.1. |
| 61–76 | Smart Key/Push Start, bomba de combustible, ignición, BCM, bloqueo de arranque, motocicletas, restricciones y ejemplos | M7 §7.5. La relación específica de modelos con restricción de bloqueo está en M9 §9.3 para evitar duplicación. |
| 77 | Terminales tipo unión y remachado | M5; no duplicar. |
| 78–79 | Alimentación positiva constante y selección de punto de alimentación | M7 §7.2.1. Se conserva el criterio eléctrico sin convertir 10 A o superior en valor universal: el fusible debe corresponder a la ficha del GPS y a la capacidad del conductor. |
| 80–83 | Señal de ignición independiente y apertura de seguros en dos estados | M7 §§7.2.2 y 7.2.3. |
| 84–90 | Antena, micrófono, parlante, buzzer, sensor de temperatura y sensor de nivel de combustible | M7 §7.6; se verificó que los periféricos y sus condiciones de compatibilidad están presentes. |
| 91–93 | Requisitos de instalación, accesorios, relés, vehículos no convencionales y pruebas finales | M7 §7.7; ya integrado. |

### Diferencias deliberadas por seguridad y precisión
- El borrador propone identificar algunas señales mediante cortes de prueba con el motor en marcha. M7 exige diagrama del vehículo y métodos no invasivos; prohíbe cortes exploratorios, puentes o pruebas que puedan detener el motor o alterar sistemas de seguridad.
- El borrador propone forzar pestillos o desconectar sensores de puertas para simular el cierre. M7 indica utilizar únicamente el modo de servicio o procedimiento del fabricante y detener la prueba si no está disponible.
- El borrador indica esperas fijas de reposo y un fusible de 10 A o superior. M7 no universaliza tiempos ni amperajes: requiere seguir el procedimiento OEM y seleccionar la protección conforme a la ficha del equipo y la capacidad del conductor.
- Los modelos restringidos de págs. 75–76 se conservan en M9 §9.3; no se omiten ni se repiten en M7.
- Estas diferencias se consideran decisiones de seguridad/ubicación temática, no omisiones. No se añade un procedimiento inseguro para reproducir literalmente el borrador.

### Validación estática de M7
- SHA HTML: `8cedee97bd975af3033c454f04ae9ee4992a4f15`.
- 58 referencias de imagen (53 rutas únicas); todas las rutas locales existen en `assets/images`.
- IDs sin duplicados; etiquetas HTML comprobadas sin desbalance; anclas internas válidas.
- Enlaces de M7 a M5 §5.1.7 y M6 §6.6: archivos y destinos presentes.
- No se modificó M7 en este cotejo porque no se encontró una omisión real. No se modificaron M1–M5 ni `main`.

### Imágenes y limitación técnica
- Las figuras ya referenciadas por M7 se verificaron contra el árbol del repositorio. No se agregaron capturas de páginas completas ni imágenes sustitutas.
- El PDF original está disponible mediante GitHub en base64 (SHA `2fb4f9e24421a53108803d5e1a4c140c560a8def`), pero el conector no transfiere ese binario al entorno local de extracción en esta sesión. Por tanto, no se declara una extracción nueva de objetos incrustados; la revisión visual de figuras individuales del PDF permanece limitada a la conversión de consulta y a los recursos existentes.
- QA visual real en navegador, escritorio y móvil: pendiente.

### Estado y siguiente paso
- Fase de cotejo detallado M7 §§7.1–7.6: completada, sin omisiones que requieran cambio de código.
- M8 págs. 109–115 y M9 §§9.4–9.5 págs. 104–108: ya cotejados en los registros anteriores; no repetir.
- Siguiente tarea: QA estático integral de M6–M9 (rutas, enlaces, IDs, estructura y CSS responsivo) y QA visual real cuando exista navegador verificable. Mantener pendientes las limitaciones de extracción de imágenes originales y render visual.
- HEAD confirmado al inicio de esta revisión: `3eb183124f3371e358f14f562abe001c727aa516`. Registrar los nuevos commits de gestión al finalizar esta actualización.


## QA estático integral M6–M9 — 2026-12-26
- Rama verificada en HEAD `880fe191c1fdc80524cebc3ae7f12f9add060701`; rama de trabajo no protegida. `main` no modificada.
- Archivos comprobados: M6 `b5b26bb8f67502b70504c70cd171b9383808d2f2`; M7 `8cedee97bd975af3033c454f04ae9ee4992a4f15`; M8 `d5fe433915ab3f87a21f2aa948a0988ea512ad90`; M9 `c64b063888a7d65d25036e7d330b4d8add205f95`.
- Recursos: M6 10, M7 58, M8 3 y M9 3 referencias de imagen; no se detectaron rutas locales de imagen inexistentes. Las rutas locales de CSS, JavaScript, enlaces y archivos referenciados también resuelven en el árbol del repositorio.
- Estructura: IDs únicos en los cuatro módulos; etiquetas comprobadas balanceadas; no se detectaron anclas internas ni destinos entre M6–M9 rotos.
- CSS: `assets/css/style.css` (`66500faadcebfd6fb2fdbcd63c5f538a610a29fd`) con llaves balanceadas y reglas responsivas de `.m7-side-layout`; escritorio en columnas con figura en columna del 40 %, móvil en una columna con imagen al ancho del contenido.
- Interacción de imágenes: `assets/js/image-layout.js` (`8da2a5cb2f5a4664ca2bec7c25de2947d61c4bc4`) procesa figuras directas de `.text-block/.panel`; la figura de M7 §7.2.3 está dentro de un contenedor propio y no entra en el procesamiento automático, por lo que no se detecta colisión con su CSS de composición.
- Resultado: QA estático sin errores bloqueantes detectados. No equivale a validación visual ni prueba funcional en navegador.
- QA visual real escritorio/móvil sigue pendiente; no se dispone de navegador verificable en esta ejecución.
- Siguiente paso: cuando haya navegador, revisar render y legibilidad de M6–M9 en escritorio y móvil; después cerrar la fase visual. No repetir el cotejo textual M7/M8/M9 ya documentado salvo que aparezca un hallazgo concreto.


## Implementación de detalles faltantes — M7 (2026-12-26)
- `modulos/modulo7.html` se actualizó para cerrar tres detalles operativos detectados durante el cotejo:
  1. En §7.2.1 se añadió el método de comprobación de alimentación positiva constante con multímetro digital en V DC, referencia a masa verificada y repetición de la medición tras el tiempo de reposo especificado por el fabricante.
  2. En §7.2.1 se añadió referencia a M5 §5.3 (Empalmes) para realizar la derivación tipo T sin duplicar el procedimiento.
  3. En §7.2.3 se añadió la indicación de acceso al conector del interruptor de encendido con enlaces a M6 §6.4 (desmontaje) y §6.5 (precauciones), sin duplicar instrucciones de desmontaje.
- SHA del archivo actualizado: `b51a6123c696a684d4ee1f79f57cf4dee7ca44f2`.
- Respaldo temporal exclusivo de `modulo7.html`: commit `0afe6a2f3bf7a71ad8d2528e94c80412a1a8fd58`; comparación posterior confirmó que el respaldo coincidía exactamente con el archivo anterior y que el diff contenía solo los tres cambios previstos. Respaldo eliminado después de la comparación; commit de limpieza `017cc33740050709c4ffeb546626d8a398ab6031`.
- QA estático posterior: M6–M9 sin rutas locales faltantes, imágenes inexistentes, IDs duplicados, etiquetas desbalanceadas ni anclas internas rotas. Los tres destinos nuevos (M5 §5.3, M6 §§6.4–6.5) están presentes. CSS balanceado; el contenedor específico de M7 no entra en el selector automático de `image-layout.js`.
- M1–M5 no se modificaron; solo se añadieron enlaces desde M7. No se modificó `main`.
- QA visual real en navegador sigue pendiente.


## Regla editorial: iconos y autoridad del texto (2026-12-26)
- Los iconos son imágenes pequeñas reutilizadas en el manual, no figuras independientes. Respetar su uso histórico y su ubicación en el texto; no añadir pies, explicaciones de su función ni comentarios visibles al lector.
- Triángulo amarillo: nota importante. Triángulo rojo: advertencia. Mantenerlos junto al texto correspondiente.
- Check Engine y EPC representan visualmente los testigos mencionados; Lock y Unlock, los botones de cierre y apertura de seguros. Insertarlos en línea, sin superar la altura de la fila de texto.
- Conservar el texto del borrador como autoridad editorial. Corregir únicamente errores, contradicciones o fallas de lógica; no añadir autorreferencias al PDF, frases genéricas sobre normas externas, diagramas o recomendaciones del fabricante. Las referencias internas se reservan para normas o apartados ya desarrollados en el manual. No añadir explicaciones a los iconos.
