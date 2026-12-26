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
