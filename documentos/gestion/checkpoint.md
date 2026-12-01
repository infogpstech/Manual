### MAN-CP-SRC2-009 — módulos 6 y 7 auditados estáticamente — 2026-11-30
- Módulo 6: HTML revisado completo; tres subsecciones sin imágenes/tablas. Falta cotejo textual final con Parte VII; advertencias SRS/airbag/alta tensión y procedimiento no forzado deben reforzarse.
- Módulo 7: HTML revisado completo. Contradicción de pin 85/86 confirmada; riesgo por método de corte de cable para identificar ignición; validación OEM necesaria para L200 2025, relés, inmovilización, BCM y motocicletas. Sin cambios al contenido por seguridad crítica.
- UX: módulo 6 tiene acordeón dentro de section.text-block y panel sin ID; probar TOC/hash en navegador. La prueba móvil real sigue sin ejecutarse.
- Próximo: cotejar módulos 8–10 con fuente; seguir trazabilidad de Partes VI–VII y realizar auditoría de navegación móvil en navegador cuando se disponga de entorno de prueba.
### MAN-CP-SRC2-010 — módulos 8–10 revisados y mapa preliminar 6–10
- M8: una tabla con dos fallas/acciones generales; diagnóstico insuficiente para distinguir GNSS, red celular, SIM, APN, servidor, alimentación y plataforma.
- M9: advertencia de alto voltaje y mención breve de parabrisas térmico; no contiene procedimiento HV, casos Start-Stop ni desarrollo de interferencias. Se mantiene sin cambios por seguridad.
- M10: tres notas genéricas VAG, Toyota/Lexus y BMW/Mini; sin modelo/año ni fuente OEM. Las afirmaciones sobre sleep, batería auxiliar y 15–20 minutos requieren validación específica.
- Mapa preliminar: M6 cobertura parcial probable; M7 contradicciones/seguridad prioritaria; M8 diagnóstico muy escaso; M9 casos especiales insuficientes; M10 particularidades OEM genéricas. No declarar omisiones definitivas hasta completar cotejo de fuente.
- UX: M8=1, M9=2, M10=3 acordeones; M8 tiene tabla de dos columnas. Prueba visual real en móvil sigue pendiente.
- Próximo: completar matriz de trazabilidad contra Partes II–VII, anexos, figuras y tablas; continuar validación de navegación y preparar auditoría de cobertura global.
### MAN-CP-SRC2-011 — trazabilidad Parte VII y brechas confirmadas
- Se revisó la extracción completa de Parte VII (secciones VII, VIII, IX y X) y se contrastó con los módulos 4–10.
- Brechas confirmadas: no hay módulo web equivalente completo para VIII Desinstalación ni IX Reactivación; módulo 8 no contiene el diagnóstico detallado de X (solo dos fallas/acciones frente a diagnóstico de dispositivo, instalación, cliente, batería/consumo, alternador, mediciones, tablas e imágenes); las pruebas posteriores 8.1–8.9 no están reproducidas como bloque de aceptación.
- M6 cubre parcialmente VII.1; M7 parcialmente VII.2.6–2.9; M9 parcialmente VII.7.11; M4 no sustituye la sección de pruebas y aceptación.
- Acción siguiente: construir matriz requisito por requisito con estado, destino web y evidencia; planificar recuperación de VIII, IX, X, incluyendo las 23 imágenes/tablas del bloque de diagnóstico.
### MAN-CP-SRC3-001 — matriz de trazabilidad de Parte VII creada
- Creado `documentos/gestion/Matriz_trazabilidad_fuentes_web.md` con filas para VII.7, VII.8.1–8.9, VIII.1.1–1.11, IX y X.
- Se clasifican como ausentes en módulos 1–10 revisados los procedimientos completos de desinstalación y reactivación; diagnóstico X tiene brecha amplia; checklist de pruebas posteriores 8.1–8.9 no está integrado.
- La matriz se marca inicial, no final: faltan Partes I–VI, páginas/figuras exactas y comprobación de recursos externos.
### MAN-CP-SRC3-002 — matriz de Partes I–VI incorporada
- Matriz extendida a Partes I–VI, además del bloque Parte VII previo. Incluye requisitos fuente y destinos web localizados, estado parcial/ausente/validación y acciones pendientes.
- Se registra que la fuente presenta errores de numeración y referencias; no se normalizará por inferencia.
- Próximo: cotejar cada fila con texto, figuras, tablas y formularios originales; validar especialmente señales/cortes y seguridad; revisar recursos visuales y completar el mapa antes de proponer reorganización.

### MAN-CP-UX-012-005 — mejoras de accesibilidad del panel móvil
- Se respaldaron navigation.js y style.css antes de editar.
- navigation.js: aria-hidden, foco inicial, ciclo Tab/Shift+Tab, Escape con retorno de foco, aviso cuando falla la carga de módulos.
- style.css: bloqueo de scroll de fondo en móvil mientras el panel está abierto.
- Inspección estática de breakpoints y capas; prueba visual/táctil en navegador todavía no ejecutada.
### MAN-CP-SRC2-012 — ampliación de revisión del módulo 3
- Hallazgos: falta paso explícito de asegurar área; numeración 4→6; campo de dispositivo GPS aislado; estructura HTML inválida en flujo inicial; imágenes 21/22 sin alt; métodos de estimación de voltaje poco fiables; falta diferenciación de vehículos con freno electrónico, híbridos/EV.
- No se modificó el módulo 3; pendiente cotejo exacto con formularios y figuras fuente.

### MAN-CP-UX-012-006 — protección de scroll táctil interno
- Revisión de riesgo del cambio móvil detectó que `touch-action:none` en body podía impedir el desplazamiento interno del panel. Se retiró y se mantuvo solo `overflow:hidden` para el fondo. Respaldo: documentos/gestion/respaldo_MAN-UX-012-20261130/style_antes_ajuste_touch_scroll.css.
- Pendiente comprobar scroll táctil interno y fondo en dispositivo/navegador real.

### MAN-CP-SRC2-013 — corrección semántica inicial del módulo 3
- Se corrigió HTML inválido que contenía h3 y div dentro de p en el bloque introductorio; se separaron elementos de bloque sin alterar el sentido del texto. Respaldo: documentos/gestion/respaldo_MAN-SRC2-20261130/modulo3_antes_correccion_semantica.html.
- Continúa pendiente revisar imágenes 21/22, formularios, secuencia/numeración y criterios de seguridad/voltaje. No se cierra el módulo.

### MAN-CP-UX-012-007 — estado ARIA responsive del panel
- Se detectó que aria-hidden=true al inicializar ocultaba semánticamente el panel también en escritorio, donde permanece visible. Se corrigió según breakpoint y se añadió limpieza del estado móvil al cambiar a escritorio. Respaldo: documentos/gestion/respaldo_MAN-UX-012-20261130/navigation_antes_aria_desktop.js.
- Pruebas reales con lector de pantalla y cambio de orientación siguen pendientes.

### MAN-CP-SRC4-001 — corrección editorial puntual del módulo 5
- **Fecha:** 2026-11-30
- **Rama:** redesign/manual-ux-2026-11-30
- **Tarea:** MAN-SRC-004 / MAN-UX-001
- **Estado:** aplicadas cinco correcciones ortográficas/gramaticales evidentes en módulo 5; no se modificaron recomendaciones eléctricas ni contenido de seguridad.
- **Archivos:** `modulos/modulo5.html`; respaldo exacto `documentos/gestion/respaldo_MAN-SRC2-20261130/modulo5_antes_correccion_editorial.html`; auditoría, tareas y changelog actualizados.
- **Pruebas:** coincidencia de los cinco textos objetivo antes de la edición; respaldo creado antes de modificar; cambios limitados a esos fragmentos.
- **Pendientes:** cotejar numeración 6/8/9/8.1 con fuente maestra; resolver encabezados sin desarrollo; revisar estructura semántica y contenido técnico contra fuente; prueba visual real pendiente.
- **Siguiente:** continuar auditoría detallada del módulo 5 y seguir con el cotejo de contenido/figuras sin completar huecos por inferencia.

### MAN-CP-SRC5-001 — auditoría estructural del módulo 4
- **Fecha:** 2026-11-30
- **Rama:** redesign/manual-ux-2026-11-30
- **Tarea:** MAN-SRC-005 / MAN-UX-005
- **Estado:** revisión estática de encabezados e imágenes completada; no se modificó el HTML del módulo.
- **Hallazgos:** cuatro apartados con numeración 10/12/13/20; cinco de 16 imágenes sin alt: m2_empalmes_3.png, m2_empalmes_6.png, m2_uso_de_terminales_remachables_2.png, m2_uso_de_terminales_remachables_4.png y m2_uso_de_terminales_remachables_7.png.
- **Archivos:** Auditoría.md, Tareas_activas.md, CHANGESLOGS.md.
- **Pruebas:** inventario estático de encabezados y etiquetas img; sin inspección visual de los cinco binarios ni cotejo con fuente.
- **Pendientes:** inspección visual, textos alternativos precisos, cotejo de numeración y revisión técnica contra la fuente maestra.
- **Siguiente:** continuar con la inspección de módulos y activos gráficos, priorizando los que aún carecen de alt.

### MAN-CP-SRC6-001 — auditoría de continuidad de módulos 5 y 6
- **Fecha:** 2026-11-30
- **Rama:** redesign/manual-ux-2026-11-30
- **Estado:** revisión estática de continuidad y alcance completada; no se modificaron los HTML.
- **Módulo 5:** identificados cuatro subtítulos que requieren jerarquía semántica; frase dividida alrededor de una imagen; contenedores vacíos; dos encabezados sin desarrollo; afirmación sobre identificación visual/táctil de cables requiere matiz y cotejo.
- **Módulo 6:** tres apartados breves (herramientas, procedimiento general y prevención de daños), sin figuras; faltan validar contra fuente los criterios de parada, protección de conectores, fijaciones y comprobación final.
- **Archivos:** Auditoría.md, Tareas_activas.md, CHANGESLOGS.md.
- **Pruebas:** lectura completa de modulo5.html y modulo6.html; inventario de encabezados, imágenes y contenedores vacíos. No se ejecutó navegador ni se cotejó el PDF maestro.
- **Nota:** se intentó preparar una normalización semántica automatizada del módulo 5, pero las coincidencias exactas fueron insuficientes; la operación se canceló antes de crear respaldo o modificar archivos.
- **Siguiente:** corregir módulo 5 con cambios manuales de alcance pequeño, después de localizar la fuente; cotejar módulo 6 y continuar con módulo 7.

### MAN-CP-SRC7-001 — auditoría prioritaria del módulo 7
- **Fecha:** 2026-11-30
- **Rama:** redesign/manual-ux-2026-11-30
- **Estado:** auditoría estática de relés y señales completada; no se modificó contenido técnico.
- **Inventario:** cinco encabezados desplegables; siete imágenes; una sin alt (`m2_configuracion_del_relee_4.png`).
- **Hallazgos críticos:** contradicción en polaridad/conexión 85/86; configuración básica y variante L200 2025 difieren; prueba de corte de cable sospechoso; simulación de cierre con destornillador en pestillo; afirmación ambigua de corte de arranque como estrategia más segura en carretera; recomendaciones de intervención Push Start no universales.
- **Pendiente:** validación con diagrama y procedimiento OEM por vehículo, referencia del relé, aprobación del responsable técnico y revisión de seguridad. No implementar cambios por inferencia.
- **Pruebas:** lectura estática de HTML, encabezados, contexto de imágenes y texto. Sin prueba eléctrica, cotejo del PDF maestro ni navegador.
- **Siguiente:** continuar revisión de módulos 8–10 y ampliar trazabilidad de las discrepancias de seguridad para resolverlas antes de publicar.


### MAN-CP-SRC8-001 — revisión ampliada de módulos 8–10
- **Fecha:** 2026-11-30.
- **Rama:** redesign/manual-ux-2026-11-30.
- **Estado:** auditoría estática de los tres HTML completada; no se modificó contenido técnico.
- **Módulo 8:** tabla con dos fallas genéricas; faltan ramas para separar problemas GNSS, alimentación, red celular, SIM/APN, servidor y plataforma.
- **Módulo 9:** advertencia sobre cables naranjas HV sin procedimiento de actuación seguro ni límites de intervención; caso de parabrisas térmico sin diagnóstico/evidencia ampliada.
- **Módulo 10:** notas VAG, Toyota/Lexus y BMW/Mini requieren fuente OEM por modelo/año; no convertirlas en reglas universales.
- **Navegación:** destinos #intro_manual_borrador_i de M8/M9 no están declarados localmente; verificar navegación global. M10 no contiene enlace de retorno equivalente.
- **Pruebas:** HTML completo inspeccionado; sin navegador, prueba responsive ni validación OEM.
- **Siguiente:** cotejar requisitos y recursos de Partes II–VII con la matriz maestra, revisar anexos y figuras, y resolver enlaces con prueba funcional antes de cambios.


### MAN-CP-SRC8-002 — trazabilidad detallada y revisión de navegación
- Se amplió Matriz_trazabilidad_fuentes_web.md con requisitos específicos para pérdida GNSS, falta de reporte, saltos/retrasos, fallas de relé, sistemas HV/híbridos, parabrisas térmico y notas OEM VAG/Toyota/BMW.
- Se inspeccionó assets/js/navigation.js: el listener de enlaces del TOC no intercepta los enlaces «Volver al Índice» dentro del contenido. Los hashes no encontrados no se resuelven mediante navigateToHash. Se registra como pendiente funcional; no se modificó el script.
- M8/M9 usan #intro_manual_borrador_i sin destino local; falta verificar el destino correcto del índice global y realizar prueba de navegador. M10 carece de retorno equivalente.
- Los DOCX de Partes I–VII y el PDF se localizaron en documentos/fuentes. Aún faltan referencias exactas de página, párrafo, tabla y figura para cerrar cada fila; no se inventaron referencias.
- **Próximo:** continuar cotejo granular de la matriz con fuente primaria, empezando por Parte VII/X y los casos de diagnóstico; después revisar anexos y elementos visuales. Mantener bloqueadas las instrucciones de alto voltaje, relés y particularidades OEM hasta validación autorizada.


### MAN-CP-SRC9-001 — diagnóstico de descarga de batería
- **Fecha:** 2026-11-30.
- **Rama:** redesign/manual-ux-2026-11-30.
- **HTML inspeccionado:** `modulos/modulo8.html`; el panel 19 contiene solo dos fallas genéricas y no cubre descarga de batería.
- **Material adicional:** `Texto pegado.txt` de la Biblioteca, 380 líneas; incluye un borrador detallado de descarga de batería, consumo GPS, batería interna, consumo parasitario, batería automotriz y alternador. La procedencia frente a los DOCX/PDF versionados no está confirmada.
- **Riesgos detectados:** criterio «±0,60 mA» sin fundamento reproducible; umbral de 20 % no confirmado por modelo/firmware; medición en serie puede alterar el estado del vehículo; alimentación temporal bajo ignición afecta funciones; rangos eléctricos orientativos no universales.
- **Cambios de código:** ninguno. Solo se actualizaron auditoría, tareas y matriz.
- **Pruebas:** lectura estática; no se realizaron mediciones reales, pruebas de navegador ni validación OEM.
- **Siguiente:** cotejar este material con el DOCX Parte VII y el PDF originales, confirmar versión/páginas/figuras, luego diseñar el módulo 8 sin adoptar umbrales no validados.


### MAN-CP-SRC10-001 — comprobación de disponibilidad de fuentes primarias
- **Fecha:** 2026-11-30.
- **Rama:** redesign/manual-ux-2026-11-30.
- **Confirmación:** se listaron en la rama el PDF maestro y los DOCX de Partes I–VII. La Parte VII y el PDF tienen blobs identificados en GitHub.
- **Limitación:** la lectura de GitHub disponible en esta sesión no decodifica esos documentos binarios. La búsqueda en Biblioteca encuentra `Texto pegado.txt`, pero no permite probar que corresponda a la versión archivada del DOCX/PDF.
- **Decisión:** no se fabrican referencias de página ni se da por validado el material complementario. MAN-SRC-009 sigue abierto; M8 no se modifica.
- **Siguiente:** conseguir extracción legible de Parte VII/PDF, cotejar por título y contenido las secciones de descarga de batería, tablas y figuras; después continuar con el resto de la matriz de módulos.




### MAN-CP-SRC11-001 — recuperación verificable de fuentes y auditoría detallada de Parte VII
- **Fecha:** 2026-11-30.
- **Rama:** `redesign/manual-ux-2026-11-30`.
- **Estado:** auditoría documental en curso; no se modificaron archivos HTML ni fuentes maestras.
- **Fuente:** artifact `fuentes-extraidas` del run `46527226555` (artifact `15430556642`), asociado al commit del run `a130849276afc7ec79a7733e923cf78e4ba4ff68`. SHA-256 verificado: `e859bcc48fc45cfbbc5549e73f953e3a7cef1b499806532390c9468009436325`.
- **Blobs confirmados en HEAD de rama:** PDF `2fb4f9e24421a53108803d5e1a4c140c560a8def`; Parte VII DOCX `a1804cb21d53d25f32bb5affb9dc0c79935a5c12`. Coinciden con los archivos de la extracción.
- **Alcance leído:** siete TXT DOCX y texto paginado de PDF 115 páginas; Parte VII: 926 líneas extraídas y 23 medios.
- **Hallazgos principales:** discrepancia de alcance PDF/DOCX en el diagnóstico ampliado de batería; sección de micrófono sin requisitos explícitos de consentimiento/aviso a ocupantes; contradicción ±0,60 mA; comparación de consumo duplicada; prueba de batería desconectada 24–48 h no universal; contenido web M8 incompleto; enlaces de retorno M8/M9 sin destino válido.
- **Documentos actualizados:** Auditoría.md, Matriz_trazabilidad_fuentes_web.md, CHANGESLOGS.md, Plan_implementacion_SRC3.md y Tareas_activas_2.md (continuación porque Tareas_activas.md supera 10,000 caracteres).
- **Pendiente inmediato:** inspección visual de los 23 medios de Parte VII y cotejo requisito por requisito de Parte VII contra los HTML; después continuar Partes I–VI, sin omitir párrafos, tablas, formularios ni figuras.
- **Bloqueos:** definir fuente editorial aprobada (PDF vs DOCX); aprobación de privacidad/consentimiento para micrófono; validación OEM de datos de batería/alternador y pruebas de corriente; navegador real no ejecutado.
- **Próximo:** seguir con inventario y revisión visual de imágenes de Parte VII y registrar resultados; no cerrar la auditoría ni implementar contenido hasta completar fase de análisis.



### MAN-CP-SRC11-002 — inspección visual inicial de los 23 medios de Parte VII
- **Fecha:** 2026-11-30.
- **Estado:** hoja de contacto completa y revisión visual individual de los 23 medios; mapeo exacto a párrafos y validación técnica pendientes.
- **Hallazgos:** micrófono en zonas de techo/visera con riesgo de interferencia con airbags; requisito de consentimiento y aviso de audio no explicitado. Puntas metálicas en conectores con riesgo de deformación/corto. Secuencia de prueba de fusibles incompleta en condiciones. Tabla de amperajes y elementos protegidos demasiado general. Algunos medios (15, 17, 19) carecen de contexto suficiente para ser ejemplo normativo.
- **Documentación:** Auditoría.md y Matriz_trazabilidad_fuentes_web.md actualizados; Tareas_activas_2.md ampliado; changelog actualizado.
- **Sin cambios de producto:** no se modificó HTML, CSS, JS ni fuente original; no se añadieron alt ni se sustituyeron imágenes.
- **Siguiente:** mapear orden de inserción y relación imagen-párrafo; continuar cotejo exhaustivo de los párrafos 1–141 de Parte VII y después el resto del documento.



### MAN-CP-SRC11-003 — cotejo de procedimientos Parte VII (8.1–X)
- **Fecha:** 2026-11-30. **Rama:** `redesign/manual-ux-2026-11-30`.
- **Avance:** leídas y cotejadas las líneas 142–901 del DOCX Parte VII y las páginas PDF 104–115 para desinstalación, reactivación y diagnóstico.
- **Hallazgos:** probador incandescente sin límites de aplicación suficientes; estados LED no ligados a modelo/firmware; privacidad de IMEI/SIM/fotos y canales de monitoreo; desinstalación VIII y reactivación IX ausentes en web; M8 insuficiente frente a X.1–X.3.4b; numeración duplicada 2.4 y punto de lista vacío en fuente; referencia al pin 85 requiere cotejo con M7.
- **Archivos actualizados:** Auditoría.md, Matriz_trazabilidad_fuentes_web.md, Tareas_activas_2.md, CHANGESLOGS.md.
- **Sin cambios:** ningún HTML/CSS/JS ni fuente original modificado.
- **Siguiente:** auditar líneas 1–141 de Parte VII y seguir con Partes I–VI; no omitir imágenes ni tablas.



### MAN-CP-SRC11-004 — periféricos y normas generales de Parte VII
- **Fecha:** 2026-11-30. **Rama:** `redesign/manual-ux-2026-11-30`.
- **Avance:** cotejadas líneas 1–141 de Parte VII contra módulos 2, 4, 5, 7, 9 y 10.
- **Hallazgos:** falta procedimiento completo para parlante, buzzer y sensores; texto de sensor de temperatura incompleto; privacidad/consentimiento de micrófono no resuelta; posibles ubicaciones en zona de airbags; checklist final web incompleto; relés/bloqueo con validación crítica pendiente.
- **Archivos:** Auditoría.md, Matriz_trazabilidad_fuentes_web.md, Tareas_activas_2.md, CHANGESLOGS.md.
- **Sin cambios de código:** no se modificaron módulos, estilos, scripts ni fuentes.
- **Siguiente:** iniciar cotejo exhaustivo de Partes I–VI y continuar la matriz con párrafos, figuras, tablas y formularios, sin omisiones.


### MAN-CP-SRC11-005 — inicio de auditoría de Parte I
- **Fecha:** 2026-11-30. **Rama:** redesign/manual-ux-2026-11-30.
- **Avance:** cotejo inicial de Parte I líneas 87–138 contra M1; no se modificó contenido.
- **Hallazgos:** discrepancia ©2026 fuente vs 2025 web; presaberes y glosario no trazados uno a uno; «triangulación» GNSS requiere precisión; siete competencias parcialmente representadas; comandos SMS/A-GPS/LBS/PWM/Add-a-Fuse añadidos sin procedencia confirmada; numeración de glosario inconsistente.
- **Archivos:** Auditoría.md, Matriz_trazabilidad_fuentes_web.md, Tareas_activas_2.md, CHANGESLOGS.md.
- **Siguiente:** continuar cotejo de modelos y pines (Parte I líneas 139–175 y Parte II), después herramientas (Parte I/II) y formularios/recepción (Parte III).


### MAN-CP-SRC11-006 — modelos, pinouts y medios de Parte I
- **Fecha:** 2026-11-30. **Rama:** redesign/manual-ux-2026-11-30.
- **Avance:** cotejadas líneas 139–175 de Parte I y 14 imágenes legibles contra M2.
- **Hallazgos:** etiqueta de GV300 parece indicar 8–32 V mientras texto/M2 indican 8–36 V; GV58 muestra entradas/salidas programables que M2 asigna a funciones fijas; GV75W muestra 11 conductores y M2 solo documenta cuatro; IP67 y retiro de conector requieren ficha/procedimiento OEM; secuencia GND primero sin respaldo fuente.
- **Sin cambios:** M2 y los pinouts permanecen intactos hasta validación.
- **Siguiente:** continuar auditoría de herramientas (Parte I/II) y formularios/recepción (Parte III), con imágenes y tablas.


### MAN-CP-SRC11-007 — herramientas y preparación logística
- **Fecha:** 2026-11-30. **Rama:** redesign/manual-ux-2026-11-30.
- **Avance:** cotejadas Parte I líneas 176–224 y Parte II líneas 1–132 con M5; búsqueda estática de multímetro/probador en los diez HTML.
- **Hallazgos:** M5 incluye cinco categorías de herramientas, pero no desarrolla multímetro ni inventario logístico; fuente tiene método de corriente incompleto y ambigüedad sobre uso de probador incandescente.
- **Pendientes:** inspeccionar los 33 medios de Parte II, mapear kit logístico, validar instrumentos y revisar herramientas avanzadas de README contra fuentes.
- **Sin cambios:** ningún HTML ni archivo de fuente modificado.

### MAN-CP-GOV-001 — normas, README y control de tareas
- **Fecha:** 2026-11-30. **Rama:** redesign/manual-ux-2026-11-30.
- **Normas:** NORMAS_DESARROLLO.md, Normas_repositorio.md y README.txt leídos completos.
- **Gestión:** Tareas_activas.md supera 10,000 caracteres; Tareas_activas_2.md está en 9,905 caracteres; creada Tareas_activas_3.md para próximos registros. checkpoint.md mantiene 30 registros; MAN-CP-SRC2-005 se conserva en checkpoint_historico.md.
- **README:** todas las casillas están marcadas [x], pero el cotejo actual evidencia brechas de contenido y pruebas no ejecutadas. No se editó README.
- **Limitación:** no hay búsqueda web disponible; no se inventan fuentes OEM. Navegador real no ejecutado.
- **Sin cambios de producto:** no se modificaron HTML, CSS, JS ni fuentes.
- **Siguiente:** continuar Partes II–III: formularios, recepción, inspección, testigos, comunicación con cliente; contrastar cada elemento con M3/M5 y recursos gráficos.


### MAN-CP-SRC11-008 — recepción, inspección y preinstalación
- **Fecha:** 2026-11-30. **Rama:** redesign/manual-ux-2026-11-30.
- **Avance:** cotejadas Parte II líneas 133–168 y Parte III líneas 1–86 contra M3; localizadas páginas PDF 30, 32 y 37.
- **Hallazgos:** M3 no incluye teléfono de contacto, formulario ControlCar ni higiene/limpieza; hay discrepancia de numeración; «tacómetro» mal usado como indicador de voltaje; brillo de probador no mide voltaje; tipos de cable no deben identificarse solo por aspecto/tacto; falta detalle para automática/híbrida/EV.
- **Imágenes:** dos imágenes M3 sin alt inspeccionadas: dos relés con tensiones nominales diferentes y diagrama coaxial/fibra; contenido técnico por validar.
- **Sin cambios:** M3, CSS, JS y fuentes no modificados.
- **Siguiente:** continuar inspección visual de medios Parte II–III y cotejo de preinstalación/arnés/relé.


### MAN-CP-SRC11-009 — desmontaje, arnés y relé
- **Fecha:** 2026-11-30. **Rama:** redesign/manual-ux-2026-11-30.
- **Avance:** cotejadas Parte III líneas 87–169 contra M4, M6 y M7.
- **Hallazgos:** M6 parcial en desmontaje; M4 parcial en arnés/tendido; calibres 16/22 AWG requieren especificación de corriente/longitud; pin 85/86 se contradice; configuración L200 2025 contiene conflicto entre puente 30–86 y 30–85.
- **Riesgos:** no interpretar corte como apagado seguro durante marcha; ubicaciones de circuito no universales; validar SRS/HV y OEM antes de desmontar/intervenir.
- **Sin cambios:** no se modificó HTML ni fuentes.
- **Siguiente:** inspeccionar diagramas y recursos visuales de Parte III/IV y continuar cotejo de relés y cortes sin omitir subapartados.


### MAN-CP-SRC11-010 — corte, relés, motocicletas y periféricos
- **Fecha:** 2026-11-30. **Rama:** redesign/manual-ux-2026-11-30.
- **Avance:** leídas Partes IV–VI; cotejo inicial contra M4/M7/M9/M10.
- **Hallazgos:** riesgos de prueba de corte con motor en marcha; corte de bomba/ignición/Push Start/BCM/CDI; uso de probador en circuitos sensibles; fusible 10A+ sin dimensionamiento; pestillo simulado con desarmador; contradicción 85/86; lista de vehículos restringidos sin año/versión; confusión GNSS vs 2G.
- **Bloqueo:** no editar ni publicar procedimientos de corte/inmovilización hasta validación OEM, política de operación segura y aprobación técnica.
- **Sin cambios:** no se modificó M4, M7, M9, M10 ni fuentes.
- **Siguiente:** inspección visual de diagramas de Partes IV–VI y continuar cotejo de recursos gráficos de Partes II–III.


### MAN-CP-SRC11-011 — Parte III, recepción y preinstalación
- **Fecha:** 2026-11-30. **Rama:** redesign/manual-ux-2026-11-30.
- **Fuente:** PDF recortado de 17 páginas, numeración impresa 21–37; M3 blob 697f3098379e6728f5a164221a7ae829cb035a29.
- **Avance:** cotejadas las 17 páginas, texto, imágenes fuente y 22 etiquetas IMG de M3.
- **Hallazgos:** VIN no localizado; omisión de advertencia de batería y topología serie/paralelo; limpieza p.37 ausente; conflicto Smart Key una/dos pulsaciones en fuente; flujo M3 mezcla recepción con instalación; dos imágenes exteriores sin alt; brillo de probador no es medición cuantitativa.
- **Sin cambios:** M3 intacto.
- **Siguiente:** inspección visual de imágenes/formulario y cotejo uno por uno de las funciones p.29; continuar auditoría Parte II sin omitir figuras.

### MAN-CP-GOV-002 — Manual fuente unificado, fragmentos no modulares
- **Fecha:** 2026-11-30. Aclaración explícita del usuario: Partes I–VII son fragmentaciones para carga en GitHub; no equivalen necesariamente a módulos.
- Método: cotejar el manual como obra continua, mapear secciones/páginas/figuras por contenido y continuidad, no por nombre de archivo; no reorganizar módulos web siguiendo el fragmentado.
- Registrar cruces, lagunas, duplicaciones y orden original entre fragmentos; la estructura pedagógica se determina a partir del manual completo.


### MAN-CP-SRC11-012 — M3, segunda pasada editorial
- **Fecha:** 2026-11-30. Rama redesign/manual-ux-2026-11-30.
- **Avance:** reinspección textual de HTML de M3, recepción, encendido, voltaje, testigos, funciones e inspección interior.
- **Hallazgos:** encabezados h4 mezclan título y contenido; listas concatenadas en párrafos; numeración 4→6; VIN ausente; Smart Key y encendido no condicionados a OEM; «tacómetro» usado como indicador de voltaje; brillo del tester como orientación; explicación de paralelo ambigua; lista de funciones no es checklist de estados/evidencia; interior parcialmente cotejado.
- **Sin cambios:** M3 y archivos de contenido intactos.
- **Siguiente:** inspección completa de cada grupo de función, imágenes/figuras de la Parte III y fuentes restantes, reconstruyendo continuidad entre fragmentos. Cerrar matriz de cobertura antes de editar módulos.


### MAN-CP-SRC11-013 — revisión final de M3: exterior y comunicación
- **Fecha:** 2026-11-30. Se revisó el final de M3, inspección exterior, comunicación de resultados, firma y punto de inicio.
- **Hallazgos:** imágenes 21/22 sin alt; lista exterior (carrocería, faros, retrovisores, insignias, llantas y repuesto) concatenada; informe/contacto/firma en párrafo; el flujo inicial adelanta instalación y comandos antes de finalizar la recepción; falta un registro claro de autorización/traspaso.
- **Sin cambios:** no se editó M3; imágenes requieren inspección visual y el orden requiere cotejo con fuente continua.
- **Continuación:** completar matriz de cobertura de Partes II–VI y visuales, resolver trazabilidad, revisar consistencia entre módulos, recursos, referencias y pruebas; mantener validaciones técnicas/OEM bloqueadas.


### MAN-CP-UX-AUD-014 — inventario estructural M1–M10
- **Fecha:** 2026-11-30; análisis estático de los diez módulos de la rama de trabajo.
- **Resultados:** M3 22 imágenes/2 sin alt; M4 16/5 sin alt; M7 7/1 sin alt. M6, M8, M9 y M10 tienen estructura relativamente escasa (M6 3 acordeones/2 headings; M8 1 acordeón; M9 2 acordeones; M10 3 acordeones), requiriendo cotejo de cobertura, no necesariamente expansión por conteo.
- **Nota de método:** el conteo de imágenes en M1 es incompleto o no corresponde al patrón de extracción; verificar antes de usar como resultado definitivo. Conteos no equivalen a prueba visual.
- **Sin cambios de código/contenido.** Continúa auditoría de fuente y consistencia global; browser/mobile real y verificación de enlaces siguen pendientes.


### MAN-CP-UX-AUD-015 — revisión estática de enlaces
- **Fecha:** 2026-11-30. Se contrastaron rutas href/src y anchors en los diez módulos contra árbol de rama y `index.html`.
- **Hallazgo:** 16 enlaces `#intro_manual_borrador_i` sin destino en M2–M9 (M2:3, M3:1, M4:4, M5:4, M7:1, M8:1, M9:2). `navigation.js` no intercepta estos enlaces de retorno de contenido, solo links del TOC.
- **Resultado:** no se detectaron recursos relativos de archivo inexistentes en el tree. No equivale a verificación de navegador/network.
- **Sin cambios a HTML.** Siguiente: revisar destinos de retorno, links, hash y navegación dinámica en entorno de prueba, además de cobertura de contenido.


### MAN-CP-UX-AUD-016 — auditoría CSS estática
- **Fecha:** 2026-11-30. Revisión de reglas CSS responsive, figuras, tablas, panel y preferencias de movimiento.
- **Hallazgos:** tablas sin overflow wrapper explícito; accordion sin regla específica de wrap para textos extensos; figuras flotantes/secuencias requieren comprobación visual; `prefers-reduced-motion` en CSS no asegura que `scrollIntoView({behavior:'smooth'})` del JS respete la preferencia; contraste no probado.
- **Sin cambios CSS.** No se ha ejecutado browser, test Android, zoom ni auditoría WCAG.
- **Siguiente:** comprobar comportamiento real y contrastar tablas/títulos/figuras en viewport móvil/desktop; revisar JS para reduced-motion y enlaces.
