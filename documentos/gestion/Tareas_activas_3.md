# Continuación de tareas activas — UX033

## MAN-UX-CONT-089 — verificar densidad de M6/M8/M9/M10
- **Fase:** UX033 — cobertura editorial y trazabilidad de fuentes.
- **Estado:** auditoría comparativa completada (MAN-CP-UX-AUD-143); implementación pendiente de aprobación editorial/técnica.
- **Requisitos iniciales:** cotejar M6, M8, M9 y M10 con sus fuentes y determinar si la brevedad/ausencia de figuras es intencional.
- **Hallazgos derivados:** M6 presenta cobertura parcial de técnicas de desmontaje/reinstalación; M8 omite la mayor parte del diagnóstico documentado en Parte VII; M9 no desarrolla restricciones y factibilidad de vehículos no convencionales; M10 contiene afirmaciones sin respaldo OEM específico localizado.
- **Archivos auditados:** `modulos/modulo6.html` (1–158), `modulos/modulo8.html` (1–89), `modulos/modulo9.html` (1–89), `modulos/modulo10.html` (1–79).
- **Fuentes:** artifact `fuentes-extraidas`, run 46716821513; DOCX Partes II–VII. Referencias: Parte III 1.2–1.6; Parte VI 6.5.6; Parte VII 2, 8.8 y 11.
- **Restricciones:** no añadir pasos de relay/corte, fusibles, Smart Key o HV sin aprobación técnica/OEM; no generalizar afirmaciones por marca.
- **Plan:** `documentos/gestion/Plan_implementacion_UX033.md`.
- **Siguiente:** aprobar alcance editorial/técnico y después implementar por módulos con respaldo y pruebas.


## MAN-SRC-096 — cotejar periféricos y normas generales de instalación de Parte VII
- **Fase:** UX034 — extracción y trazabilidad de fuentes II–VII.
- **Estado:** auditoría comparativa inicial completada; implementación pendiente de revisión técnica/editorial.
- **Fuente:** `Manual Borrador_parte VII.docx`, secciones «Consideraciones de Instalación», «Ubicación del micrófono», «Consideraciones del Servicio», «Parlante», «Otros Periféricos» y sección 7 «Requisitos y normas para la Instalación de GPS y Accesorios».
- **Módulos contrastados:** M2 (pinout/periféricos), M4 (ensamble del arnés), M5 (instalación), M7 (identificación/señales), M9 (casos especiales) y M10 (fabricantes).
- **Hallazgos:** micrófono, privacidad/confidencialidad y ubicación no tienen apartado equivalente en módulos; parlante tiene mención general en M2/M4, pero no documenta cable blanco/azul hacia pines 9/10; buzzer pin 7/café no aparece documentado en módulos consultados; sensor de temperatura tiene frase fuente incompleta y no especifica pinout; sensor de combustible se difiere explícitamente a documentación del sensor/módulo.
- **Normas generales:** la fuente contiene 13 grupos de aceptación (seguridad, identificación, alimentación, tierra, empalmes, tendido, ubicación GPS, antena, accesorios, relés/bloqueos, vehículos no convencionales, pruebas y condición final). No existe un checklist único que agrupe íntegramente estos criterios en los módulos consultados.
- **Riesgos:** no publicar ubicaciones de micrófono sin autorización/privacidad; no confirmar pines/modelos sin documentación OEM; no inventar conexión de temperatura; no crear procedimiento de sensor de combustible. Los criterios sobre relés/bloqueos y circuitos críticos permanecen sujetos a revisión técnica.
- **Decisión:** documentar las brechas y diseñar una propuesta de ubicación editorial, sin modificar HTML ni pinouts en esta fase.
- **Plan:** `documentos/gestion/Plan_implementacion_UX034.md`.


## MAN-SRC-097 — matriz de cobertura de los 13 requisitos generales de instalación
- **Fase:** UX035 — trazabilidad editorial de requisitos y checklist de instalación.
- **Estado:** matriz de cobertura y propuesta editorial completadas; implementación pendiente de aprobación editorial y validaciones técnicas/OEM.
- **Requisitos iniciales:** asignar cada uno de los 13 grupos de la Parte VII, sección 7, a los módulos web actuales; diferenciar cobertura existente, parcial y ausente; definir cómo conservar el checklist 8.8 sin duplicarlo.
- **Fuente principal:** Manual Borrador_parte VII.docx, sección 7, 8.8 «Verificación Post Instalación» y 8.9 «Requisitos de una instalación en norma».
- **Módulos auditados:** M1–M10; estructura revisada mediante encabezados y acordeones actuales.
- **Restricciones:** no crear otro checklist paralelo; no repetir en módulos las casillas del 8.8; no alterar procedimientos de circuitos críticos, relés, periféricos o vehículos especiales sin validación técnica/OEM; conservar documentación y pruebas en el flujo existente.
- **Hallazgos:** cobertura parcial en 11 grupos, insuficiente en instalación GPS y antena; relés/bloqueos presentes con reserva técnica. M4 sección 20 contiene solo tres fotografías de certificación, no el checklist 8.8.
- **Decisión:** 8.8 será el único checklist final, recomendado en M4 sección 20; 8.9 se usa como fuente de criterios y no se duplica como segunda lista.
- **Entregable:** documentos/gestion/Matriz_requisitos_instalacion_UX035.md.
- **Plan:** documentos/gestion/Plan_implementacion_UX035.md.


## MAN-UX-EDT-141 — completar criterios de tendido GPS y registro de instalación
- **Fase:** UX036 — ampliación editorial de requisitos no críticos respaldados por Parte VII.
- **Estado:** auditoría y respaldo completados; implementación pendiente.
- **Alcance:** M4, añadir criterios de tendido/protección del cableado y fijación/ubicación del GPS basados en Parte VII §7, puntos 6 y 7; M3, enumerar datos mínimos de registro basados en Parte VII §8.3.
- **Hallazgos:** M4 ya planifica ubicación para calcular longitud, pero no desarrolla ruta, sujeción, holgura y exposición ambiental; M4 ya aborda terminales de chasis y contacto metálico, por lo que no se duplicará; M3 describe la orden de trabajo, pero no enumera los campos de IMEI, SIM, funciones instaladas y observaciones.
- **Respaldos previos:** modulo3.html blob SHA 96196b4985c0036f831562b8489dd6993e2b1477; modulo4.html blob SHA d4e5876d1f2097e914269c9d26768298b7fd3f36 (commit base 562809f8ce38682efa168a821d0979414c6b4412).
- **Restricciones:** usar solo criterios textuales de la fuente; no añadir valores, pinouts, procedimientos de corte, ubicación de micrófono ni instrucciones OEM; no modificar imágenes, CSS, JS, IDs o navegación.
- **Plan:** documentos/gestion/Plan_implementacion_UX036.md.


## Resultado MAN-UX-EDT-141 — implementación M3/M4
- **Estado:** implementación completada; revisión estática favorable; Pages y navegador real pendientes.
- **M4:** se añadieron «Distribución, tendido y protección del cableado» y «Ubicación y fijación de la unidad GPS» dentro de «Ensamble del Arnés Eléctrico», conforme a Parte VII §7.6–7.7.
- **M3:** se añadieron los campos de IMEI, SIM, funciones instaladas, observaciones y condiciones particulares para futuras intervenciones, conforme a Parte VII §8.3.
- **Comparación inversa:** al retirar únicamente los bloques añadidos, M3 y M4 coinciden exactamente con los respaldos. M3 original blob 96196b4985c0036f831562b8489dd6993e2b1477; M4 original blob d4e5876d1f2097e914269c9d26768298b7fd3f36.
- **Revisión estática:** cero IDs duplicados (M3: 15; M4: 8), cero desbalances de etiquetas; no se modificaron IDs existentes, CSS, JS, imágenes ni navegación.
- **Commit de implementación:** bc394856634b3378a86ce170c02f17e98fc5a1a3.
- **Pendiente:** build Pages del commit restaurado/actualizado y prueba real responsive/teclado. No cerrar la tarea hasta registrar esas verificaciones.


## MAN-UX-EDT-142 — incorporar checklist único de verificación post instalación
- **Fase:** UX037 — checklist de aceptación y entrega.
- **Estado:** auditoría y respaldo completados; implementación pendiente.
- **Alcance:** ampliar una sola vez M4 sección 20 «Estándares de Calidad y Protocolo de Entrega» con el checklist fuente de Parte VII §8.8, conservando sus cinco bloques.
- **Hallazgo:** M4 sección 20 contiene tres fotografías de certificación y no incluye un checklist; no se encontró otra copia completa en los módulos.
- **Respaldo:** modulo4.html blob SHA cb10dc735cd2bd3e010e082a5e8247b8af39cf01, commit base c27be2dcf99386a7b709f9122b955d5e83c129ed.
- **Restricciones:** no repetir las casillas en M3/M6/M8 ni añadir métodos de prueba nuevos; conservar el contenido didáctico en sus módulos y usar solo los puntos de 8.8. El bloque de herramientas/limpieza será resumen de control, no reemplazo del desarrollo de M6.
- **Plan:** documentos/gestion/Plan_implementacion_UX037.md.


## Resultado MAN-UX-EDT-142 — checklist único 8.8
- **Estado:** checklist implementado en M4 sección 20; revisión estática PASS; GitHub Pages y navegador real pendientes.
- **Contenido:** cinco bloques y 27 puntos: pruebas manuales (6), dispositivo/componentes (6), reinstalación de paneles (5), inspección visual (5), herramientas/limpieza (5).
- **Ubicación:** después de «Fotos de Certificación» dentro de «20. Estándares de Calidad y Protocolo de Entrega».
- **Comparación inversa:** al retirar el bloque agregado, M4 coincide exactamente con el respaldo blob cb10dc735cd2bd3e010e082a5e8247b8af39cf01.
- **Revisión estática:** 8 IDs existentes, 0 duplicados, 0 desbalances de etiquetas; se añadieron 5 encabezados y 27 ítems. No se modificaron CSS, JS, imágenes, IDs ni navegación.
- **Commit:** be42bd44d32db158ce4baa97ad37340b2263bcd4.
- **Pendiente:** Pages y prueba de navegador responsive/teclado; mantener tarea abierta hasta registrar resultado.
# Continuación de tareas activas — UX033

## MAN-UX-CONT-089 — verificar densidad de M6/M8/M9/M10
- **Fase:** UX033 — cobertura editorial y trazabilidad de fuentes.
- **Estado:** auditoría comparativa completada (MAN-CP-UX-AUD-143); implementación pendiente de aprobación editorial/técnica.
- **Requisitos iniciales:** cotejar M6, M8, M9 y M10 con sus fuentes y determinar si la brevedad/ausencia de figuras es intencional.
- **Hallazgos derivados:** M6 presenta cobertura parcial de técnicas de desmontaje/reinstalación; M8 omite la mayor parte del diagnóstico documentado en Parte VII; M9 no desarrolla restricciones y factibilidad de vehículos no convencionales; M10 contiene afirmaciones sin respaldo OEM específico localizado.
- **Archivos auditados:** `modulos/modulo6.html` (1–158), `modulos/modulo8.html` (1–89), `modulos/modulo9.html` (1–89), `modulos/modulo10.html` (1–79).
- **Fuentes:** artifact `fuentes-extraidas`, run 46716821513; DOCX Partes II–VII. Referencias: Parte III 1.2–1.6; Parte VI 6.5.6; Parte VII 2, 8.8 y 11.
- **Restricciones:** no añadir pasos de relay/corte, fusibles, Smart Key o HV sin aprobación técnica/OEM; no generalizar afirmaciones por marca.
- **Plan:** `documentos/gestion/Plan_implementacion_UX033.md`.
- **Siguiente:** aprobar alcance editorial/técnico y después implementar por módulos con respaldo y pruebas.


## MAN-SRC-096 — cotejar periféricos y normas generales de instalación de Parte VII
- **Fase:** UX034 — extracción y trazabilidad de fuentes II–VII.
- **Estado:** auditoría comparativa inicial completada; implementación pendiente de revisión técnica/editorial.
- **Fuente:** `Manual Borrador_parte VII.docx`, secciones «Consideraciones de Instalación», «Ubicación del micrófono», «Consideraciones del Servicio», «Parlante», «Otros Periféricos» y sección 7 «Requisitos y normas para la Instalación de GPS y Accesorios».
- **Módulos contrastados:** M2 (pinout/periféricos), M4 (ensamble del arnés), M5 (instalación), M7 (identificación/señales), M9 (casos especiales) y M10 (fabricantes).
- **Hallazgos:** micrófono, privacidad/confidencialidad y ubicación no tienen apartado equivalente en módulos; parlante tiene mención general en M2/M4, pero no documenta cable blanco/azul hacia pines 9/10; buzzer pin 7/café no aparece documentado en módulos consultados; sensor de temperatura tiene frase fuente incompleta y no especifica pinout; sensor de combustible se difiere explícitamente a documentación del sensor/módulo.
- **Normas generales:** la fuente contiene 13 grupos de aceptación (seguridad, identificación, alimentación, tierra, empalmes, tendido, ubicación GPS, antena, accesorios, relés/bloqueos, vehículos no convencionales, pruebas y condición final). No existe un checklist único que agrupe íntegramente estos criterios en los módulos consultados.
- **Riesgos:** no publicar ubicaciones de micrófono sin autorización/privacidad; no confirmar pines/modelos sin documentación OEM; no inventar conexión de temperatura; no crear procedimiento de sensor de combustible. Los criterios sobre relés/bloqueos y circuitos críticos permanecen sujetos a revisión técnica.
- **Decisión:** documentar las brechas y diseñar una propuesta de ubicación editorial, sin modificar HTML ni pinouts en esta fase.
- **Plan:** `documentos/gestion/Plan_implementacion_UX034.md`.


## MAN-SRC-097 — matriz de cobertura de los 13 requisitos generales de instalación
- **Fase:** UX035 — trazabilidad editorial de requisitos y checklist de instalación.
- **Estado:** matriz de cobertura y propuesta editorial completadas; implementación pendiente de aprobación editorial y validaciones técnicas/OEM.
- **Requisitos iniciales:** asignar cada uno de los 13 grupos de la Parte VII, sección 7, a los módulos web actuales; diferenciar cobertura existente, parcial y ausente; definir cómo conservar el checklist 8.8 sin duplicarlo.
- **Fuente principal:** Manual Borrador_parte VII.docx, sección 7, 8.8 «Verificación Post Instalación» y 8.9 «Requisitos de una instalación en norma».
- **Módulos auditados:** M1–M10; estructura revisada mediante encabezados y acordeones actuales.
- **Restricciones:** no crear otro checklist paralelo; no repetir en módulos las casillas del 8.8; no alterar procedimientos de circuitos críticos, relés, periféricos o vehículos especiales sin validación técnica/OEM; conservar documentación y pruebas en el flujo existente.
- **Hallazgos:** cobertura parcial en 11 grupos, insuficiente en instalación GPS y antena; relés/bloqueos presentes con reserva técnica. M4 sección 20 contiene solo tres fotografías de certificación, no el checklist 8.8.
- **Decisión:** 8.8 será el único checklist final, recomendado en M4 sección 20; 8.9 se usa como fuente de criterios y no se duplica como segunda lista.
- **Entregable:** documentos/gestion/Matriz_requisitos_instalacion_UX035.md.
- **Plan:** documentos/gestion/Plan_implementacion_UX035.md.


## MAN-UX-EDT-141 — completar criterios de tendido GPS y registro de instalación
- **Fase:** UX036 — ampliación editorial de requisitos no críticos respaldados por Parte VII.
- **Estado:** auditoría y respaldo completados; implementación pendiente.
- **Alcance:** M4, añadir criterios de tendido/protección del cableado y fijación/ubicación del GPS basados en Parte VII §7, puntos 6 y 7; M3, enumerar datos mínimos de registro basados en Parte VII §8.3.
- **Hallazgos:** M4 ya planifica ubicación para calcular longitud, pero no desarrolla ruta, sujeción, holgura y exposición ambiental; M4 ya aborda terminales de chasis y contacto metálico, por lo que no se duplicará; M3 describe la orden de trabajo, pero no enumera los campos de IMEI, SIM, funciones instaladas y observaciones.
- **Respaldos previos:** modulo3.html blob SHA 96196b4985c0036f831562b8489dd6993e2b1477; modulo4.html blob SHA d4e5876d1f2097e914269c9d26768298b7fd3f36 (commit base 562809f8ce38682efa168a821d0979414c6b4412).
- **Restricciones:** usar solo criterios textuales de la fuente; no añadir valores, pinouts, procedimientos de corte, ubicación de micrófono ni instrucciones OEM; no modificar imágenes, CSS, JS, IDs o navegación.
- **Plan:** documentos/gestion/Plan_implementacion_UX036.md.


## Resultado MAN-UX-EDT-141 — implementación M3/M4
- **Estado:** implementación completada; revisión estática favorable; Pages y navegador real pendientes.
- **M4:** se añadieron «Distribución, tendido y protección del cableado» y «Ubicación y fijación de la unidad GPS» dentro de «Ensamble del Arnés Eléctrico», conforme a Parte VII §7.6–7.7.
- **M3:** se añadieron los campos de IMEI, SIM, funciones instaladas, observaciones y condiciones particulares para futuras intervenciones, conforme a Parte VII §8.3.
- **Comparación inversa:** al retirar únicamente los bloques añadidos, M3 y M4 coinciden exactamente con los respaldos. M3 original blob 96196b4985c0036f831562b8489dd6993e2b1477; M4 original blob d4e5876d1f2097e914269c9d26768298b7fd3f36.
- **Revisión estática:** cero IDs duplicados (M3: 15; M4: 8), cero desbalances de etiquetas; no se modificaron IDs existentes, CSS, JS, imágenes ni navegación.
- **Commit de implementación:** bc394856634b3378a86ce170c02f17e98fc5a1a3.
- **Pendiente:** build Pages del commit restaurado/actualizado y prueba real responsive/teclado. No cerrar la tarea hasta registrar esas verificaciones.


## MAN-UX-EDT-142 — incorporar checklist único de verificación post instalación
- **Fase:** UX037 — checklist de aceptación y entrega.
- **Estado:** auditoría y respaldo completados; implementación pendiente.
- **Alcance:** ampliar una sola vez M4 sección 20 «Estándares de Calidad y Protocolo de Entrega» con el checklist fuente de Parte VII §8.8, conservando sus cinco bloques.
- **Hallazgo:** M4 sección 20 contiene tres fotografías de certificación y no incluye un checklist; no se encontró otra copia completa en los módulos.
- **Respaldo:** modulo4.html blob SHA cb10dc735cd2bd3e010e082a5e8247b8af39cf01, commit base c27be2dcf99386a7b709f9122b955d5e83c129ed.
- **Restricciones:** no repetir las casillas en M3/M6/M8 ni añadir métodos de prueba nuevos; conservar el contenido didáctico en sus módulos y usar solo los puntos de 8.8. El bloque de herramientas/limpieza será resumen de control, no reemplazo del desarrollo de M6.
- **Plan:** documentos/gestion/Plan_implementacion_UX037.md.


## Resultado MAN-UX-EDT-142 — checklist único 8.8
- **Estado:** checklist implementado en M4 sección 20; revisión estática PASS; GitHub Pages build/deploy exitoso (run 46740883106); prueba real de navegador responsive/teclado pendiente.
- **Contenido:** cinco bloques y 27 puntos: pruebas manuales (6), dispositivo/componentes (6), reinstalación de paneles (5), inspección visual (5), herramientas/limpieza (5).
- **Ubicación:** después de «Fotos de Certificación» dentro de «20. Estándares de Calidad y Protocolo de Entrega».
- **Comparación inversa:** al retirar el bloque agregado, M4 coincide exactamente con el respaldo blob cb10dc735cd2bd3e010e082a5e8247b8af39cf01.
- **Revisión estática:** 8 IDs existentes, 0 duplicados, 0 desbalances de etiquetas; se añadieron 5 encabezados y 27 ítems. No se modificaron CSS, JS, imágenes, IDs ni navegación.
- **Commit:** be42bd44d32db158ce4baa97ad37340b2263bcd4.
- **Pendiente:** Pages y prueba de navegador responsive/teclado; mantener tarea abierta hasta registrar resultado.
