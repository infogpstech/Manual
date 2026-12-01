# Tareas activas — continuación 3

Continúa Tareas_activas.md y Tareas_activas_2.md. Se crea esta continuación porque Tareas_activas_2.md se encuentra en 9,905 caracteres y los siguientes registros excederían el límite de 10,000 caracteres. No sustituye registros anteriores.

## MAN-GOV-001 — coherencia de normas, README y tareas
- **Estado:** revisión documental realizada.
- **Normas:** leídos completamente NORMAS_DESARROLLO.md, Normas_repositorio.md y README.txt.
- **Regla aplicada:** no modificar HTML/CSS/JS ni fuentes mientras la auditoría siga abierta. Solo se actualizan documentos de gestión y evidencia.
- **Rutas:** Normas_repositorio.md referencia documentacion/; el repositorio utiliza documentos/gestion/. Registrar para normalización futura; no modificar normas ahora.
- **Checkpoint:** había 31 registros; MAN-CP-SRC2-005 fue archivado íntegro en checkpoint_historico.md y checkpoint.md mantiene 30 registros.
- **README:** todas las casillas de las 18 secciones están marcadas [x], pero el cotejo demuestra brechas. En especial, M5 no desarrolla multímetro ni kit logístico; M8 tiene solo dos filas; desinstalación/reactivación no tienen flujo completo; no hay pruebas responsive reales documentadas. Las casillas no acreditan aceptación.
- **Investigación externa:** no hay herramienta de búsqueda web disponible en esta sesión; no inventar fuentes. Las validaciones OEM requieren fichas oficiales o aprobación técnica.
- **Acciones:** revisar cada checkbox del README contra contenido real y evidencia de prueba; mantener una lista de discrepancias; solo corregir README después de cerrar la auditoría.

## MAN-SRC-011-H — auditoría de Partes I–VI
- **Estado:** en curso; Partes I–II iniciadas, Parte VII revisada extensamente.
- **Siguiente bloque:** Parte II–III: recepción del vehículo, OT/formularios, inspección interior/exterior, procedimiento de encendido, testigos, funcionalidad y comunicación con cliente.
- **Alcance:** revisar cada párrafo, encabezado, tabla, formulario, imagen, pie y numeración; contrastar con M3 y M5; registrar página PDF y línea DOCX cuando estén disponibles.
- **Bloqueos técnicos:** desconexión de batería, identificación de señales, relay/bloqueo, circuito de combustible/ignición, CAN/SRS/HV y procedimientos de medición requieren validación OEM; no ejecutar cambios basados en inferencia.
- **Pruebas visuales:** navegador real móvil/escritorio y consola de errores siguen pendientes; no afirmar validación visual.



### MAN-SRC-011-I — recepción, formularios e inspección (avance)
- **Estado:** cotejadas Parte II líneas 133–168 y Parte III líneas 1–86 con M3; páginas PDF 30, 32 y 37 localizadas.
- **Brechas:** M3 no contiene número de contacto, formulario ControlCar ni higiene/limpieza; numeración del procedimiento difiere de la fuente; falta selector P para automática y modo READY híbrido/EV; el término «tacómetro» está usado como voltímetro; el brillo del probador se presenta como orientación de voltaje.
- **Seguridad:** no universalizar mantener batería conectada; prevalece procedimiento OEM para SRS/HV. No identificar coaxial/fibra/SRS por color o tacto.
- **Imágenes:** M3 tiene 22 imágenes y dos sin alt; imagen21 es un conjunto de dos relés con ratings distintos, imagen22 un diagrama coaxial/fibra. Inspección visual inicial hecha; validación técnica y relación con fuente pendientes.
- **Siguiente:** inspeccionar los medios restantes de Partes II–III y continuar con el cotejo de preinstalación/arnés/relay en Partes III–VI.


### MAN-SRC-011-J — desmontaje, arnés y relé (avance)
- **Estado:** cotejadas Parte III líneas 87–169 contra M4, M6 y M7.
- **Brechas:** M6 no cubre todas las precauciones de desmontaje; M4 cubre parcialmente arnés/tendido; M7 mantiene contradicciones de relé.
- **Riesgos críticos:** pin 85 definido como masa y luego puenteado a pin 30; L200 2025 indica «no puente 30–86» pero la configuración previa usa 30–85; corte puede apagar vehículo si está encendido; ubicaciones por zona no son universales; calibres 16/22 y color café requieren validación por corriente/modelo.
- **Pendientes:** inspeccionar diagramas de relé y las imágenes del arnés; validar polaridad de bobina y diodo/resistencia del relé, esquema L200 2025 y norma de calibres; no cambiar M4/M6/M7 hasta aprobación técnica.


### MAN-SRC-011-K — corte, relés, motocicletas y periféricos (avance)
- **Estado:** leídas Partes IV–VI; cotejo inicial contra M4/M7/M9/M10 realizado.
- **Riesgos críticos:** prueba de corte con motor en marcha; corte de bomba/ignición/Push Start/BCM/CDI; prueba sobre CDI en marcha; simulación de pestillo con desarmador; fusible fijo de 10A o superior; punta de probador entre filamentos; contradicciones de pin 85/86.
- **Hallazgos adicionales:** antena GNSS no mejora cobertura celular 2G; lista de vehículos no aptos requiere año/versión/fuente; M7 no cubre todas las alternativas de Partes IV–VI.
- **Estado de publicación:** procedimientos de bloqueo/corte quedan bloqueados hasta validación OEM, política de seguridad y aprobación técnica.
- **Siguiente:** inspeccionar diagramas e imágenes de Partes IV–VI y continuar cotejo visual de 33 imágenes de Parte II y 36+ de Parte III; luego completar matriz de cobertura de Partes I–VI.


### MAN-SRC-011-L — Parte III: recepción y preinstalación (avance)
- **Estado:** cotejadas todas las páginas 21–37 del recorte PDF contra M3; revisión de estructura HTML y 22 imágenes.
- **Omisiones confirmadas:** VIN en identidad; advertencia de batería y explicación serie/paralelo; higiene y limpieza final. Pendiente confirmar cobertura de pertenencias, funciones, polarizado y kit.
- **Discrepancias:** fuente contradice Smart Key (una pulsación en texto, dos en ilustración); M3 omite Smart Key; flujo M3 mezcla recepción con cableado, soldadura y comandos; relé/pulsador aparecen como universales sin respaldo.
- **Accesibilidad:** imágenes exterior _21.png y _22.png sin alt; inspeccionar visualmente antes de describir.
- **Riesgo técnico:** el brillo del probador no mide 12/24 V; no presentar como método cuantitativo.
- **Sin cambios:** M3 no modificado.
- **Siguiente:** cotejar visualmente imágenes de Parte III y el formulario, revisar uno a uno los 11 grupos de funciones de p. 29, y luego completar Parte II (herramientas) con todas sus figuras.

### MAN-GOV-002 — Cotejo del manual como obra unificada
- **Aclaración confirmada por el usuario:** los archivos fuente fragmentados en Partes I–VII se dividieron por facilidad de carga; no representan necesariamente módulos ni capítulos.
- Auditar los fragmentos como una fuente continua, reconstruyendo la secuencia mediante contenido, páginas, títulos, figuras y referencias.
- No derivar la estructura o numeración de módulos web del nombre/número de cada archivo fuente.
- Mapear cada contenido al módulo que le corresponda temáticamente, registrar cruces entre fragmentos y detectar duplicaciones/omisiones a nivel del manual completo.


### MAN-SRC-011-M — continuación de cotejo M3
- Revisar estructuras semánticas, funciones de inspección, registro de evidencias, voltaje, identificación y orden global. No modificar M3 hasta completar cotejo y validar cuestiones técnicas/OEM.
- Prioridad siguiente: imágenes fuente y correspondencia de M3 con Parte III, después cubrir fragmentos restantes y cerrar matriz de cobertura global.


### MAN-SRC-011-N — M3, exterior y comunicación
- Se completó la lectura del tramo final de M3: inspección exterior, comunicación, firma y comienzo de instalación. Registrar imágenes sin alt y problemas de secuencia/semántica.
- Continuar auditoría de fuentes y módulos, cobertura y calidad visual, sin modificar contenido técnico hasta validar el origen.


### MAN-UX-AUD-014 — siguiente fase
- Revisar consistencia estructural de diez módulos y enlaces/recursos, verificar conteos visuales, cotejar cobertura con fuente continua y definir correcciones editoriales seguras. No inferir aceptación de pruebas no realizadas.


### MAN-UX-AUD-015 — navegación de retorno
- Corregir en fase de código los enlaces `#intro_manual_borrador_i` por destino comprobado, realizar test de navegación por página, hash, TOC y móvil; sin asumir que el test está aprobado antes de ejecutarlo.


### MAN-UX-AUD-016 — responsive
- Inspeccionar tablas y títulos largos, layout de figuras y panel en navegador real, revisar reduced motion en JavaScript y efectuar contraste/accessibility test. No dar aceptación por inspección CSS solamente.


## Continuación — Tareas_activas_4.md
Se abre la cuarta continuación para mantener este archivo por debajo de 10,000 caracteres. Continúa los archivos de tareas anteriores y registra MAN-UX-AUD-014–016 y próximos pasos en `Tareas_activas_4.md`.
