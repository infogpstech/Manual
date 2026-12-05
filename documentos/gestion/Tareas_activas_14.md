# Tareas activas — continuación 14

## MAN-UX115 — Revisión humana Word→HTML (continuación)
- Estado: CLASIFICACIÓN HUMANA Y QA AUTOMATIZADO COMPLETADOS; VALIDACIÓN BETA PENDIENTE.
- Rama: `redesign/manual-ux-2026-11-30`.
- HEAD de referencia: `3346983a6d0433f1c05d8eb3bbc7dcee03034521`.
- Evidencia: workflow `47031072302`, artefacto `15683977547`, TSV de 1,649 bloques.
- Objetivo: completar la clasificación humana de los candidatos de Partes VI/VII sin importar automáticamente coincidencias heurísticas.

### Requisitos y decisiones acumuladas
- Cumplir `NORMAS_DESARROLLO.md` y `Normas_repositorio.md`; preservar los procesos del manual por encima de explicaciones.
- No añadir términos/obligaciones legales no solicitados.
- Micrófono: coordinación exclusivamente con el titular/contratante indicado; no comunicar el servicio a terceros ajenos al contrato.
- Batería: respetar la recomendación de no desconectarla; no indicar que el técnico conduzca para apagar testigos. El ejemplo Honda no se generaliza.
- No incorporar pinouts, colores, compatibilidades, métodos de corte ni procedimientos específicos sin ficha OEM exacta y validación.

### Avance de esta continuación (2026-12-03)
- Parte VI, bloques 21–44: métodos de corte y restricciones por modelo BLOQUEADOS sin documentación OEM.
- Parte VI, bloques 45–52: solapamiento con M4; no duplicar recomendaciones de empalme.
- Parte VI, bloques 54–101: alimentación/ignición con cobertura general en M4; puntos, calibres y comportamientos por variante requieren evidencia.
- Parte VI, bloques 67 y 107–109: manipulación genérica de sensores/pestillos BLOQUEADA.
- Parte VI, bloques 102–129: señales de apertura de seguros BLOQUEADAS sin diagrama/procedimiento OEM exacto.
- Parte VI, bloques 130–134: afirmaciones de antenas GV310LAU/GV300W pendientes de fichas oficiales.
- Parte VII, bloques 21–56: pinouts de parlante, buzzer y sensores BLOQUEADOS hasta validar equipo/periférico exacto.
- Parte VII, bloques 57–366: revisión completada; omisiones seguras de alimentación/periféricos implementadas; demás requisitos cubiertos o bloqueados.
- Parte VII, bloques 368–486: cotejo completado con M6; omisiones seguras implementadas en 6.6.
- Parte VII, bloques 487–660: cotejo completado con M5/M7/M8; omisiones seguras implementadas en M8; MAN-UX-SAFETY-011 permanece bloqueada.
- Al inicio de esta continuación no se había modificado HTML productivo; las implementaciones posteriores quedan registradas abajo.

### Próximos pasos
1. Cotejo de Parte VII 368–660: COMPLETADO.
2. Revisión de Parte VII 57–366: COMPLETADA.
3. Clasificación restante de Partes VI/VII: COMPLETADA.
4. Implementaciones seguras, respaldos, Code Review y QA: COMPLETADOS.
5. Pendiente externo: validación Beta con usuarios cuando exista lista/protocolo; mantener bloqueos OEM/P0.


### Implementación atómica MAN-UX115-M6-POSTCHECK-01
- Estado: IMPLEMENTACIÓN INICIADA.
- Archivo: `modulos/modulo6.html`, sección 6.6.
- Respaldo previo (blob SHA): `2e0fcb424be91cb8ed4b38c5224a1ad2a3bb02b3`.
- Alcance: aclarar qué funciones se verifican tras restaurar conexiones, únicamente cuando hayan sido afectadas por la instalación retirada.
- No cambiar el procedimiento de retiro/restauración ni incluir pruebas eléctricas genéricas, desconexión de batería o conducción del vehículo.
- Validación exigida: diff contra blob de respaldo, revisión HTML/sintaxis, comprobar que los cambios quedan dentro de la sección 6.6 y Code Review.

### Resultado de implementación MAN-UX115-M6-POSTCHECK-01
- Commit: `0879c8a3c19cb8ac373193345faf5a4a3e422479`.
- Cambio realizado en M6 sección 6.6: comprobación condicional de ignición/arranque, seguros y accesorios realmente intervenidos, sin prueba de corte, desconexión de batería ni conducción.
- Diff de commits: solo un archivo productivo, `modulos/modulo6.html`, con +1 línea; el resto son registros de gestión.
- Code Review manual: sin hallazgos blocking; HTML estructuralmente balanceado.
- QA Actions run `47093600136`: EN CURSO; responsive, navegación/teclado y axe-core pendientes.
- Estado de tarea: IMPLEMENTACIÓN REALIZADA; VALIDACIÓN AUTOMATIZADA PENDIENTE. No cerrar.


### Resultado QA MAN-UX115-M6-POSTCHECK-01
- Run GitHub Actions `47093600136`: SUCCESS.
- `chromium-responsive`: SUCCESS.
- `Chromium · navegación y teclado`: SUCCESS.
- `Chromium · axe-core WCAG`: SUCCESS.
- El cambio M6 6.6 queda implementado y probado automáticamente. No cerrar MAN-UX115: continúa la revisión de paridad documental.
- Revisión adicional Parte VII bloques 135–366: cobertura en M4/M5/M6 confirmada para tendido/protección del arnés, reinstalación, limpieza y checklist; pruebas incandescentes, colores/pines y pruebas de bloqueo quedan fuera sin validación OEM exacta.


## MAN-UX115-M4-MONITORING-01 — coordinación de pruebas de instalación con monitoreo
- Estado: IMPLEMENTACIÓN PENDIENTE (auditoría y diseño completados).
- Prioridad: dentro de MAN-UX115; depende de la revisión contextual de Parte VII, bloques 203–227.
- Requisito: documentar el flujo entre pruebas manuales, envío de la Orden de Trabajo/evidencias, recepción por monitoreo, coordinación de pruebas y cierre.
- Requisitos iniciales: incluir tipo de trabajo, servicio, funciones instaladas, ubicación y observaciones relevantes; adjuntar las evidencias requeridas mediante canal autorizado.
- Requisitos derivados de auditoría: M3 ya registra IMEI/SIM/funciones y evidencia de recepción; M4 ya tiene evidencia fotográfica y pruebas manuales. Añadir solo la coordinación y confirmación remota que falta, sin duplicar ni contradecir esos procedimientos.
- Límites: no imponer WhatsApp/Telegram como canal; no añadir pinouts ni comandos; pruebas de bloqueo/apagado remoto solo bajo procedimiento autorizado y validado para el vehículo; no improvisar cortes ni pruebas con el vehículo en movimiento; no recomendar desconexión de batería.
- Respaldo M4: `ff493182d81487365f6f6826bff366ae4ea37e48`.
- Siguiente: implementar subsección 4.4.6, comparar con respaldo, Code Review y ejecutar QA Chromium.


### Resultado de implementación MAN-UX115-M4-MONITORING-01
- Estado: IMPLEMENTACIÓN REALIZADA; VALIDACIÓN AUTOMATIZADA PENDIENTE.
- Archivo: modulos/modulo4.html, sección 4.4.6.
- Se incorporó el flujo de envío de documentación/evidencias por canal autorizado, confirmación de recepción, coordinación con monitoreo, pruebas de funciones instaladas y registro de incidencias.
- No se duplicaron las pruebas manuales 4.4.1 ni los datos ya registrados en M3. No se impusieron aplicaciones de mensajería ni se añadieron instrucciones de micrófono, pinouts o comandos específicos.
- Revisión estática y comparación contra respaldo: PASS preliminar; QA Chromium/axe pendiente.
- Próximo: ejecutar workflow completo, revisar capturas y corregir cualquier regresión confirmada.


### Cierre MAN-UX115-M4-MONITORING-01 — 2026-12-03
- Estado: COMPLETADA.
- Commit de implementación: ab23ecb963c200378f8d7c63675ff18cd43097ed.
- QA run 47096601308 SUCCESS: responsive 63/63; navegación/teclado 105/105; axe-core 22 escaneos, 0 violaciones; M4 sin incomplete en 390/1366.
- Pages build/deploy run 47096599254 SUCCESS.
- Capturas M4 móvil y escritorio inspeccionadas sin overflow observado.
- Limitación global: axe conserva REVIEW por iframe YouTube cross-origin en M7 y un incomplete M10 móvil; lector de pantalla y pruebas Beta real no ejecutados. No declarar WCAG integral ni Beta.
- MAN-UX115 continúa abierta. Siguiente: completar cotejo de Parte VII 57–134 y continuar revisión de Partes VI/VII pendientes.


## MAN-UX115-POWER-PERIPH-01 — criterios de alimentación y periféricos
- Estado: IMPLEMENTACIÓN PENDIENTE (auditoría completada).
- Archivos: modulos/modulo2.html y modulos/modulo4.html.
- Brechas confirmadas: ausencia de información general sobre buzzer y sensores de temperatura/nivel de combustible en M2; ausencia de criterio explícito para evitar fuentes de alimentación tomadas de sensores/circuitos críticos y verificar capacidad del circuito en M4.
- Contenido permitido: descripción funcional y límites de compatibilidad/configuración; selección de fuente según documentación técnica del equipo y vehículo.
- Contenido bloqueado: pinouts, colores, salida programable, compatibilidad de modelos, calibraciones o secuencias de conexión sin ficha OEM exacta. No importar reglas de ocultamiento/confidencialidad del micrófono de Parte VII 6–16.
- Respaldos M2/M4: d1c61890d32d340c7894edc1d0590d63b52617bb / 05f9b280b73493a714e48b52605eabcffcd28623.
- Próximo: implementar 2.3.5–2.3.6 y criterio de alimentación en M4 4.1; Code Review y QA.


### Resultado de implementación MAN-UX115-POWER-PERIPH-01
- Estado: IMPLEMENTACIÓN REALIZADA; VALIDACIÓN AUTOMATIZADA PENDIENTE.
- M2: nuevas secciones 2.3.5 Buzzer y 2.3.6 Sensores de temperatura/nivel de combustible, sin pines, colores ni compatibilidad no verificada.
- M4: nuevo criterio de selección de fuente en 4.1, con exclusión de líneas de sensores/circuitos críticos y verificación de capacidad según documentación técnica.
- Code Review estático preliminar: PASS; cambio limitado al alcance, sin modificar proceso de batería.
- QA Chromium/axe/Pages pendiente.


### Cierre MAN-UX115-POWER-PERIPH-01 — 2026-12-03
- Estado: COMPLETADA.
- Commit: 3e17ddf9b3a6d87f6b2cb7020f5852314325eb40.
- QA run 47097659924 SUCCESS: responsive 63/63; navegación/teclado 105/105; axe 22 escaneos, 0 violaciones; M2/M4 sin incomplete. Pages run 47097657166 SUCCESS.
- Limitación global: axe conserva REVIEW por iframe M7 y un incomplete M10 móvil; lector de pantalla y Beta real no ejecutados.

## MAN-UX115-M6-RESTORE-FINISH-01 — cierre de restauración en desinstalación
- Estado: IMPLEMENTACIÓN PENDIENTE (auditoría completada).
- Archivo: modulos/modulo6.html, sección 6.6.
- Brechas: retirar solo fijaciones exclusivas del GPS que no sean parte de aislamiento/protección original; asegurar conductores originales y evitar cables expuestos, sueltos o innecesarios; confirmar con monitoreo el retiro del servicio cuando el proceso lo requiera.
- Límites: no describir restauración genérica de cortes/relés; no seguir cables del botón de pánico como método universal; no añadir reglas de un mes/REC ni métodos de corte. No desconectar batería ni conducir para probar.
- Respaldo M6: 124812e0d48df4da139b7601f4c1dd6f2dc6b7a1.
- Siguiente: implementar la precisión de 6.6, comparar con respaldo, Code Review y QA.


### Resultado de implementación MAN-UX115-M6-RESTORE-FINISH-01
- Estado: IMPLEMENTACIÓN REALIZADA; VALIDACIÓN AUTOMATIZADA PENDIENTE.
- Archivo: modulos/modulo6.html, sección 6.6.
- Se añadieron los criterios de fijación/aislamiento/cableado y confirmación condicional con monitoreo.
- Code Review estático preliminar PASS; QA pendiente.


### Cierre MAN-UX115-M6-RESTORE-FINISH-01 — 2026-12-03
- Estado: COMPLETADA.
- Commit: 4e7400fbfc4a29002284a75be04ca069a193605b.
- QA run 47098438059 SUCCESS: responsive 63/63; navegación 105/105; axe 22 escaneos/0 violaciones; M6 sin incomplete. Pages 47098435074 SUCCESS.
- Captura móvil M6 inspeccionada sin overflow.

## MAN-UX115-M8-POWER-01 — diagnóstico de posible pérdida de alimentación
- Estado: IMPLEMENTACIÓN PENDIENTE (auditoría completada).
- Archivo: modulos/modulo8.html, sección 8.2.1.
- Omisión: M8 contempla daño físico, GNSS y soporte, pero no menciona la interrupción de alimentación como causa posible de ausencia de ubicación.
- Añadir solo la causa general y la derivación de cualquier revisión eléctrica a personal autorizado/procedimiento aprobado. No incluir reconexión, puentes ni intervención durante triage.
- Bloqueos: reubicación oculta, REC/modelos, fusibles/relés, pines, pruebas de corte, desconectar GPS para arrancar y colores de señal. MAN-UX-SAFETY-011 P0 sigue bloqueada.
- Próximo: respaldar M8, implementar, revisar diff/Code Review y QA.


### Resultado de implementación MAN-UX115-M8-POWER-01
- Estado: IMPLEMENTACIÓN REALIZADA; VALIDACIÓN AUTOMATIZADA PENDIENTE.
- Archivo: modulos/modulo8.html, sección 8.2.1.
- Se añadió interrupción de alimentación como causa posible y derivación segura de la comprobación eléctrica, sin manipulación de conductores durante el triage.
- Code Review estático preliminar PASS; QA pendiente.


### Cierre MAN-UX115-M8-POWER-01 — 2026-12-03
- Estado: COMPLETADA.
- Commit: 81ee45ff502419ccc6c3aebcd7aa8d171e801404.
- QA run 47099228637 SUCCESS: responsive 63/63; navegación 105/105; axe 22 escaneos/0 violaciones; M8 sin incomplete. Pages 47099227142 SUCCESS.
- Captura móvil M8 inspeccionada sin overflow.

## MAN-UX115-M8-BATTERY-CAUSES-01 — causas alternativas de descarga de batería
- Estado: IMPLEMENTACIÓN PENDIENTE (auditoría completada).
- Archivo: modulos/modulo8.html, sección 8.3.
- Brecha: M8 solicita evaluación técnica de descarga, pero no resume causas alternativas comunes descritas en Parte VII 881–893.
- Añadir solo un párrafo explicativo de causas posibles y no atribución automática al GPS.
- Bloqueos: valores de mA/voltaje, alternador, pinza amperimétrica, multímetro, comparación GPS conectado/desconectado, aislamiento temporal y desconexión de batería. No importar pruebas de bloque 894.
- Próximo: respaldar M8, implementar, revisar diff/Code Review y QA.


### Cierre MAN-UX115-M8-BATTERY-CAUSES-01 — 2026-12-03
- Estado: COMPLETADA.
- Commit de implementación: cc07c1cffa99626feba71e2dae1728f53d580516.
- QA run 47099955964 SUCCESS: responsive 63/63; navegación/teclado 105/105; axe 22 escaneos/0 violaciones; M8 sin incomplete en 390/1366.
- Pages build/deploy run 47099954584 SUCCESS.
- Captura móvil M8 inspeccionada; sin overflow.
- No se añadieron valores, métodos de medición ni intervención eléctrica.


## Estado final de MAN-UX115 — 2026-12-03
- Clasificación humana Parte VI 1–142: COMPLETADA.
- Clasificación humana Parte VII 1–924: COMPLETADA.
- Implementaciones seguras realizadas y probadas: M4 4.4.6; M2 2.3.5–2.3.6; M4 4.1; M6 6.6; M8 8.2.1 y 8.3.
- QA de las cinco implementaciones: responsive 63/63 PASS; navegación/teclado 105/105 PASS; axe-core 22 escaneos con 0 violaciones; Pages SUCCESS. Módulos modificados sin incomplete en 390/1366.
- axe global continúa REVIEW por iframe cross-origin M7 y un incomplete M10 móvil; lector de pantalla no ejecutado.
- Beta manual: PENDIENTE. No se localizó lista de pruebas Beta ni se ejecutaron pruebas con usuarios.
- Bloqueos: MAN-UX-SAFETY-011 P0, pinouts/compatibilidades sin fichas OEM, procedimientos de relés/fusibles/corte y mediciones eléctricas universales.
- Estado: clasificación e implementación segura COMPLETADAS; queda validación Beta externa y resolución de bloqueos con documentación/autoridad correspondiente.
- Rama de trabajo: redesign/manual-ux-2026-11-30. main no modificada.
