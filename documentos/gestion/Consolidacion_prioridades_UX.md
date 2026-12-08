# Consolidación de prioridades, dependencias y lotes — Manual UX

Fecha: 2026-12-01
Rama: redesign/manual-ux-2026-11-30
Checkpoint origen: MAN-CP-UX-AUD-048

## Alcance y estado
Auditoría estática avanzada, pero no cerrada. No hay validación de navegador, cotejo integral verificable DOCX II–VII, ni revisión OEM integral.

## Priorización
| Nivel | Ámbito | Dependencias y criterio |
|---|---|---|
| P0 — seguridad/exactitud | Procedimientos eléctricos, relés, cortes, Smart Key, SRS/HV, mediciones | Fuente legible y revisión OEM/experta antes de editar/aprobar |
| P1 — bloqueo editorial | Cobertura partes II–VII, figuras, tablas, pinouts | Recuperar fuentes verificables y mapear párrafo/figura |
| P1 — UX funcional | Navegación, panel, hashes, índice, acordeones, responsive | Pruebas de navegador, evidencia por viewport, consola/red |
| P2 — editorial | Numeración, glosario, estructura/orden, comunicación | Cotejo fuente y pruebas de índice/hash |
| P2 — recursos | Presentaciones, imágenes, cobertura, alt | Existencia local y verificación visual |
| P3 — refinamiento | Portada, espaciado, consistencia | Capturas comparativas y regresión |

## Dependencias
1. Fuente editorial legible precede a reconciliación editorial/técnica.
2. Validación OEM precede a publicar instrucciones de pinout, corte, relé, alimentación, ignición o compatibilidad.
3. Inventario y evidencia preceden a cambios de imágenes/rutas.
4. Corrección HTML requiere auditado, respaldo y tarea atómica.
5. Cambios UX requieren pruebas de teclado, hash, panel, viewport, consola/red y regresión.
6. No se cierra lote con pruebas no realizadas.

## Lotes
- A: recuperar DOCX/PDF verificables II–VII y mapa fuente→módulo→figura; no alterar fuentes.
- B: someter procedimientos sensibles y pinouts a revisión OEM/experta.
- C: numeración, glosario, jerarquía, comunicación y referencias; cambios tras cotejo.
- D: rutas de presentaciones, alt, recursos huérfanos y correspondencia.
- E: navegación, acordeones, responsive, foco/teclado y accesibilidad; evidencia de navegador.
- F: regresión intermodular, consola/red, comparación contra respaldos y Code Review.

## Aceptación
Respaldo exacto; tarea delimitada; cotejo documental/OEM; prueba local reproducible; diff limpio; Code Review favorable; registros actualizados y evidencia cuando corresponda.

## Bloqueos y alternativas
No se pudo recuperar íntegramente DOCX II–VII por el canal GitHub consultado. Alternativas: exportación autorizada a texto/PDF con OCR verificable, lectura por visor/adjunto o copia fiel. Pruebas de navegador requieren entorno accesible.

## Próximo
Desbloquear fuente (Lote A), iniciar cotejo trazable por fragmentos recuperables y ejecutar en paralelo auditorías que no alteren contenido fuente/técnico.

## Actualización de prioridades — MAN-CP-UX-AUD-069–087

### Estado verificado
- Fuentes recuperadas de Módulo 1: tres PPTX y un PDF; se completó cotejo textual/visual de presentaciones 1–3 en las áreas revisadas. No se recuperaron fuentes verificables II–VII.
- La auditoría estática cubre HTML, recursos, navegación, headings, ARIA, responsive CSS y accesibilidad básica. HTML parser lxml: 0 errores; CSS tinycss2: 0; Node check: 3/3; 144 rutas locales válidas.
- GitHub Pages build/deploy ha terminado con éxito en commits recientes, pero no es test UX. Chromium local está bloqueado por política de la organización; C–F de UX013 siguen pendientes de navegador autorizado.

### Backlog priorizado actualizado
| Prioridad | Trabajo | Evidencia / bloqueo | Dependencia |
|---|---|---|---|
| P0 | Resolver pinout/relé 85–86, Mitsubishi L200 2025, procedimiento de corte, Smart Key, batería y medición con probador | Contradicciones y pruebas potencialmente peligrosas en M3/M5/M7; no editar hasta revisión | Fuente OEM y responsable técnico |
| P0 | Retirar o sustituir la prueba de cortar cable sospechoso e intentar arrancar en M7 | Instrucción riesgosa localizada en auditoría | Aprobación técnica/OEM |
| P1 | Completar recepción: año/VIN, discrepancia documental, pertenencias/evidencia, lista interior y posición P | Presentaciones 1–2 vs M3, cobertura parcial | Aprobación editorial y seguridad de maniobra |
| P1 | Añadir higiene y limpieza final y evaluar figura coaxial/fibra y métodos de voltaje | Fuente M1 PPTX/PDF; no se localizó bloque/figuras equivalentes | Definir destino editorial y revisar imágenes |
| P1 | Corregir 16 enlaces «Volver al Índice» | Completado estáticamente: 19 enlaces unificados en MAN-104; browser pendiente | Validación navegador |
| P1 | Asignar ID a 9 paneles y type=button a 30 acordeones/10 toggles | Completado estáticamente en MAN-102/MAN-113; runtime aria-controls pendiente | Navegador/lector de pantalla |
| P1 | Corregir foco del menú, reduced-motion y orden de inicialización previo al fetch | Implementado y harness simulado aprobado en MAN-097/107/110; browser pendiente | Pruebas de teclado y red lenta |
| P1 | Añadir alt a 8 imágenes informativas | Ocho alt aplicados y verificados estáticamente en MAN-117 | Browser/lector de pantalla |
| P2 | Normalizar headings en M2/M3/M4/M5/M7/M8 | Saltos y encabezados extensos | Mapa semántico editorial |
| P2 | Revisar tablas a 320/375 px y contraste de estados secundarios | Sin pruebas visuales/browser | Navegador autorizado |
| P2 | Evaluar 3 bloques vacíos y 2 activos sin referencia HTML | No se ha confirmado función/uso externo | Inspección visual y rastreo CSS/JS |
| P3 | Regresión responsive y pulido visual | Sin cambios funcionales actuales | Completar P1/P2 y entorno de prueba |

### Restricciones de ejecución
- No editar instrucciones eléctricas sin aprobación OEM/técnica.
- No cambiar HTML/CSS/JS antes de completar tarea atómica, respaldo exacto y revisión del archivo afectado.
- No usar el deployment de Pages como sustituto de pruebas.
- No eludir la política que bloquea el navegador local; obtener un entorno autorizado.


### Aclaración de disponibilidad de fuentes II–VII
Los documentos originales sí están presentes en `documentos/fuentes/` del repositorio; el bloqueo es de extracción/lectura, no de existencia:

| Fuente | Tamaño |
|---|---:|
| Manual Borrador_parte II.docx | 23,084,740 bytes |
| Manual Borrador_parte III.docx | 19,950,742 bytes |
| Manual Borrador_parte IV.docx | 22,324,821 bytes |
| Manual Borrador_parte V.docx | 23,977,682 bytes |
| Manual Borrador_parte VI.docx | 22,243,863 bytes |
| Manual Borrador_parte VII.docx | 12,177,399 bytes |
| Manual Borrador.pdf | 13,957,866 bytes |

El workflow `extraccion-fuentes.yml` es el canal previsto para extraer texto y medios. No se deben describir los DOCX como ausentes; siguen pendientes de extracción verificable.


### MAN-CP-UX-AUD-119 — normalización de encabezados
- Tarea P2 MAN-UX-SEM-077: implementación estática y Code Review favorables (MAN-120/MAN-121); browser/lector de pantalla permanece como validación transversal UX013.
- Se identificaron 7 headings h3 en M2, 2 h3 y 7 h4 principales más una subsección h4 en M3, 3 h3 en M4, 7 h4 en M5, niveles h3/h4/h5 en M7 y un h4 en M8.
- La implementación conservará el texto íntegro; en M3 separará descripciones/subtítulos del heading sin reescritura.
- navigation.js requiere admitir h2 en el sub-TOC M3 para mantener los enlaces existentes.
- CSS no requiere cambios. Pruebas browser/lector de pantalla siguen dependiendo de entorno autorizado.


### MAN-CP-UX-AUD-122 — contenedores vacíos y activos
- MAN-UX-SEM-080: completada; tres `.text-block` vacíos eliminados, pruebas estáticas y Code Review favorables (MAN-123/MAN-124); Pages build/deploy success.
- `tracklink_logo.png` sí se usa en dos presentaciones, pero las cuatro rutas `../images/tracklink_logo.png` están rotas; corresponde a MAN-UX-AUD-039, no eliminar el activo.
- `intro_manual_borrador_i_1.png` no tiene referencias activas; se conserva por falta de evidencia para eliminación.


### MAN-CP-UX-AUD-125 — responsive de tablas y contraste
- M1: tabla de cuatro columnas sin wrapper; a 320/375 px requiere scroll horizontal accesible con ancho mínimo controlado.
- M8: tabla de dos columnas puede ajustar el texto; no se fuerza scroll sin evidencia.
- Contrastes de texto/controles principales y avisos cumplen AA; borde hover de tarjeta 2.72:1 queda por debajo de 3:1 como indicador no textual.
- MAN-126/MAN-127: wrapper accesible M1 y borde hover #7d8389 implementados; Code Review y Pages build/deploy favorables; prueba real de viewport/lector sigue pendiente.


### MAN-CP-UX-AUD-128 — inspección visual de recursos gráficos
- MAN-UX-A11Y-076: contraste de interfaz muestreado; falta inspección de texto/etiquetas incrustadas en 84 PNG.
- Se amplía artifact temporal para exportar los 84 PNG con manifiesto SHA-256; no se modificarán los originales.
- Browser/lector de pantalla sigue bloqueado; se inspeccionará legibilidad intrínseca de los archivos, no la representación renderizada.


### MAN-CP-UX-AUD-132 — botón Contenido de portada
- Auditoría estática y harness determinista PASS; no se reproduce causa de cierre inmediato ni conflicto CSS.
- Sin cambios de código; navegador autorizado sigue siendo dependencia para reproducir el reporte.


### MAN-CP-UX-AUD-133 — inspección de PNG y descripción alternativa
- Extracción de 84 PNG y manifiesto TSV verificados; SHA-256 84/84.
- MAN-133 completa el alt del diagrama de habitáculo M3 sin cambiar imagen ni contenido técnico.
- Discrepancia GV58LAU derivada a validación técnica P0; señales GV75W, pinout GV310LAU, relés y formularios siguen pendientes de cotejo.
- La legibilidad rasterizada a escala móvil requiere navegador autorizado.


### MAN-CP-UX-AUD-135 — rutas de presentaciones
- MAN-UX-AUD-039: completada estáticamente y Code Review favorable (MAN-135/136); 13/13 destinos existen y Pages build/deploy success. Visualización real pendiente.
- No se modifican recursos originales ni contenido didáctico.
- Validación visual de navegador pendiente.


### MAN-CP-UX-AUD-137 — glosario M1
- Numeración del glosario corregida a 1–18 y errata evidente corregida.
- El PDF fuente p. 8 solo contiene 14 términos y difiere del HTML; no se reescriben definiciones ni se eliminan términos añadidos sin aprobación editorial.


### MAN-CP-UX-AUD-138 — cierre editorial acotado del glosario
- Numeración 1–18 y errata corregidas; Code Review favorable y Pages build/deploy success.
- No se reescribieron definiciones; los términos añadidos y diferencias frente al PDF Parte I p. 8 siguen pendientes de cotejo editorial.


### MAN-CP-UX-AUD-138 — cierre editorial acotado del glosario
- Numeración 1–18 y errata corregidas; Code Review favorable y Pages build/deploy success.
- No se reescribieron definiciones; los términos añadidos y diferencias frente al PDF Parte I p. 8 siguen pendientes de cotejo editorial.


### MAN-CP-UX-AUD-146 — cobertura de requisitos generales de instalación
- Matriz de 13 requisitos de Parte VII sección 7 completada contra M1–M10.
- 11 requisitos presentan cobertura parcial; ubicación del GPS y antena insuficientes; relés/bloqueo tienen contenido pero requieren validación técnica/OEM.
- 8.8 es el checklist final de cinco bloques y no se encontró equivalente completo en la web. M4 sección 20 solo contiene tres fotos de certificación; se recomienda incorporar allí el checklist una sola vez.
- 8.9 se solapa con sección 7 y 8.8; usar como fuente de criterios, no como segundo checklist. Mantener contenido temático en M3/M5/M6/M7/M8/M9/M10.
- Sin cambios HTML. Fases A–D de UX035 definidas en la matriz.


### MAN-CP-UX-AUD-148 — cobertura editorial M3/M4
- M4 incorpora criterios de tendido/protección del cableado y ubicación/fijación de la unidad GPS desde Parte VII §7.6–7.7.
- M3 incorpora campos mínimos de registro de instalación desde Parte VII §8.3 (IMEI, SIM, funciones, observaciones y condiciones particulares).
- Respaldo y comparación inversa PASS; sin cambios CSS/JS/medios/IDs.
- Build Pages y navegador real pendientes; MAN-UX-EDT-141 permanece abierta.


### MAN-CP-UX-AUD-150 — checklist post instalación
- El checklist de Parte VII §8.8 quedó incorporado una sola vez en M4 sección 20, después de las fotos de certificación.
- Contiene cinco bloques y 27 puntos; no se repite en M3/M6/M8.
- M6 mantiene el desarrollo completo de higiene/limpieza; M8 conserva diagnóstico; M3 conserva registro documental.
- Comparación inversa y revisión estática PASS; Pages/browser pendientes.


### MAN-CP-UX-AUD-151 — build Pages
- GitHub Pages run 46740883106: build/deploy SUCCESS para commit de código 3a3ad3205a936cd668036052b94b1f65ab3fb787.
- Prueba real responsive/teclado pendiente; no se afirma inspección visual.


### MAN-CP-UX-AUD-153 — M8 diagnóstico inicial
- M8 incorpora flujo de triage y tabla de ocho síntomas con acciones iniciales seguras.
- No se incluyen procedimientos eléctricos detallados ni valores de medición; esos temas quedan sujetos a validación técnica.
- Revisión estática PASS; GitHub Pages y navegador real pendientes.


### MAN-CP-UX-AUD-154 — M8 Pages
- GitHub Pages run 46742053769: build/deploy SUCCESS para el commit de M8.
- Prueba real de navegador responsive/teclado pendiente.


### MAN-CP-UX-AUD-157/158 — M9 y M10
- M9: factibilidad general implementada; Pages SUCCESS (run 46742798746); navegador real pendiente.
- M10: afirmaciones sin respaldo OEM sustituidas por cautelas de consulta específica; comparación inversa y revisión estática PASS; Pages pendiente.


### MAN-CP-UX-AUD-159 — M10 Pages
- GitHub Pages run 46743132684: build/deploy SUCCESS para el commit de M10.
- Prueba real de navegador responsive/teclado pendiente.


### MAN-CP-UX-AUD-161 — M6
- M6 §6.2 corregido para desmontaje gradual; conectores descritos con vehículo apagado, sin tirar de cables.
- Acordeón 6.5 añadido para almacenamiento y reporte de daños.
- Comparación inversa y revisión estática PASS; Pages pendiente.


### MAN-CP-UX-AUD-163 — M6 Pages
- GitHub Pages run 46744136947: build/deploy SUCCESS para el commit M6.
- Prueba real responsive/teclado pendiente.


### MAN-CP-UX-AUD-164 — precisión Pages M6
- Run 46744136947 SUCCESS sobre b059ea0..., descendiente que contiene el cambio M6 61588526...
- El run directo de 615885... fue cancelado; no atribuir el éxito a ese run.


## Actualización de prioridades — 2026-12-03
- MAN-UX-AUD-125 responsive de tablas: COMPLETADA para el alcance actual. M1 wrapper accesible ya implementado; M8 actualizado; M10 patrón verificado. Chromium 63/63 y axe sin violaciones.
- MAN-UX-AUD-128 recursos gráficos: EN CURSO. Hallazgo concreto: falta el diagrama coaxial/fibra de la fuente PDF p.35 en M5. Higiene/limpieza no es pendiente: M4 4.4.5 y M6 6.4 ya cubren el requisito.
- Métodos de medición/selección de voltaje de la fuente quedan fuera de importación hasta validación técnica/OEM; no bloquear tareas editoriales.
- Beta post-despliegue es seguimiento no bloqueante.


## Actualización de prioridades — 2026-12-03 (continuidad)
- MAN-UX-AUD-128 recursos gráficos M5: COMPLETADA. Diagrama coaxial/fibra incorporado en producción y mockup; QA Chromium run 47107004183 SUCCESS, capturas móvil/escritorio inspeccionadas.
- MAN-UX-AUD-039: las 13 rutas de imágenes de presentación ya apuntan a `../assets/images/`; se amplía el harness para comprobar carga real y responsive en Chromium. No cambiar las rutas si están correctas.
- Beta de usuarios se mantiene como validación post-despliegue, no como dependencia de desarrollo.


## Actualización de prioridades — 2026-12-03 (continuidad)
- MAN-UX-AUD-039 presentaciones: COMPLETADA; QA Chromium 67/67, 0 fallos; las 13 imágenes locales cargan en 390/1366.
- MAN-UX-AUD-040 glosario M1: SUPERSEDED; el acordeón y la errata descritos no existen en el M1 actual.
- Siguiente prioridad activa: MAN-UX114/117 inspección visual comparativa M1–M10 con capturas reales de Chromium. Beta post-despliegue no bloquea.


## Actualización de prioridades — 2026-12-03 (cierre visual M1–M10)
- MAN-UX114/117 inspección visual comparativa M1–M10: COMPLETADA. Chromium 67/67, navegación/teclado 105/105, axe sin violaciones y Pages SUCCESS; no se confirman defectos generales de composición.
- Seguimiento Beta no bloqueante: verificar la reproducción de cuatro iframes externos de M7, que aparecen negros en capturas automatizadas aunque tienen title.
- Siguiente tarea ejecutable: MAN-UX-PRESABERES-002, pendiente de QA real de M1; la evidencia Chromium global 47111390734 cubre M1 en 390/1366 y permite cerrar tras comprobar el reporte/capturas correspondientes.
- Después: continuar MAN-UX-INTRO-IMG-001 (resto de trazabilidad visual M1) y las tareas editoriales independientes. MAN-UX-SAFETY-011/P0 y procedimientos sin fuente OEM permanecen bloqueados por su propia dependencia, sin bloquear trabajo UX/editorial seguro.
- Beta con usuarios permanece posterior al despliegue y no es una dependencia de implementación.


## Actualización de prioridades — 2026-12-03 (QA de M1/M3/M5 y dimensiones)
- MAN-UX-PRESABERES-002: COMPLETADA con Chromium M1 390/1366 y revisión visual.
- MAN-UX-TOOLS-MULTIMETER-001: COMPLETADA; ilustración SVG original visible y responsive en M5; image13 con marca de agua excluida.
- MAN-UX-IMG-HEIGHT-002: COMPLETADA; 20 escenarios productivos sin desviaciones de altura de figuras ni dimensiones de iconos.
- MAN-UX-RECEPTION-012: QA responsive/teclado completado; lector de pantalla pendiente, sin bloquear otras tareas.
- Siguiente prioridad ejecutable: MAN-UX-IMG-FLOW-003, revisión semántica individual de las 120 relaciones imagen/contexto extraídas del artefacto Chromium. La implementación JS/CSS no se modifica salvo hallazgo confirmado.
- MAN-UX-SAFETY-011/P0 sigue bloqueada por aprobación OEM/técnica; es independiente del trabajo visual/editorial seguro.


## Actualización de prioridades — 2026-12-03 (flujo visual y estructura)
- MAN-UX-IMG-FLOW-003: COMPLETADA tras revisión de 120 contextos de imagen; sin defectos reproducibles.
- MAN-UX-STRUCTURE-004: COMPLETADA; decisión de secuencia y glosario documentada, navegación 105/105 PASS.
- MAN-UX-NUMBERING-001: COMPLETADA; numeración H1/acordeones y enlaces profundos verificados.
- MAN-UX-SIDEBAR-INTRO-001: COMPLETADA; introducción justificada en escritorio y drawer móvil.
- Siguiente tarea ejecutable: MAN-UX-NAV-INDEX-001, añadir aserción Playwright de retorno desde módulo al índice en escritorio y verificar sidebar visible/TOC cargado. No cambiar código productivo salvo que la prueba revele un defecto.
- MAN-UX-RECEPTION-012 conserva pendiente de lector de pantalla; Beta M7 y OEM/P0 siguen independientes y no bloquean esta tarea.


## MAN-UX-NAV-INDEX-001 — inicio de QA de retorno desktop — 2026-12-03
- La suite actual pasa 105/105 y valida retorno móvil, pero no verifica sidebar tras volver desde un módulo en escritorio.
- Se añade una prueba Playwright específica en scripts/qa/navigation-manual.cjs; no se modificará código productivo.
- Respaldo exacto previo: blob 6fc876b9bd3a50d511445c7ef6483f8e29074a6a.


## Actualización de prioridades — 2026-12-03 (navegación desktop)
- MAN-UX-NAV-INDEX-001: COMPLETADA; navegación 110/110 PASS, sidebar/TOC visibles tras retorno desde M1 en 1366 px.
- MAN-UX-INDICATORS-001: COMPLETADA; EPC M3 y testigo de motor M7 verificados en 390/1366.
- Siguiente tarea: MAN-UX-IMG-LOCK-001, corrección mínima del icono de cierre ausente en M7 §7.2.1 paso 4. Usar PNG original; no modificar contenido técnico.
- axe-core permanece en REVIEW (0 violaciones, 3 incomplete en M7/M8/M10); no declarar cierre de revisión manual de esos nodos.


## MAN-UX-IMG-LOCK-001 — implementación de icono M7 — 2026-12-03
- Cambio mínimo en M7 §7.2.1 paso 4: icono original lock inline después de «Accione el cierre remoto»; alt contextual y clase CSS existente.
- M7 §7.2.2 conserva icono unlock. Sin cambios de texto, procedimientos, mockup o CSS.
- Siguiente: QA Chromium responsive y revisión visual de la captura M7 390/1366.


## Actualización de prioridades — 2026-12-03 (QA M7/M10 y avisos)
- MAN-UX-IMG-LOCK-001 y MAN-UX-PARTV-IMG-006C: COMPLETADAS; lock/unlock, Sleep Mode y testigo motor verificados en M7.
- MAN-UX-WARN-CLASS-002: COMPLETADA; inventario actualizado a 17 cuadros (13 advertencias, 4 notas); iconos correctos.
- MAN-UX-DOC-CONTROL-001: COMPLETADA; M10 §10.5 con cuatro registros y dos columnas; M1 sin tabla histórica.
- MAN-UX-RECEPTION-012: responsive/teclado completados; lector de pantalla en Beta post-despliegue, no bloquea.
- Siguiente tarea ejecutable: MAN-UX-RECEPTION-IMG-009F, añadir acceso al formulario original para ampliar campos pequeños en móvil.
- axe-core: 0 violaciones/0 fatales; REVIEW por tres nodos incomplete, con pruebas manuales listadas en Beta.


## Actualización de prioridades — 2026-12-03 (QA M3/M5)
- MAN-UX-RECEPTION-IMG-009F: COMPLETADA; enlace accesible al WebP original, navigation 115/115, responsive 67/67, axe 0 violaciones.
- MAN-UX-RECEPTION-IMG-009C y 009E: COMPLETADAS por QA visual responsive.
- MAN-UX-IMG-MATRIX-004D: COMPLETADA; infografía en su sección correspondiente.
- MAN-UX-RECEPTION-IMG-009D: QA responsive completado; cotejo de image23/image25 y collages 27–30 pendiente.
- MAN-UX-TOOLS-IMG-001: QA responsive M5 completado; siguiente prioridad: verificar origen/licencia del multímetro y correspondencia relay image8 frente a M7.
- Los documentos fuente añadidos en commit 8279f285 (Dashcam JC371 Manual v2 y GPS Tracker ST, DOCX/PDF) se preservan; revisar su pertinencia sin asumir que sustentan esos assets.


## Actualización de prioridades — 2026-12-03 (auditoría de imágenes M3)
- MAN-EDITORIAL-GPS-COMMANDS-001: COMPLETADA; M1–M10 sin comandos AT/SMS específicos; QA 115/115 navegación, 67/67 responsive, axe 0 violaciones; Pages SUCCESS.
- Siguiente bloque: MAN-IMG-SIZE-ALIGN-001, MAN-IMG-FORM-REPLACE-001, MAN-IMG-HEIGHT-001, MAN-REMOTE-ICON-COPY-001 y MAN-IMG-PAIR-001; auditoría/plan creados antes de editar.
- Las imágenes raster se conservarán sin recorte ni estiramiento; las imágenes de encendido ya comparten alturas CSS 120/100 px y solo requieren prueba.

## Reconciliación de prioridades — 2026-12-07
- La auditoría visual comparativa M1–M12 quedó cerrada observacionalmente en MAN-QA-VISUAL-FUNCIONAL-002; QA-VIS-081–090 se encuentra en la auditoría única. Esta etapa no sustituye la aceptación Beta ni las tareas UX/manuales.
- **P1 añadido:** QA-VIS-090 registra la contradicción de ubicación de Dashcam JC371: texto PDF p.7/Word p.8 «parte inferior central» frente a diagrama de esa página y paso 6 PDF p.9/Word p.10 «parte superior central detrás del retrovisor». No elegir por inferencia; requiere decisión técnica/OEM.
- La prioridad P0 MAN-UX-SAFETY-011 se considera atendida por `Plan_MAN-UX-IGN-SAFE-012.md` (cambio M7 §7.2.3 y QA/Pages SUCCESS); no reabrirla.
- MAN-ELECTRICAL-CONTENT-102 cerró su migración documental segura el 2026-12-05. Las decisiones OEM/medios retenidos siguen como dependencias específicas, no como reapertura de toda la migración.
- Pendientes paralelos que deben reconciliarse en MAN-QA-CORRECTIVO-001: revisión manual de grupos de imágenes (`Plan_MAN-IMG-GROUPS-AUDIT-003.md`); UX013/lector de pantalla y pruebas reales (`Plan_MAN-UX-TEST-086.md`, `Plan_MAN-UX-A11Y-105.md`); privacidad de image11 (`Plan_MAN-UX-RECEPTION-IMG-009-CIERRE-002.md)); estado de MAN-UX-EDT-141; recursos OEM M10 pendientes (`IMAGENES_FALTANTES_MODULOS.md`).
- Los workflows de Pages, validadores HTML/CSS/JS y capturas headless no sustituyen las comprobaciones manuales de navegador, lector de pantalla, privacidad o hardware.
- La priorización del 2026-12-03 se conserva como histórico; esta adenda reconcilia sus tareas contra los planes de cierre y la evidencia más reciente.
