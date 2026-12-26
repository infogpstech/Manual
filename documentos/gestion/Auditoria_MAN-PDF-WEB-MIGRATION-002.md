# Auditoría de inicio — MAN-PDF-WEB-MIGRATION-002

- Fecha: 2026-12-26.
- Repositorio: `infogpstech/Manual`.
- Rama: `redesign/manual-ux-2026-11-30`.
- Rama protegida `main`: no modificar.
- Fuente: `documentos/fuentes/Manual Borrador.pdf` y conversión de consulta `documentos/fuentes/manual/manual.html`.
- Plan persistente: `documentos/gestion/Plan_MIGRACION_PDF_WEB_002.md`.

## Alcance comprobado
- M1–M5: cerrados; quedan fuera del alcance.
- M6: migración de páginas 38–39 realizada en el trabajo anterior.
- M7: ya contiene los temas de instalación de páginas 56–90; se identificó como siguiente trabajo el bloque de normas y cierre de instalación de páginas 91–103.
- M8: ya contiene diagnóstico y descarga de batería; debe cotejarse con páginas 109–115.
- M9: ya contiene desinstalación/reactivación; debe cotejarse con páginas 104–108.
- M10–M12: existen como material complementario y no deben renumerarse.

## Criterio de imágenes
La conversión HTML contiene imágenes de página completa `manual001.png`–`manual115.png`. Esas páginas sirven para cotejo visual; no deben incorporarse como capturas completas cuando el diseño web requiere figuras individuales. Antes de añadir una imagen, comparar con `assets/images` y extraer el objeto fuente exacto si falta.

## Limitaciones y recuperación
El acceso binario al PDF no se ha validado en esta sesión. La conversión HTML permite consultar texto y páginas renderizadas, pero no demuestra por sí sola que se hayan extraído los objetos individuales del PDF. Se debe probar recuperación base64/materialización antes de declarar una extracción; si falla, registrar los recursos pendientes y continuar con texto verificable.

No se dispone de navegador real en esta ejecución. El QA visual de escritorio y móvil debe quedar marcado como pendiente hasta disponer de render verificable.

## Siguiente paso
Integrar en M7 el bloque de requisitos, pruebas manuales, puesta en marcha, documentación, coordinación con Central de Monitoreo, protección del arnés y checklist final, tomando PDF págs. 91–103. M6 §6.6 se utilizará como referencia para reinstalación, evitando duplicar ese contenido.


## Implementación inicial — M7 §7.7 (2026-12-26)
- Fuente cotejada: PDF págs. 91–103 mediante la conversión HTML `manual.html` y las páginas `manual091.png`–`manual103.png`.
- Integrado en `modulos/modulo7.html` el acordeón 7.7 «Verificación, pruebas y cierre de la instalación», con subapartados para requisitos en norma, pruebas manuales, puesta en marcha, Orden de Trabajo y fotografías Tracklink/ControlCar, pruebas con Central de Monitoreo, protección del arnés y checklist/aceptación.
- Se integraron los criterios de las páginas 91–93 y 94–99 y 101–103. La página 100 se resuelve mediante referencia a M6 §6.6, que ya contiene reinstalación y limpieza; no se duplica el procedimiento.
- Prueba de bloqueo/inmovilización redactada con el vehículo detenido y en lugar seguro; se prohíbe ejecutarla en movimiento. La ubicación física se contrasta con la reportada en plataforma.
- Páginas 91–103 de la conversión contienen únicamente la imagen de fondo de página completa por página; no se identificaron figuras independientes para insertar en este bloque. No se añadieron capturas de página como imágenes web.
- PDF base64 accesible por GitHub: SHA `2fb4f9e24421a53108803d5e1a4c140c560a8def`, longitud devuelta 18,920,663 caracteres. No fue posible pasar ese contenido desde el conector al entorno local de extracción de imágenes en esta sesión.
- QA estático M7: siete acordeones; IDs únicos; etiquetas HTML balanceadas; enlace de M7 a `modulo6.html#m6-reinstalacion-limpieza` presente. No se modificó CSS ni JavaScript.
- QA visual real de escritorio/móvil: pendiente. No se declara aprobado el render hasta probarlo en navegador.
- Commits de M7: `f8daf2d5d5ce82ed1ce48c637a193b30b21aec36` (integración) y `3dc86aa272c00f655b8c88ae4222965856a80576` (enlace a M6).
- Siguiente revisión: cotejar M7 §§7.1–7.6 con PDF págs. 56–93; después cotejar M8 págs. 109–115 y M9 págs. 104–108.

- Ajuste de checklist posterior a la primera validación: se añadió la comprobación de encendido e indicadores de estado del GPS según la ficha técnica del modelo. Commit M7: `af9dddc3b3534e0b53edf368330c1d2f49646a09`.


## Revisión de cotejo y criterio visual — M7 §§7.1–7.6 (2026-12-26)

- Se revisó la conversión de consulta del PDF en el tramo de páginas 56–93 y la estructura actual de M7.
- La página 56 contiene la continuación del botón de pánico, tema que pertenece al bloque de arnés/periféricos de M5; no debe duplicarse en M7.
- Las páginas 57–90 desarrollan identificación de conductores, métodos de apagado/bloqueo y periféricos. M7 ya contiene los bloques temáticos correspondientes; las páginas 91–93 pasan al bloque de requisitos y cierre integrado en §7.7.
- La revisión de contenido no justifica trasladar páginas completas ni duplicar instrucciones. Los puntos que requieran validación técnica puntual se conservarán para una comparación más detallada durante el cierre de la fase.
- Se inspeccionaron patrones de imágenes existentes en M1–M5: figuras a ancho completo, figuras junto a párrafos, composiciones 50/50, parejas y galerías. M7 utiliza principalmente figuras independientes; antes de cambiar cada una debe valorarse si su contenido requiere ancho completo, acompañamiento del texto o una secuencia.
- Se establece como criterio de implementación que en escritorio las imágenes puedan compartir espacio con el texto cuando la lectura lo permita y que en móvil se apilen y puedan ocupar todo el ancho disponible. Las parejas solo conservarán dos columnas si mantienen legibilidad.
- No se modificaron M1–M5 ni se alteraron imágenes en esta revisión. No se agregaron figuras nuevas: el cotejo visual de las páginas fuente sigue dependiendo de la conversión de página completa y no acredita objetos originales independientes.
- QA visual en navegador escritorio/móvil: pendiente.
- Siguiente tarea: terminar el cotejo de detalle de M7 §§7.1–7.6, registrar omisiones verificables; después cotejar M8 (109–115) y M9 (104–108). Aplicar el criterio visual anterior solo donde la composición actual no represente bien la relación entre figura y texto.


## Cotejo complementario — M7 §§7.1–7.6 y M8 (2026-12-26)

### M7
- Se revisó el tramo PDF 56–93 frente a los apartados actuales.
- PDF pág. 56: continuación del botón de pánico, ya cubierto en M5; no duplicar.
- PDF pág. 77: terminales de unión y remachado, ya cubiertas en M5; no duplicar.
- Las páginas restantes del tramo se corresponden temáticamente con identificación de señales, métodos de apagado, motocicletas y periféricos de M7. El bloque de requisitos y cierre 91–93 está incorporado en §7.7.
- Se ajustó la composición de §7.2.3 para presentar el texto de identificación de señales junto a la fotografía del conjunto del interruptor. En móvil se apila y la imagen puede ocupar el ancho completo.
- Validación estática: etiquetas balanceadas, IDs únicos y reglas CSS específicas presentes. No se modificaron M1–M5.

### M8
- Se cotejó el contenido de M8 con PDF págs. 109–115. Están presentes el diagnóstico inicial, fallas de ubicación y comunicación, revisión de instalación y bloqueo, señal de ignición, botón de pánico, periféricos, causas externas y conclusión.
- M8 incorpora además material ampliado de diagnóstico de batería y consumo; se conserva como contenido complementario sin forzar su correspondencia con las páginas 109–115.
- No se identificaron figuras individuales nuevas que deban extraerse del PDF a partir de la conversión de consulta. No se insertaron capturas de página completa.
- QA visual real en navegador: pendiente.
- Próximo cotejo: M9 §§9.4–9.5 frente a PDF págs. 104–108.


## Cotejo M9 — PDF págs. 104–108 (2026-12-26)

- M9 §9.4, desinstalación, cubre los temas de las páginas 104–107: localizar GPS y accesorios, consultar registros y evidencia anterior, identificar conexiones, retirar accesorios, restaurar circuitos, solicitar apoyo, verificar funcionamiento, documentar la Orden de Trabajo, resguardar fotografías, notificar a Monitoreo y cerrar el trabajo.
- M9 §9.5, reactivación, cubre la página 108: confirmar servicio, localizar y evaluar unidad, distinguir unidad descontinuada/vigente, priorizar REC, autorizar reprogramación o reemplazo, verificar funciones y actualizar documentación.
- La versión web añade controles de seguridad y privacidad compatibles con el proceso: no publicar IMEI/SIM ni fotografías identificables y no intervenir circuitos que no puedan identificarse/restaurarse con certeza.
- No se detectaron figuras independientes faltantes en la conversión HTML de estas páginas. No se agregaron imágenes.
- Resultado: cobertura textual confirmada; sin cambios de M9 requeridos por este cotejo.
- QA visual navegador de escritorio y móvil: pendiente.
- Próximo paso: QA integral M6–M9 y cierre de la fase de migración con verificación de rutas, recursos y presentación responsiva.


## Auditoría complementaria — cotejo final M7 §§7.1–7.6 (PDF págs. 56–93)

**Fecha:** 2026-12-26  
**Rama:** `redesign/manual-ux-2026-11-30`  
**HEAD de entrada:** `3eb183124f3371e358f14f562abe001c727aa516`  
**Archivo revisado:** `modulos/modulo7.html` (blob `8cedee97bd975af3033c454f04ae9ee4992a4f15`).

### Hallazgo global
No se detectan omisiones sustantivas que requieran modificar M7 §§7.1–7.6. La cobertura está distribuida entre M5, M7, M9 y el cierre M7 §7.7 según la estructura temática del manual. No se modifica el código por ausencia de un hallazgo ejecutable.

### Matriz de hallazgos y destino
1. **PDF pág. 56 — botón de pánico:** corresponde a M5. Duplicarlo en M7 sería una repetición. Sin cambio.
2. **PDF págs. 57–60 — identificación de señales y corte tradicional:** positivo, ACC, IGN y START se desarrollan en M7 §§7.2.3, 7.3 y 7.4; los criterios de apagado están en §7.5. M7 §7.1 remite a M5 §5.1.7 para configuración de relés. Sin omisión.
3. **PDF págs. 61–76 — métodos de apagado, Push Start, bomba, BCM, bloqueo de arranque y motocicletas:** los métodos y sus condiciones están en M7 §7.5. Los modelos con restricción específica se mantienen en M9 §9.3, evitando duplicación. Sin cambio.
4. **PDF pág. 77 — terminales de unión/remachado:** corresponde a M5. Sin duplicación.
5. **PDF págs. 78–79 — alimentación positiva constante:** M7 §7.2.1 incluye selección de fuente, capacidad del circuito y protección. Diferencia: no reproduce el valor genérico «10 A o superior»; aplica la especificación del fabricante y la capacidad del conductor para no sobredimensionar la protección. Diferencia intencional.
6. **PDF págs. 80–83 — señal IGN independiente y apertura de seguros:** M7 §§7.2.2–7.2.3 cubren la independencia de IGN y la verificación de apertura con el vehículo apagado/encendido. Diferencia: no recomienda desconectar sensores ni forzar mecánicamente pestillos para simular reposo; exige el procedimiento OEM. Diferencia intencional.
7. **PDF págs. 84–90 — periféricos:** M7 §7.6 cubre antena GNSS, micrófono, parlante, buzzer, sensor de temperatura y sensor de nivel de combustible, con restricciones de compatibilidad y consulta de documentación. Sin omisión sustantiva.
8. **PDF págs. 91–93 — normas y pruebas finales:** contenido integrado en M7 §7.7. Sin duplicación.

### Diferencias de seguridad verificadas
- El borrador propone cortes de prueba con el motor en marcha para identificar conductores. La versión web exige diagrama eléctrico y métodos de medición no invasivos y prohíbe cortes exploratorios y pruebas que puedan detener el motor.
- El borrador propone simular el cierre de puertas mediante manipulación/desconexión de sensores o pestillos. La versión web remite al modo de servicio o procedimiento del fabricante.
- Los tiempos de reposo no se fijan como regla universal; se aplica el tiempo indicado por el fabricante.
- El fusible no se fija en 10 A o más como regla universal; se selecciona conforme a la unidad y al conductor.
- La relación de modelos restringidos permanece en M9 §9.3.

### QA estático y recursos
- 58 referencias de imagen, 53 rutas locales únicas; todas existen en el árbol de `assets/images`.
- IDs únicos; etiquetas comprobadas sin desbalance; anclas internas válidas.
- Enlaces a M5 §5.1.7 y M6 §6.6: archivo y ancla verificados.
- No se agregaron imágenes, capturas de página completa ni sustitutos. No se hizo modificación de código en esta pasada.
- No se alteraron M1–M5 ni la rama `main`.

### Limitaciones y pendientes
- PDF original recuperado en base64, SHA `2fb4f9e24421a53108803d5e1a4c140c560a8def`; no se pudo materializar en el entorno local para extraer y revisar objetos de imagen incrustados. No se declara extracción nueva.
- QA visual real de escritorio/móvil no ejecutado; pendiente de navegador verificable.
- Próximo paso: QA estático integral M6–M9 y, cuando esté disponible, QA visual real. M8 y M9 ya cuentan con cotejos registrados; no repetir esos análisis salvo que QA encuentre un problema concreto.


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
