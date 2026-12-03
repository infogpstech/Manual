

### MAN-CP-MAN-UX115-M4-MONITORING-IMPLEMENTED
- Fecha: 2026-12-03. Rama: redesign/manual-ux-2026-11-30.
- Commit documental de inicio: a355a27f578022912ce0de1b8a43124be8b35c3a.
- Se implementa MAN-UX115-M4-MONITORING-01 en modulos/modulo4.html, sección 4.4.6.
- Se documentan remisión de Orden de Trabajo/evidencias por canal autorizado, confirmación de recepción, coordinación con monitoreo, pruebas de funciones instaladas y registro de incidencias.
- Respaldo exacto M4: ff493182d81487365f6f6826bff366ae4ea37e48.
- Comparación contra respaldo y revisión estática preliminar: PASS; el conteo relativo de etiquetas no cambia y los IDs siguen siendo únicos. El archivo base ya tenía una diferencia preexistente en etiquetas p.
- QA Chromium responsive, navegación/teclado, axe-core e inspección de artefactos: PENDIENTE.
- Próximo: revisar workflow disparado por este commit, corregir hallazgos y continuar clasificación de Parte VII/VI.

### MAN-CP-MAN-UX115-M4-MONITORING-QA-COMPLETE
- Fecha: 2026-12-03. Rama: redesign/manual-ux-2026-11-30.
- Commit de implementación: ab23ecb963c200378f8d7c63675ff18cd43097ed.
- MAN-UX115-M4-MONITORING-01 completada en M4 4.4.6.
- Workflow 47096601308 SUCCESS: responsive 63/63, navegación/teclado 105/105, axe 22 escaneos/0 violaciones; M4 sin incomplete en 390/1366. Pages run 47096599254 SUCCESS.
- Capturas M4 móvil/escritorio inspeccionadas sin overflow.
- Reporte axe global REVIEW por iframe cross-origin M7 y un incomplete M10 móvil; lector de pantalla y Beta no ejecutados.
- MAN-UX115 global sigue EN CURSO. Siguiente: cotejar Parte VII 57–134, luego candidatos restantes VI/VII y otras partes.

### MAN-CP-MAN-UX115-POWER-PERIPH-START
- Fecha: 2026-12-03. Rama: redesign/manual-ux-2026-11-30.
- HEAD de inicio: f4f9349924c43782aeaabce01394ef94d48b0bfb.
- MAN-UX115-M4-MONITORING-01 está completada y probada (QA run 47096601308).
- Nueva tarea: MAN-UX115-POWER-PERIPH-01, revisión Parte VII 1–134.
- Hallazgos: falta descripción general de buzzer/sensores de temperatura y combustible en M2; M4 no explicita selección de fuente sin sensores/circuitos críticos ni capacidad suficiente del circuito.
- Respaldos M2/M4: d1c61890d32d340c7894edc1d0590d63b52617bb / 05f9b280b73493a714e48b52605eabcffcd28623.
- Implementar solo contenido general y verificable. Pinouts, colores, compatibilidad/modelos y configuraciones concretas permanecen bloqueados sin documentación OEM exacta. No importar reglas de micrófono 6–16 ni cambiar proceso de batería.
- Próximo: editar M2 2.3.5–2.3.6 y M4 4.1; ejecutar Code Review y QA.

### MAN-CP-MAN-UX115-POWER-PERIPH-IMPLEMENTED
- Fecha: 2026-12-03. Rama: redesign/manual-ux-2026-11-30.
- Commit de inicio: 4620a2ddceeab060d6dbb3825a89b668f64d544a.
- Se implementa MAN-UX115-POWER-PERIPH-01 en M2 2.3.5–2.3.6 y M4 4.1.
- M2: explicación general de buzzer y sensores de temperatura/nivel de combustible; sin pinouts, colores, compatibilidad por modelo ni calibraciones universales.
- M4: criterio para no usar líneas de sensores/circuitos críticos como fuente y comprobar capacidad de circuito según documentación técnica.
- Respaldos M2/M4: d1c61890d32d340c7894edc1d0590d63b52617bb / 05f9b280b73493a714e48b52605eabcffcd28623.
- Code Review estático preliminar PASS. QA Chromium responsive, navegación/teclado, axe-core y Pages pendientes.
- Próximo: validar diff, etiquetas/IDs y ejecutar workflow QA; revisar artefactos antes de cerrar.

### MAN-CP-MAN-UX115-M6-RESTORE-FINISH-START
- Fecha: 2026-12-03. Rama: redesign/manual-ux-2026-11-30.
- Commit previo verificado: 3e17ddf9b3a6d87f6b2cb7020f5852314325eb40.
- MAN-UX115-POWER-PERIPH-01 completada: QA 47097659924 SUCCESS (responsive 63/63, navegación 105/105, axe 22 escaneos/0 violaciones); Pages 47097657166 SUCCESS.
- Nueva tarea: MAN-UX115-M6-RESTORE-FINISH-01, Parte VII bloques 368–486.
- Brechas validadas: retirar fijaciones exclusivas del GPS sin afectar aislamiento/protección original; asegurar conductores y evitar cables expuestos/sueltos/innecesarios; confirmar con monitoreo el retiro del servicio cuando el proceso lo requiera.
- Respaldo exacto M6: 124812e0d48df4da139b7601f4c1dd6f2dc6b7a1.
- Próximo: implementar en M6 6.6, revisar diff/Code Review y ejecutar QA.
- Restricciones: no añadir pasos genéricos de relé/corte, no desconectar batería, no conducir para pruebas, no importar método de localización por botón de pánico ni reglas REC/tiempo no validadas.

### MAN-CP-MAN-UX115-M6-RESTORE-FINISH-IMPLEMENTED
- Fecha: 2026-12-03. Rama: redesign/manual-ux-2026-11-30.
- Commit de auditoría/inicio: 9d1079242f3635eebe9e949de801b972a9ad6ec2.
- Se implementa MAN-UX115-M6-RESTORE-FINISH-01 en M6 6.6.
- Se limita el retiro a fijaciones exclusivas del GPS que no formen parte del aislamiento/protección original; se asegura el cableado original y se comprueba ausencia de cables sueltos, expuestos o innecesarios.
- Se añade confirmación con monitoreo cuando el proceso vigente lo requiera.
- Respaldo M6: 124812e0d48df4da139b7601f4c1dd6f2dc6b7a1.
- Code Review estático preliminar PASS: cambio acotado, IDs únicos y sin cambios relativos de etiquetas.
- QA Chromium responsive, navegación/teclado, axe-core y Pages pendiente.
- Próximo: ejecutar workflow y revisar artefactos antes de cerrar.

### MAN-CP-MAN-UX115-M8-POWER-START
- Fecha: 2026-12-03. Rama: redesign/manual-ux-2026-11-30.
- Commit previo verificado: 4e7400fbfc4a29002284a75be04ca069a193605b.
- MAN-UX115-M6-RESTORE-FINISH-01 completada. QA 47098438059 SUCCESS (responsive 63/63, navegación 105/105, axe 22 escaneos/0 violaciones); Pages 47098435074 SUCCESS.
- Nueva tarea: MAN-UX115-M8-POWER-01, revisión Parte VII 487–660.
- Hallazgo: M8 8.2.1 no contempla interrupción de alimentación como posible causa de ausencia de ubicación.
- Decisión: añadir causa general y derivar la comprobación eléctrica a personal autorizado/procedimiento aprobado, sin reconectar ni manipular conductores durante triage.
- Mantener bloqueados métodos de fusibles/relés, pines, cortes, REC/modelos no validados y reubicación oculta. MAN-UX-SAFETY-011 P0 sigue bloqueada.
- Próximo: respaldar e implementar en M8 8.2.1, Code Review y QA.

### MAN-CP-MAN-UX115-M8-POWER-IMPLEMENTED
- Fecha: 2026-12-03. Rama: redesign/manual-ux-2026-11-30.
- Commit de inicio: 24e75edb90c8cf4140668b86787f26672cd8a85b.
- Se implementa MAN-UX115-M8-POWER-01 en M8 8.2.1.
- Se añade interrupción de alimentación como causa posible de ausencia de ubicación y se deriva la comprobación eléctrica a personal autorizado/procedimiento aprobado, sin reconectar ni manipular conductores durante triage.
- Respaldo M8: f1bdb3292a86b14774ab601f0d1fa37e6bb0036c.
- Code Review estático preliminar PASS; QA Chromium responsive, navegación/teclado, axe-core y Pages pendientes.
- Próximo: ejecutar workflow y revisar artefactos; mantener MAN-UX-SAFETY-011 P0 bloqueada.

### MAN-CP-MAN-UX115-M8-BATTERY-CAUSES-START
- Fecha: 2026-12-03. Rama: redesign/manual-ux-2026-11-30.
- Commit previo verificado: 81ee45ff502419ccc6c3aebcd7aa8d171e801404.
- MAN-UX115-M8-POWER-01 completada. QA 47099228637 SUCCESS (responsive 63/63, navegación 105/105, axe 22 escaneos/0 violaciones); Pages 47099227142 SUCCESS.
- Nueva tarea: MAN-UX115-M8-BATTERY-CAUSES-01, revisión Parte VII 856–924.
- Se añade un resumen breve de causas alternativas de descarga de batería, sin métodos de medición ni intervención eléctrica.
- Respaldo M8: pendiente de crear antes de editar.
- No importar valores de mA/voltaje, alternador, multímetro, pinza, desconexión de batería ni comparación GPS conectado/desconectado. Bloque 894 permanece bloqueado.
- Próximo: respaldar M8, implementar párrafo en 8.3, Code Review y QA.

### MAN-CP-MAN-UX115-M8-BATTERY-CAUSES-IMPLEMENTED
- Fecha: 2026-12-03. Rama: redesign/manual-ux-2026-11-30.
- Commit de inicio: eb714e56cfbf5a53fe4515983545784462bc4044.
- Se implementa MAN-UX115-M8-BATTERY-CAUSES-01 en M8 8.3.
- Se describen causas alternativas generales de descarga y se evita atribuir automáticamente la falla al GPS.
- Respaldo M8: 68a9233af7265ae80a1127e831520446c5fca9df.
- No se añadieron métodos de medición, valores, procedimientos de alternador, pinza, multímetro, desconexión de batería ni comparación GPS conectado/desconectado.
- Code Review estático preliminar PASS; QA Chromium responsive, navegación/teclado, axe-core y Pages pendientes.
- Próximo: ejecutar workflow y revisar artefactos.

### MAN-CP-MAN-UX115-CLASSIFICATION-COMPLETE
- Fecha: 2026-12-03. Rama: redesign/manual-ux-2026-11-30.
- HEAD antes del cierre documental: cc07c1cffa99626feba71e2dae1728f53d580516.
- Clasificación humana Parte VI 1–142 y Parte VII 1–924: COMPLETADA.
- Mejoras seguras implementadas: M4 4.4.6; M2 2.3.5–2.3.6; M4 4.1; M6 6.6; M8 8.2.1 y 8.3.
- QA final del commit cc07c1c: run 47099955964 SUCCESS (responsive 63/63, navegación 105/105, axe 22 escaneos/0 violaciones); M8 sin incomplete en 390/1366. Pages run 47099954584 SUCCESS.
- Los cinco commits productivos pasaron workflows Chromium, navegación/teclado, axe y Pages.
- axe global REVIEW por iframe M7 y un incomplete M10 móvil; lector de pantalla y Beta real no ejecutados.
- No existe lista de pruebas Beta en el repositorio. README.md no existe; README.txt fue leído.
- MAN-UX115: clasificación/implementación segura completadas; Beta manual pendiente. MAN-UX-SAFETY-011 P0 y procedimientos/pinouts/mediciones sin ficha OEM siguen bloqueados.
- main no modificada. Todos los commits de esta continuación incluyeron checkpoint.md; se mantienen 30 registros recientes y se archiva el más antiguo.

### MAN-CP-MAN-UX115-REGISTER-CLEANUP
- Fecha: 2026-12-03. Rama: redesign/manual-ux-2026-11-30.
- HEAD antes de limpieza documental: 50032fa3e08ed9e70729915a4ce4130be1cf0480.
- Se corrige el estado específico de MAN-UX115-M8-BATTERY-CAUSES-01: COMPLETADA.
- Commit productivo cc07c1cffa99626feba71e2dae1728f53d580516; QA 47099955964 SUCCESS (63/63 responsive, 105/105 navegación, axe 22/0, M8 sin incomplete); Pages 47099954584 SUCCESS.
- Se mantiene MAN-UX115 en estado de clasificación/implementación segura completadas, con Beta manual pendiente por ausencia de lista de pruebas y testers.
- main permanece sin modificaciones.

### MAN-CP-MAN-UX110-111-M3-CHROMIUM-START
- Fecha: 2026-12-03. Rama: redesign/manual-ux-2026-11-30.
- HEAD de inicio verificado: cdd106cb5b648cf937d66bdfc7f503ad498e1f8f.
- Se inicia cierre visual del mockup M3 (MAN-UX110/111-M3-CHROMIUM-01).
- Auditoría confirma 36 imágenes en M3 productivo frente a 33 en mockup; faltan tres avisos con iconos.
- QA Chromium ya cubre 10 mockups × 4 viewports; ampliar asserts de avisos, iconos, correspondencia y alineación M3.
- No modificar M3 productivo ni procedimientos técnicos.
- Beta se registra como validación post-despliegue no bloqueante.
- Siguiente: respaldo exacto de mockup/script, implementar, ejecutar workflow y revisar capturas.

### MAN-CP-MAN-UX110-111-M3-CHROMIUM-IMPLEMENTED
- Fecha: 2026-12-03. Rama: redesign/manual-ux-2026-11-30.
- Commit documental de inicio: ac38ac5f5b72868656c22b942c9ded776022a32c.
- Mockup M3 actualizado con 3 avisos omitidos y sus iconos decorativos; total de imágenes 36.
- QA visual ampliado: aserciones de 3 avisos, iconos 34×34, alineación, centrado y overflow en cuatro viewports.
- Respaldos exactos: mockup 9ef3300ff7271484a02cf74a49802178416ff783; script 2481e380c1c0eaf5accbfb59e269f936154ab53f.
- HTML productivo M3 sin modificaciones.
- Pendiente: ejecutar workflow Chromium y revisar capturas/reporte; Beta queda como seguimiento post-despliegue no bloqueante.

### MAN-CP-MAN-UX110-111-M3-CHROMIUM-QA-ITERATION
- Fecha: 2026-12-03. Rama: redesign/manual-ux-2026-11-30.
- HEAD previo: 76aa17974c84425e8a79d4d11fba68e690365d4a.
- Run 47102387912: axe PASS, navegación PASS, responsive FAIL por 4 falsos positivos idénticos en M3 (iconos de control remoto inline medidos como imágenes independientes).
- M3: 36 imágenes cargadas, 0 rotas, 0 alt ausentes; 3 avisos con iconos 34×34; sin overflow en 360/390/768/1366.
- Capturas M3 móvil/escritorio inspeccionadas; composición correcta. El fallo no corresponde a defecto visual, sino al selector de QA.
- Script respaldado: 3bd2335760588748a88a5a5c735df9820f6fd8ef. Se excluyen iconos inline/decorativos del centrado de figuras; se mantiene control específico de avisos.
- Próximo: ejecutar de nuevo workflow Chromium completo y revisar artefactos.

### MAN-CP-MAN-UX114-117-M8-TABLE-START
- Fecha: 2026-12-03. Rama: redesign/manual-ux-2026-11-30.
- HEAD previo: 51a37ef7d06c6a1812832355eba5fc0240e8d0fa.
- MAN-UX110/111-M3-CHROMIUM-01 cerrada: QA run 47103048251 SUCCESS (63/63 responsive, 105/105 navegación, axe 22/0); Pages 47103045431 SUCCESS.
- Se inicia MAN-UX114/117-M8-TABLE-01: la tabla M8 8.1.2 carece del wrapper desplazable usado por M10 y queda demasiado estrecha en móvil.
- Alcance: envolver tabla M8 con .table-scroll.table-scroll--wide, role region, aria-label y tabindex 0; conservar intacto el contenido de celdas.
- QA: probar M8/M10 en Chromium 390/1366; verificar scroll interno, teclado y ausencia de overflow de página.
- Beta posterior al despliegue es no bloqueante. MAN-UX-SAFETY-011 P0 queda aislada del trabajo visual/editorial.
- Próximo: respaldar M8 y script, implementar, Code Review y QA.

### MAN-CP-MAN-UX114-117-M8-TABLE-IMPLEMENTED
- Fecha: 2026-12-03. Rama: redesign/manual-ux-2026-11-30.
- Commit de inicio: 1b55f856656e8c07dc076b83fef95c244e724657.
- MAN-UX114/117-M8-TABLE-01 implementada en M8 8.1.2 con wrapper accesible y desplazamiento horizontal interno.
- Tabla mantiene 8 filas × 2 columnas; M10 referencia mantiene 4 × 2.
- QA mide scroll, overflow de página, role/label/tabindex y foco por teclado.
- Respaldos: M8 4e960b9956eff66b37b9257403ce4f460553e5e0; QA 54695a79c0673b87b06d9cfcb47038c7091bf7ed.
- Code Review estático preliminar PASS; QA Chromium y Pages pendientes.
- Próximo: ejecutar workflow, inspeccionar capturas M8 móvil/escritorio y revisar resultados.

### MAN-CP-MAN-UX-AUD-128-M5-FIGURE-START
- Fecha: 2026-12-03. Rama: redesign/manual-ux-2026-11-30.
- HEAD previo: cafadc5c00411426e9018d4e527ce6d81069d112.
- MAN-UX114/117-M8-TABLE-01 COMPLETADA: QA 47104311419 PASS (63/63); M8 8×2 y M10 4×2, scroll interno accesible a 390 px, ancho natural a 1366 px, sin overflow de página. Pages 47104308657 SUCCESS.
- Siguiente MAN-UX-AUD-128-M5-COAXIAL-FIGURE-01: M5 tiene texto de cable coaxial/fibra, pero falta el diagrama comparativo de fuente PDF p.35.
- PDF fuente blob 2fb4f9e24421a53108803d5e1a4c140c560a8def verificado idéntico al usado por extracción run 47031072302.
- Higiene/limpieza ya cubiertas en M4 4.4.5 y M6 6.4. No duplicar.
- Métodos de medición por brillo/probador incandescente no se importan sin validación técnica específica.
- Próximo: añadir figura fuente a assets, insertarla en M5 con alt/pie, QA Chromium y Pages.

### MAN-CP-MAN-UX-AUD-128-M5-FIGURE-IMPLEMENTED
- Fecha: 2026-12-03. Rama: redesign/manual-ux-2026-11-30.
- Commit de inicio: 3d9afae4c84d93bbbd1da9340e57d877f197252c.
- M5 respaldado: 4567cf12684361ed6737a382c11ee020ae505a16.
- Se añade el diagrama comparativo coaxial/fibra extraído de la fuente PDF p.35 como assets/images/m5_cable_coaxial_fibra_optica.webp.
- M5 incorpora figura con alt y pie; texto técnico/advertencias preservados.
- QA Chromium y Pages pendientes.
- Próximo: ejecutar workflow visual, inspeccionar M5 en 360/390/768/1366 y corregir incidencias reales.

### MAN-CP-MAN-UX-AUD-128-M5-MOCKUP-QA
- Fecha: 2026-12-03. Rama: redesign/manual-ux-2026-11-30.
- Commit productivo inicial: 708a80b1c80b12c096aa446690338fdb9e354862.
- Se amplía mockup M5 con diagrama comparativo coaxial/fibra y QA Chromium específico para imagen, alt y pie tanto en mockup como en producción.
- Respaldos mockup/script: 3c42a233004870e362c107d947f769629290f8e4 / 75b6b7705963fa01d8096a44435fb868f52ca783.
- La primera ejecución QA del commit productivo está en curso; la nueva ejecución tras este commit validará la versión completa.
- Próximo: ejecutar workflow y revisar capturas M5 390/1366, reporte y Pages.

### MAN-CP-MAN-UX-AUD-128-M5-CHROMIUM-CLOSED
- Fecha: 2026-12-03. Rama: redesign/manual-ux-2026-11-30.
- HEAD verificado: b212d4235b010193bb72d89ed4d2509634afdebf.
- MAN-UX-AUD-128 M5 figura coaxial/fibra: COMPLETADA.
- Run Chromium 47107004183 SUCCESS: responsive 63 ejecuciones, 0 fallos; navegación/teclado SUCCESS; axe-core SUCCESS.
- Artefacto visual 15718637957 inspeccionado: mockup M5 móvil 390 y escritorio 1366; diagrama presente, cargado, con alt y pie. El detalle del diagrama es legible en ambas vistas y no hay overflow.
- QA específico confirmó 28 imágenes mockup M5, 33 imágenes en M5 productivo, 0 rotas y 0 alt ausentes; figura única en ambos contextos.
- No se importan métodos de medición/voltaje sin validación OEM.
- Siguiente: MAN-UX-AUD-039 rutas de imágenes de presentaciones, reforzar QA Chromium de las dos páginas.

### MAN-CP-MAN-UX-AUD-039-PRESENTATIONS-QA-START
- Fecha: 2026-12-03. Rama: redesign/manual-ux-2026-11-30.
- Las 13 referencias img de Capacitacion_Tecnica_GPS.html (11) y Plantilla.html (2) ya apuntan a ../assets/images/; no cambiar rutas correctas.
- Se respaldan ambos HTML y scripts/qa/visual-manual.cjs.
- Se amplía QA Chromium para cargar ambas presentaciones a 390 y 1366 px, comprobar HTTP, cantidad de imágenes, carga real, alt y overflow; guardar capturas.
- Beta posterior al despliegue no bloquea. Siguiente tras cierre: MAN-UX-AUD-040, revisar glosario M1 contra fuente legible antes de tocar definiciones o términos.

### MAN-CP-MAN-UX-AUD-039-PRESENTATIONS-QA-CLOSED
- Fecha: 2026-12-03. Rama: redesign/manual-ux-2026-11-30.
- Commit QA: 2de67d0895698333006003a573df17a57d08ffe1.
- Run Chromium 47108360094 SUCCESS: 67 ejecuciones, 0 incidencias; responsive, axe-core y navegación/teclado SUCCESS.
- Pages build/deploy run 47108357506 SUCCESS.
- Presentaciones verificadas: Capacitación 11/11 imágenes cargadas; Plantilla 2/2; 0 imágenes rotas, 0 alt ausentes y sin overflow a 390/1366.
- Artefacto visual 15719253558 inspeccionado; capturas móvil/escritorio revisadas.
- Las 13 rutas ya estaban correctas en HEAD; no se alteró markup.
- MAN-UX-AUD-039 COMPLETADA. Beta post-despliegue no bloquea.
- Próximo: MAN-UX114/117, inspección visual comparativa de M1–M10 con artefactos Chromium; corregir solo incidencias confirmadas.

### MAN-CP-MAN-UX-AUD-040-STALE-REVIEW-START
- Fecha: 2026-12-03. Rama: redesign/manual-ux-2026-11-30.
- Se reabre el registro histórico de glosario M1 para verificar vigencia.
- El M1 actual no contiene acordeón/heading «Glosario de Términos y Conceptos Claves» ni entrada con la errata «aLTErnativo»; su estructura actual presenta Introducción, Presaberes, Fundamentos de Electrónica Vehicular y Conocimientos/Habilidades.
- No se reintroduce un glosario ni se modifican definiciones sin fuente aprobada; el hallazgo puede quedar superseded si se confirma que no aplica a la versión actual.

### MAN-CP-MAN-UX114-117-AXE-TABLE-CONTRAST-START
- Fecha: 2026-12-03. Rama: redesign/manual-ux-2026-11-30.
- HEAD base: c5bbe3c249fbb89e236b47e563dda6999b447049.
- Revisión visual Chromium de mockups M1–M10 y páginas productivas M1–M10: no se detectan overflow global ni imágenes rotas en QA 47108360094.
- axe run 47108360094: 0 violaciones, pero incomplete en M7 (4 iframes externos sin posibilidad de análisis cross-origin), M8 móvil y M10 móvil (contraste no determinable por celdas parcialmente recortadas dentro de wrappers desplazables).
- M7 iframes tienen title; el análisis interno del contenido externo no se puede hacer desde el origen del manual.
- Se inicia MAN-UX114/117-AXE-TABLE-CONTRAST: añadir verificación explícita de contraste computado para las celdas M8/M10, sin retirar scroll accesible ni cambiar contenido.
- Umbral WCAG AA para texto normal: 4.5:1; verificar 18 celdas M8 y 10 celdas M10 en móvil/escritorio.
- Beta posterior al despliegue no bloquea.

### MAN-CP-MAN-UX114-117-AXE-CONTRAST-PARSER-FIX
- Fecha: 2026-12-03. Rama: redesign/manual-ux-2026-11-30.
- En revisión del script instrumentado se detectó doble escape en el patrón de parseo rgb/rgba antes de completar la primera ejecución.
- Se corrige el regex para reconocer colores computados Chromium; no cambia HTML/CSS productivo ni el criterio WCAG 4.5:1.
- Se conserva el respaldo original del script en el registro previo.
- Ejecutar el workflow de nuevo sobre este commit y revisar reporte/artefactos.

### MAN-CP-MAN-UX114-117-AXE-MARKDOWN-FIX
- Fecha: 2026-12-03. Rama: redesign/manual-ux-2026-11-30.
- El primer run del script instrumentado falló antes de ejecutar axe por un error de sintaxis en la lista Markdown del reporte.
- Se corrige el literal de salto de sección; el parser RGB/RGBA ya está corregido en el commit anterior.
- No cambia código productivo ni el umbral 4.5:1.
- Reejecutar QA Chromium y revisar resultados del nuevo commit.

### MAN-CP-MAN-UX114-117-AXE-TABLE-CONTRAST-CLOSED
- Fecha: 2026-12-03. Rama: redesign/manual-ux-2026-11-30.
- Commit QA final: 6640f32c2a00f31432b1b41bead9c70f3aea2a94.
- Run 47109886548 SUCCESS: axe-core SUCCESS, Chromium responsive 67/67 PASS, navegación/teclado 105/105 PASS; Pages 47109885247 SUCCESS.
- Verificación explícita de contraste: M8 18/18 celdas y M10 10/10 celdas en 390/1366; contraste mínimo observado 13.57:1, máximo reportado 14.82:1, umbral 4.5:1.
- M8/M10 conservan scroll horizontal accesible. El incomplete axe en móvil se mantiene documentado como limitación del algoritmo por celdas recortadas; la medición independiente confirma contraste sobrado.
- M7: cuatro iframes externos con title, axe incomplete por contenido cross-origin no inspeccionable desde el origen.
- No se modificó HTML/CSS productivo.
- Subtarea de contraste completada; MAN-UX114/117 global sigue abierta para revisión visual final y cualquier incidencia confirmada.

### MAN-CP-MAN-UX114-117-TABLE-SCROLL-HINT-START
- Fecha: 2026-12-03. Rama: redesign/manual-ux-2026-11-30.
- HEAD base: 3d5d785de78ced916a1e430dbb25c0a8b2bafccf.
- Capturas Chromium M8/M10 móvil: las tablas se desplazan y son accesibles, pero las columnas fuera de pantalla no muestran indicación visual.
- Respaldos: M8 518916cbf7e0ee4b8055567840078125fd144e08; M10 345b86c17f943a246e343353aeeb63ba993d48ef; CSS 1fe6bfe51447f74a161fc38da9efc627e6fd5167; mockup M8 3a90a0c2bc580c8eb4ddbc8700e68853005e9623; mockup M10 565a2dcfab9461707e58200db3c712ce3e49d6db; QA 00bf4b7eea40aa27871f4027d097c1cd4b8cddb0.
- Se añade texto de ayuda debajo de ambas tablas en producción y mockups, visible solo en móvil; QA valida 390/1366.
- No se cambia contenido, ancho, scroll, contraste ni navegación por teclado.
- Ejecutar QA Chromium y revisar capturas.

### MAN-CP-MAN-UX114-117-TABLE-SCROLL-HINT-CLOSED
- Fecha: 2026-12-03. Rama: redesign/manual-ux-2026-11-30.
- Commit implementación/QA: 00ccd61b8a5c967931a6246a62ae12994a96fb6a.
- QA Chromium run 47111390734 SUCCESS: 67 ejecuciones/0 incidencias; navegación/teclado 105/105 PASS; axe-core SUCCESS; Pages run 47111388237 SUCCESS.
- M8/M10 producción y mockups: indicación visible a 360/390 px, oculta a 768/1366 px; sin overflow ni regresiones.
- Capturas M8/M10 móvil inspeccionadas: texto bajo la tabla, alineado a la derecha, legible y sin superponer contenido.
- Se mantiene scroll horizontal y foco accesible; no se modifica el contenido de las tablas ni el contraste.
- Subtarea completada. Continuar inspección visual global M1–M10 MAN-UX114/117.


### MAN-CP-MAN-UX114-117-VISUAL-CLOSE
- Fecha: 2026-12-03. Rama: `redesign/manual-ux-2026-11-30`.
- HEAD base: `98eba40cfd1dc2fcd06c37430ee015c5dee11f51`; commit de cierre documental pendiente de publicar en esta actualización.
- MAN-UX114/117 inspección visual global M1–M10: COMPLETADA con Chromium run 47111390734, artefacto 15722008638.
- Responsive 67/67 PASS; navegación/teclado 105/105 PASS; axe sin violaciones; Pages run 47111388237 SUCCESS.
- Se revisaron mockups y páginas productivas M1–M10 a 390/1366 px. No hay defectos generales confirmados, imágenes rotas, alt ausentes, overflow ni errores JS/locales; no se requieren cambios de código.
- M7 conserva cuatro iframes externos titulados que aparecen negros en las capturas automatizadas; comprobar carga y reproducción en la lista Beta posterior al despliegue, sin bloquear desarrollo.
- Se corrigió el falso positivo visual inicial de M2–M5: el ancho aparente provenía de la escala del visor, no de CSS.
- Siguiente etapa independiente: MAN-UX-PRESABERES-002, ejecutar/cerrar QA real de M1 con evidencia del run global; después continuar MAN-UX-INTRO-IMG-001 y su matriz de imágenes. Los bloqueos OEM/P0 permanecen separados y no detienen estas tareas.
- `main` no se modifica.


### MAN-CP-MAN-UX-PRESABERES-002-TOOLS-IMG-HEIGHT-CLOSE
- Fecha: 2026-12-03. Rama: `redesign/manual-ux-2026-11-30`.
- HEAD base: `3fe3a6914d8c27cb51778c5e1f3f419521da255e`; evidencia Chromium run 47111390734, artefacto 15722008638.
- MAN-UX-PRESABERES-002: COMPLETADA; M1 390/1366 HTTP 200, cuatro apartados 1.1.1–1.1.4 en orden, sin overflow, imágenes rotas, alt ausentes ni errores JS.
- MAN-UX-TOOLS-MULTIMETER-001: COMPLETADA; SVG original de multímetro visible en M5 390/1366, sin imágenes rotas, alt ausentes ni overflow. La foto image13 con marca de agua queda excluida.
- MAN-UX-IMG-HEIGHT-002: COMPLETADA; 20 escenarios M1–M10 × 390/1366 con cero desviaciones de altura editorial 260 px, warning 34×34 px o remote icon 24 px.
- MAN-UX-RECEPTION-012: QA responsive/teclado PASS en M3; lector de pantalla pendiente, no se declara cierre integral.
- Próxima tarea: MAN-UX-IMG-FLOW-003, revisión semántica individual de imágenes y su contexto. El artefacto registra 120 contextos; no se detectan gaps negativos ni solapamientos generales. No modificar código hasta hallar un defecto concreto.
- `main` permanece intacta.


### MAN-CP-MAN-UX-IMG-FLOW-STRUCTURE-NAV-CLOSE
- Fecha: 2026-12-03. Rama: redesign/manual-ux-2026-11-30.
- HEAD base: 6b52a4af4d6ae667d9c995e7969882033335ddb5.
- MAN-UX-IMG-FLOW-003: COMPLETADA tras revisar 120 contextos de imagen y capturas M1–M10 móvil/escritorio; cero gaps negativos/solapamientos; sin cambios JS/CSS.
- MAN-UX-STRUCTURE-004: COMPLETADA; decisión M1–M10/glosario conservada; navegación Chromium 105/105 PASS.
- MAN-UX-NUMBERING-001: COMPLETADA; H1 1–10 y prefijos de acordeones verificados; deep links 10/10.
- MAN-UX-SIDEBAR-INTRO-001: COMPLETADA; introducción justificada en escritorio y drawer móvil.
- MAN-UX-NAV-INDEX-001: sigue abierta; falta prueba explícita de retorno al índice en escritorio con sidebar visible. Se añade test Playwright dedicado, sin cambios productivos.
- Próximo: ampliar scripts/qa/navigation-manual.cjs, respaldar blob original y ejecutar el workflow por push en la rama de trabajo.
- main no se modifica.


### MAN-CP-MAN-UX-NAV-INDEX-001-START
- Fecha: 2026-12-03. Rama: redesign/manual-ux-2026-11-30.
- HEAD inicial: 0b133f07039dabf344897ab3bc60d8a324054b0b.
- Tarea atómica: añadir aserción de retorno desde M1 al índice en viewport 1366 y verificar sidebar visible, TOC cargado (10 grupos) y ausencia de errores JS.
- QA previo: navigation run 47111390734 PASS 105/105; el retorno está cubierto en móvil, pero no en escritorio.
- Respaldo exacto de scripts/qa/navigation-manual.cjs: blob 6fc876b9bd3a50d511445c7ef6483f8e29074a6a.
- Plan: añadir solo el caso Playwright desktop, conservar todas las pruebas existentes y ejecutar el workflow por push.
- No modificar código productivo ni main.

| 2026-12-03 | scripts/qa/navigation-manual.cjs, documentos/gestion/Tareas_activas_21.md, Plan_implementacion_MAN-UX-NAV-INDEX-001-QA.md, Auditoría.md, checkpoint.md | MAN-UX-NAV-INDEX-001 | Se agrega test Playwright de retorno desktop a index.html; se valida sidebar visible y TOC cargado; sin cambios productivos. |


### MAN-CP-MAN-UX-NAV-INDEX-001-CLOSE-IMG-LOCK-START
- Fecha: 2026-12-03. HEAD QA: c2dd705b2571ac9d313a7f7ca219f1fb1695cf01.
- MAN-UX-NAV-INDEX-001: COMPLETADA; Chromium run 47120405152 navigation 110/110; sidebar visible tras retorno desktop, TOC 10 grupos/60 enlaces, sin overflow ni errores JS.
- QA adicional: responsive 67/67 PASS; Pages run 47120403215 SUCCESS; axe 0 violaciones/0 fatales, estado REVIEW por tres nodos incomplete (M7 iframe, M8/M10 tablas).
- MAN-UX-INDICATORS-001: COMPLETADA; EPC M3 y testigo de motor M7 visibles y contextualizados.
- Próxima: MAN-UX-IMG-LOCK-001. Omisión confirmada en M7 §7.2.1 paso 4: falta icono lock después de «Accione el cierre remoto»; mockup M7 sí lo incluye y M7 §7.2.2 ya tiene unlock.
- Respaldo M7: blob 1f5a34cc3cefe10ab0b044b89ae8c2e44e1da971. Asset lock: blob 3fddedb439eec12475725e66aa8ce292cfea5b01; asset unlock: blob 1ef42c5543ada7d9be67a98716709639e3c96e12.
- Cambio mínimo inline autorizado; no alterar texto ni procedimientos técnicos. main no se modifica.


### MAN-CP-MAN-UX-IMG-LOCK-001-IMPLEMENTED
- Fecha: 2026-12-03. Rama: redesign/manual-ux-2026-11-30.
- M7 respaldo previo: blob 1f5a34cc3cefe10ab0b044b89ae8c2e44e1da971.
- Se inserta el PNG original lock en M7 §7.2.1 paso 4, inmediatamente después de «Accione el cierre remoto»; alt contextual y clase remote-control-icon.
- M7 §7.2.2 conserva el PNG unlock. No se altera contenido técnico, CSS ni mockup.
- QA estático inicial: 1 referencia lock, 1 referencia unlock, ambos alt presentes y clase CSS remote-control-icon existente.
- Próximo: revisar diff, ejecutar Chromium responsive y comprobar 390/1366, carga de ambas imágenes y ausencia de overflow.


### MAN-CP-MAN-UX-IMG-LOCK-WARN-DOC-CONTROL-CLOSE
- Fecha: 2026-12-03. Rama: redesign/manual-ux-2026-11-30.
- HEAD QA: 69525b2aa1362fb398ba0f1a6dc746f7f6afe37e; Chromium run 47121400697; artefacto visual 15730456591; nav 15730086715; a11y 15730492337.
- M7 lock/unlock: COMPLETADO; ambos PNG originales visibles en sus acciones a 390/1366; 0 imágenes rotas, alt ausentes u overflow.
- MAN-UX-PARTV-IMG-006C: COMPLETADA; recursos Sleep Mode y testigo motor visibles.
- MAN-UX-WARN-CLASS-002: COMPLETADA; 17 cuadros (13 advertencias, 4 notas), cero desajustes de icono.
- MAN-UX-DOC-CONTROL-001: COMPLETADA; tabla M10 de 4 registros/2 columnas, sin fecha/autor; M1 sin tabla histórica.
- MAN-UX-RECEPTION-012: responsive/teclado completados; screen reader movido a Beta post-despliegue, no bloquea.
- MAN-UX-INDICATORS-001: COMPLETADA CON LIMITACIÓN; sin fuente EPC dedicada, no se inventa ni se equipara con Check Engine.
- Workflow: responsive 67/67 PASS; navigation 110/110 PASS; Pages 47121400273 SUCCESS. axe 0 violaciones/0 fatales, estado REVIEW por 3 incomplete (iframes M7, tablas M8/M10); se registran pruebas Beta.
- Siguiente tarea: MAN-UX-RECEPTION-IMG-009F, mejorar legibilidad del formulario de recepción en móvil con enlace a recurso original.
- M3 respaldo: blob 346443f3b66d5a981fe65b30f7b9004f885bc64a. main no se modifica.


### MAN-CP-MAN-UX-IMG-LOCK-WARN-DOC-CONTROL-CLOSE
- Fecha: 2026-12-03. Rama: redesign/manual-ux-2026-11-30.
- HEAD QA: 69525b2aa1362fb398ba0f1a6dc746f7f6afe37e; Chromium run 47121400697; artefacto visual 15730456591; nav 15730086715; a11y 15730492337.
- M7 lock/unlock: COMPLETADO; ambos PNG originales visibles en sus acciones a 390/1366; 0 imágenes rotas, alt ausentes u overflow.
- MAN-UX-PARTV-IMG-006C: COMPLETADA; recursos Sleep Mode y testigo motor visibles.
- MAN-UX-WARN-CLASS-002: COMPLETADA; 17 cuadros (13 advertencias, 4 notas), cero desajustes de icono.
- MAN-UX-DOC-CONTROL-001: COMPLETADA; tabla M10 de 4 registros/2 columnas, sin fecha/autor; M1 sin tabla histórica.
- MAN-UX-RECEPTION-012: responsive/teclado completados; screen reader movido a Beta post-despliegue, no bloquea.
- MAN-UX-INDICATORS-001: COMPLETADA CON LIMITACIÓN; sin fuente EPC dedicada, no se inventa ni se equipara con Check Engine.
- Workflow: responsive 67/67 PASS; navigation 110/110 PASS; Pages 47121400273 SUCCESS. axe 0 violaciones/0 fatales, estado REVIEW por 3 incomplete (iframes M7, tablas M8/M10); se registran pruebas Beta.
- Siguiente tarea: MAN-UX-RECEPTION-IMG-009F, mejorar legibilidad del formulario de recepción en móvil con enlace a recurso original.
- M3 respaldo: blob 346443f3b66d5a981fe65b30f7b9004f885bc64a. main no se modifica.


### MAN-CP-MAN-UX-RECEPTION-IMG-009F-START
- Fecha: 2026-12-03. Rama: redesign/manual-ux-2026-11-30.
- HEAD inicial: aa808af4e1d3251b0f78d14d9691ce23ae72bb10.
- Hallazgo: el formulario assets/images/m3_formato_orden_trabajo_recepcion.webp (1200×1031) se renderiza a 308×265 px en viewport 390; los campos pequeños pierden legibilidad en la vista previa.
- Respaldo exacto de modulos/modulo3.html: blob 346443f3b66d5a981fe65b30f7b9004f885bc64a.
- Cambio propuesto: añadir enlace accesible «Ver formulario ampliado» al WebP original en pestaña nueva; conservar la vista previa y no editar/redibujar el formulario.
- Aceptación: href original, target seguro, popup HTTP 200, foco teclado, M3 390/1366 sin overflow ni errores; sin cambios de contenido técnico.
- Beta de lector de pantalla M3 y tablas M8/M10 permanece posterior al despliegue, no bloquea.


### MAN-CP-MAN-RECEPTION-IMG-009F-START
- Fecha: 2026-12-03. HEAD inicial: a7dfb34daf20c79e443a1f31ef8151695293c204.
- Respaldo M3: blob 346443f3b66d5a981fe65b30f7b9004f885bc64a.
- Se inicia mejora de legibilidad del formulario de orden de trabajo en móvil mediante enlace al recurso original, sin modificar el contenido ni el archivo de imagen.
- Siguiente: inspeccionar CSS del contenedor, añadir enlace accesible y test Playwright de popup/HTTP 200; luego Chromium responsive y checkpoint de cierre.


### MAN-CP-MAN-UX-RECEPTION-IMG-009F-IMPLEMENTED
- Fecha: 2026-12-03. HEAD base de implementación: 9addf860d3b6b7ea6c9bb381eff30fe6ae7ec978.
- M3 previo: blob 346443f3b66d5a981fe65b30f7b9004f885bc64a. Se añade enlace accesible «Ver formulario ampliado» al mismo WebP original, target=_blank, rel=noopener noreferrer y aria-label.
- Navigation script previo: blob af219ab22cced139d88d802169071763f5f5b032. Se agregan pruebas Playwright de enlace, atributos y popup con imagen original 1200×1031.
- No se modifica el formulario, el texto técnico ni el asset. QA automático pendiente.


### MAN-CP-MAN-UX-RECEPTION-IMG-009F-AXE-FIX-START
- Fecha: 2026-12-03. HEAD de inicio: 8279f28588757f0801a270265d0db90e14973d97.
- M3 respaldo: blob 85a70a233bb11c0ed68ca42606d6e1a406c7288c; navigation-manual.cjs respaldo: blob df14e15148b60b40c1a4941fb41369f695b1f9d9.
- Run 47123754804: navigation 115/115 PASS; responsive 67/67 PASS; axe FAIL por dos violaciones serias label-content-name-mismatch en M3 (390/1366), atribuibles al aria-label que no contiene el texto visible.
- Acción: eliminar aria-label redundante, mantener «Ver formulario ampliado» como nombre accesible nativo y adaptar la aserción Playwright. No tocar asset ni contenido técnico.
- Se preservan los cuatro documentos fuente añadidos en commit 8279f285 (Dashcam JC371 Manual v2 y GPS Tracker ST, DOCX/PDF).


### MAN-CP-MAN-UX-RECEPTION-IMG-009F-AXE-FIX-IMPLEMENTED
- Fecha: 2026-12-03. HEAD base: 24b673c9747d480264f9dc94901ead4102fb63d5.
- M3 previo con aria-label: blob 85a70a233bb11c0ed68ca42606d6e1a406c7288c; script previo: df14e15148b60b40c1a4941fb41369f695b1f9d9.
- Se elimina aria-label redundante del enlace «Ver formulario ampliado»; el texto visible es el nombre accesible nativo.
- Se refuerza la prueba de visibilidad efectiva y coherencia entre texto visible/nombre accesible, manteniendo popup y verificación del WebP original.
- Sin cambios al formulario, asset ni contenido técnico. Nueva ejecución QA pendiente.


### MAN-CP-MAN-UX-RECEPTION-IMG-009F-CLOSE
- Fecha: 2026-12-03. Commit de corrección: b52b4d71d1ea1fa0a97057bb075a50bd07480804.
- Navigation run 47125309976: 115/115 PASS; popup del WebP original 1200×1031; texto visible usado como nombre accesible nativo.
- Responsive run: 67/67 PASS; 0 imágenes rotas, alt ausentes, overflow o errores JS/consola.
- axe-core: 0 violaciones/0 críticas/serias; REVIEW por 3 incomplete (M7 iframes, M8/M10 tablas), con Beta manual no bloqueante.
- Pages run 47125307949 SUCCESS. MAN-UX-RECEPTION-IMG-009F COMPLETADA.
- Próxima etapa: QA visual de los recursos M3 image14/image15, image17, image18/image21 e imágenes de seguridad/encendido; M5 herramientas. No modificar contenido si no se detecta incidencia.


### MAN-CP-M3-M5-QA-AND-TOOLS-AUDIT-NEXT
- Fecha: 2026-12-03. HEAD de QA: b52b4d71d1ea1fa0a97057bb075a50bd07480804; run 47125309976; artifacts visual 15731514925, navigation 15731014599, accessibility 15731109945; Pages 47125307949 SUCCESS.
- M3 009C, 009E y IMG-MATRIX-004D: COMPLETADAS por QA visual responsive; M3 009D queda parcialmente abierta por cotejo de image23/image25 y collages 27–30.
- M5 TOOLS-IMG-001: responsive PASS; pendiente auditoría de origen/licencia del multímetro y correspondencia relay image8 vs M7.
- Próxima tarea: revisar assets de M5 y documentos fuente recién añadidos (Dashcam JC371 Manual v2 y GPS Tracker ST) solo para determinar si sustentan los recursos; no atribuir licencias sin evidencia.
- main permanece protegido y sin modificaciones.


### MAN-CP-MAN-UX-TOOLS-IMG-001-SOURCE-AUDIT-START
- Fecha: 2026-12-03. Rama: redesign/manual-ux-2026-11-30.
- HEAD de inicio: 22fc132e4ca4c1a3db18cf08e87b4d826278b401.
- QA M5 responsive ya completado en run 47125309976; 0 imágenes rotas, alt ausentes, overflow o errores JS/consola.
- Pendiente funcional/documental: cotejar relay image8 con el diagrama de M7 y verificar procedencia/licencia del asset de multímetro. No sustituir ni atribuir licencia sin evidencia.
- Revisar si los nuevos documentos Dashcam JC371 Manual v2 y GPS Tracker ST son fuentes aplicables; conservarlos sin modificar.
- Siguiente: inventario exacto de archivos, metadatos, historial Git y fuentes; registrar decisión antes de cualquier cambio.


### MAN-CP-MAN-UX-TOOLS-IMG-001-CLOSE-SOURCE-TRIGGER-NEXT
- Fecha: 2026-12-03. HEAD: cadffddcdbc2eba3efcb3aac74c9a7fc26aa742c.
- M5 QA responsive PASS; multímetro SVG original del proyecto, commit 18f5897e9b86a722294870d9f81e062262629f6f; licencia de tercero no aplica.
- image8.jpeg de Parte V es una foto de caja de fusibles/conector y cables, no un relé; se transfiere a M7 bomba/fusilera en MAN-UX-PARTV-IMG-006D, pendiente de OEM/derechos.
- Próxima mejora: añadir `documentos/fuentes/**` a los paths del workflow extraccion-fuentes.yml, porque los dos nuevos documentos fuente no dispararon la extracción. Después revisar su contenido extraído.
- Backup workflow: blob 9ae4722228b0f88e2a257ccbb61dd721c211e51b. main permanece protegido.


### MAN-CP-MAN-UX-SOURCE-EXTRACT-TRIGGER-001-START
- Fecha: 2026-12-03. HEAD inicial: 9cbeaf063d61a52299600fedfac710cdc71b61ca.
- Los documentos Dashcam JC371 Manual v2 y GPS Tracker ST (DOCX/PDF) se añadieron en commit 8279f285, pero el workflow `.github/workflows/extraccion-fuentes.yml` no se ejecutó porque `documentos/fuentes/**` no figura en `on.push.paths`.
- Backup workflow: blob 9ae4722228b0f88e2a257ccbb61dd721c211e51b.
- Cambio previsto: añadir `documentos/fuentes/**` al trigger y publicar un artefacto pequeño de texto/trazabilidad además del paquete completo, para revisar las fuentes sin descargar todos los medios.
- Los integradores existentes ya tienen evidencia de idempotencia; verificar que el nuevo run no cambie HTML/assets existentes. main no se modifica.


### MAN-CP-MAN-UX-SOURCE-EXTRACT-TRIGGER-001-IMPLEMENTED
- Fecha: 2026-12-03. HEAD base de implementación: 005f313ea8ef6008b8fd5a6b6f3acb0ecdc57f58.
- Se añade `documentos/fuentes/**` al filtro de rutas de `.github/workflows/extraccion-fuentes.yml`.
- Se conserva `fuentes-extraidas` y se añade `fuentes-texto-trazabilidad` para TXT/TSV.
- Backup workflow: blob 9ae4722228b0f88e2a257ccbb61dd721c211e51b; nuevo blob 52476c81308b1f460aefac23f302eb1448edabe4.
- Acciones pendientes: ejecutar y revisar extracción de Dashcam JC371/GPS Tracker ST; comprobar que M3/M5/M7 permanecen sin cambios duplicados.

### MAN-CP-MAN-UX-SOURCE-EXTRACT-TRIGGER-001-RETRY-START
- Fecha: 2026-12-03. Rama: redesign/manual-ux-2026-11-30.
- HEAD de inicio de corrección: effe125a93b40374bca900df3a5117b76b4bb845.
- Run 47127959034: extracción DOCX/PDF y mapa/inventario completados (296 referencias DOCX; 645 filas de inventario; 0 errores); falla el integrador image16/image17 antes de publicar artefactos.
- Auditoría: scripts/integrar_infografia_m3.py blob 7665a85d91621a108dc42854449b86d27defd14b. La comparación CSS inversa deja RULE16 al retirar solo RULE17; además, M3 ya contiene las dos inserciones exactas y CSS contiene cada selector una sola vez con regla funcional.
- M3 blob e445333b34cfc45a1f748b9c9d60444e18684ef9; CSS blob a7076183714c802902c3f299ed63e776a26b400f; assets image16/image17 existentes (blobs 1d18362f106989747527ef2bc2da527ad0391a1b / c3e71059d3939709c47431ac5ae56ef46aa4db50).
- Acción: corregir solo la detección de idempotencia/comparación del integrador; no duplicar selectores ni alterar M3/CSS/assets si ya cumplen.
- Próximo: ejecutar Code Review, repetir Actions, verificar ambos artefactos y confirmar cero cambios productivos/commits duplicados. main intacta.


### MAN-CP-MAN-UX-SOURCE-EXTRACT-TRIGGER-001-RETRY-IMPLEMENTED
- Fecha: 2026-12-03. Rama: redesign/manual-ux-2026-11-30.
- HEAD base: 1b679268ab702e54bace8c0feeb62542ae96f0db.
- Respaldo exacto de scripts/integrar_infografia_m3.py: blob 7665a85d91621a108dc42854449b86d27defd14b.
- Se corrige la idempotencia: reconoce HTML exacto, WebP existente 1200×1600 y selectores CSS únicos; no duplica reglas ya existentes.
- En estados parciales, añade CSS solo si el selector falta; bloquea selectores duplicados. La comparación inversa retira todas las reglas añadidas y exige igualdad exacta del resto.
- M3/CSS/assets productivos se conservan sin cambios.
- Code Review estático: PASS; py_compile y workflow de repetición pendientes.
- Próximo: repetir run 47127959034 mediante push de corrección, revisar integradores restantes y ambos artefactos; registrar resultados. main intacta.


### MAN-CP-MAN-UX-SOURCE-EXTRACT-TRIGGER-001-WORKFLOW-QA-START
- Fecha: 2026-12-03. Rama: redesign/manual-ux-2026-11-30.
- HEAD de inicio: d70e60c21e0d7b2a116c487a54211d80886ae58c.
- La corrección de idempotencia está en d70e60c21e0d7b2a116c487a54211d80886ae58c. El commit no disparó Actions porque scripts/integrar_infografia_m3.py no estaba incluido en on.push.paths.
- Se añade el integrador a las rutas del workflow y a py_compile para que las correcciones futuras activen QA sintáctico y funcional.
- Respaldo del workflow: blob 52476c81308b1f460aefac23f302eb1448edabe4.
- Próximo: push de la actualización documental/workflow, revisar Actions, extracción y ambos artefactos; comprobar cero commits duplicados. main intacta.


### MAN-CP-MAN-UX-RECEPTION-IMG-009C-INTEGRATOR-RETRY-START
- Fecha: 2026-12-03. Rama: redesign/manual-ux-2026-11-30.
- HEAD de inicio: bda35e2a37d8c93ac9964626ac6ab5eb86fd1b73.
- Run 47128863827: py_compile, extracción, mapeo e inventario PASS (645 filas; 0 errores). image16/image17 idempotencia PASS.
- Nuevo bloqueo: scripts/integrar_imagenes_recepcion_m3.py blob a08f828742611520ece101683ff01b07e1219dc0; comparación inversa elimina inserciones image14/image15 que ya existen en el archivo base.
- M3 blob e445333b34cfc45a1f748b9c9d60444e18684ef9: inserciones exactas únicas. CSS blob a7076183714c802902c3f299ed63e776a26b400f: selector recepción con reglas preexistentes en base/editorial/media query; selector identidad presente.
- Assets image14/image15 existen (blobs 836e3ceef4c7684ff23dab7b25925be92c694b21 / 95cf1e1c30e5e83c949f73a2da30f256ef61b82c).
- Acción: corregir tracking de inserciones añadidas y condición idempotente; no duplicar CSS ni alterar M3/assets ya integrados.
- Próximo: Code Review, nuevo workflow, revisar integradores restantes y artefactos. main intacta.


### MAN-CP-MAN-UX-RECEPTION-IMG-009C-INTEGRATOR-RETRY-IMPLEMENTED
- Fecha: 2026-12-03. Rama: redesign/manual-ux-2026-11-30.
- HEAD base: 800d2e34b15df209c77133a0b33ae94ed23d6212.
- Respaldo exacto de scripts/integrar_imagenes_recepcion_m3.py: blob a08f828742611520ece101683ff01b07e1219dc0.
- Se corrige la comparación inversa HTML: ahora retira solo inserciones agregadas en esta ejecución y exige igualdad exacta del resto del archivo.
- Idempotencia: reconoce inserciones únicas, assets WebP válidos con dimensiones esperadas y presencia de selectores CSS existentes; conserva estilos base/editoriales/media query y evita reglas duplicadas.
- En estado completo ejecuta validaciones de IDs, alt, referencias y assets antes de salir sin commit duplicado.
- Workflow: se agrega el integrador a on.push.paths y a py_compile.
- M3/CSS/assets productivos no se modifican por esta corrección. Code Review/py_compile y Actions pendientes.
- Próximo: repetir workflow y revisar integradores restantes/artefactos. main intacta.




### MAN-CP-USER-REQUESTS-2026-12-03-REGISTERED
- Fecha: 2026-12-03. Rama: redesign/manual-ux-2026-11-30.
- HEAD base: d2d2b2e262ece745dd898411d863627e30ada3c6.
- Se registran ocho tareas nuevas en documentos/gestion/Tareas_activas_26.md: retirar comandos SMS/programación GPS; módulos ST-907 y Dashcam JC371; dimensiones de cuatro infografías; sustituir formulario duplicado; igualar altura de dos imágenes; retirar frase redundante lock/unlock; alinear imágenes 21/22 horizontalmente sin reducir tamaño.
- Fuentes DOCX/PDF confirmadas en documentos/fuentes. Run 47129713277 extrajo texto y medios; artefactos pendientes por bloqueo de integrador.
- No se modifica contenido productivo en este commit. Siguiente paso: reparar MAN-UX-SOURCE-EXTRACT-TRIGGER-001, integrador scripts/integrar_imagenes_seguridad_m3.py; el run 47129713277 falló porque la ancla esperada no existe en el HTML vigente.
- README.md no está en raíz; README.txt existe y debe revisarse.
- main intacta.



### MAN-CP-MAN-UX-RECEPTION-IMG-009D-INTEGRATOR-AUDIT-FIX
- Fecha: 2026-12-03. Rama: redesign/manual-ux-2026-11-30.
- HEAD base: d60a96a3dc6172cea2d42aa9057cdecb0289eaa5.
- Respaldo exacto de scripts/integrar_imagenes_seguridad_m3.py: blob 37c9cb2430992bf7eb4e1366e2b86d6ffb0c00cc.
- Run 47129713277 falla porque el integrador busca un ancla HTML obsoleta; M3 ya usa figuras dentro de listas de pasos.
- Evidencia: las cuatro imágenes están integradas en M3 con referencia única en figure; assets WebP existen en HEAD. La tarea 009D ya tenía cierre histórico (commit 80b045d, Actions 46794312159 SUCCESS).
- Se reemplaza el integrador de inserción por auditor idempotente de hash/dimensiones fuente, WebP, alt, referencias únicas, figuras e IDs. No duplica imágenes ni modifica HTML/CSS/assets.
- Code Review estático preliminar; py_compile y workflow completo pendientes.
- Próximo: repetir Actions, revisar integradores siguientes y artefactos TXT/TSV. Después iniciar auditoría de las nuevas tareas registradas en Tareas_activas_26.md. main intacta.


### MAN-CP-MAN-UX-RECEPTION-IMG-009D-WORKFLOW-COVERAGE
- Fecha: 2026-12-03. HEAD base: ab9a7040a91fb5390ec50c34bec48d0a8684e1fc.
- La auditoría del integrador de seguridad/encendido ya está corregida; se detecta que el workflow no incluía ese script en on.push.paths ni en py_compile.
- Se añade scripts/integrar_imagenes_seguridad_m3.py a ambos puntos para asegurar activación y validación sintáctica en próximos pushes.
- Respaldo workflow anterior: blob 9f23e77fe9a97424a80f2e1ea394a8e23b304b4f.
- Próximo: push, confirmar extracción Actions, idempotencia de todos los integradores y artefactos. main intacta.


### MAN-CP-MAN-UX-RECEPTION-IMG-009E-IDEMPOTENCE-FIX
- Fecha: 2026-12-03. HEAD base: e87bd1a10cb19d556a829c37e170e90666966676.
- Respaldo exacto del integrador vectorial: blob 034debf0fdc7944fa39f164e1a7047c3044cdba3.
- M3 ya contiene image18/image21 en figuras asociadas a pasos; la tarea 009E tenía cierre histórico (commit 48af679c1223a6dda15f52b7ead14c3d9a0eeb35, Actions 46795675689 SUCCESS).
- Se sustituye el integrador con ancla obsoleta por auditor idempotente de fuentes, WebP, referencias, alt, figuras e IDs; no duplica ni modifica M3/assets.
- Se agrega script a on.push.paths y py_compile. Próximo: validar run completo, artefactos y siguientes integradores. main intacta.



### MAN-CP-MAN-UX-RECEPTION-IMG-009F-IDEMPOTENCE-FIX
- Fecha: 2026-12-03. HEAD base: d0741b5885f79fbcc2f63f33aaaf24bb2cdb7eaa.
- Respaldo del integrador: blob 21417d5eec9bbe55ba8ceb05c1b2de216c62bed4.
- M3 ya incluye una imagen WebP única y el enlace «Ver formulario ampliado» seguro. El comparador anterior no reconocía el enlace añadido y podía insertar un duplicado.
- El script se convierte en auditor idempotente de fuentes duplicadas, WebP, alt, contenedor, enlace, CSS e IDs; no modifica contenido productivo.
- Se incorpora a on.push.paths y py_compile. Próximo: workflow completo y artefactos. main intacta.



### MAN-CP-MAN-UX-TOOLS-IMG-001-IDEMPOTENCE-FIX
- Fecha: 2026-12-03. Rama: redesign/manual-ux-2026-11-30.
- HEAD base: 69bb5386435cb011db53aca9ccaca47d0c5fecae.
- Run 47131638220: extracción/mapeo/inventario e integradores M3 (image16/17, image14/15, seguridad, vectoriales y formulario) PASS.
- Nuevo bloqueo M5: condición de idempotencia basada en bloques/encabezados antiguos; el contenido actual ya está reorganizado por secciones.
- Respaldo del script: blob 455a7d37a73fa51bc92f863d1fe994572e3c927d.
- Se reemplaza la lógica de inserción por auditoría sin escritura: hash/dimensiones de fuente, WebP, IDs, CSS, cinco referencias únicas, alt y sección correcta.
- Workflow añade el integrador M5 a on.push.paths y py_compile.
- Próximo: repetir workflow; revisar M7 y artefactos TXT/TSV. main intacta.




### MAN-CP-MAN-UX-PARTV-IMG-006C-IDEMPOTENCE-FIX
- Fecha: 2026-12-03. Rama: redesign/manual-ux-2026-11-30.
- HEAD base: 5a2d16589d79a2b55a16db4f90b6651f1351491e.
- Auditoría confirma que M7 conserva los PNG individuales lock/unlock y m7_testigo_motor.webp; el WebP compuesto de candados fue retirado por indicación expresa y no debe regenerarse.
- Respaldo script: blob 32ef4beddc6a1a65f8505f5ba91b7d411148b99c.
- Se convierte el integrador en auditor sin escritura: hash de fuente de testigo, PNG individuales, WebP, refs/alt exactos, IDs y CSS; bloquea el asset compuesto.
- Workflow añade el script a on.push.paths y py_compile.
- Próximo: validar run completo y artefactos TXT/TSV. main intacta.



### MAN-CP-MAN-UX-SOURCE-EXTRACT-TRIGGER-001-REMOVE-OBSOLETE-LO-DEPENDENCY
- Fecha: 2026-12-03. HEAD base: a13a224e63a8739621791a5d2c7edbb60d8c1661.
- Los integradores WMF/EMF 009E y M5/M7 ya son auditores de los assets publicados y no convierten fuentes durante el workflow.
- Se elimina la instalación de LibreOffice Draw, que ya no tiene consumidor en el flujo actual; la extracción DOCX/PDF sigue usando python-docx/PyMuPDF/Pillow.
- Respaldo workflow anterior: blob 268f9f938938f7e85fe7bbcdabbfe5c7b1dcb072.
- Próximo: validar el workflow completo sin dependencia de apt/LibreOffice; revisar artefactos TXT/TSV. main intacta.


### MAN-CP-MAN-UX-SOURCE-EXTRACT-TRIGGER-001-COMPLETE
- Fecha: 2026-12-03. Rama: redesign/manual-ux-2026-11-30.
- Commit de workflow: e510c262b85e269b15b4897d55941c81cd39acf3.
- Run 47132772301 SUCCESS; dynamic Pages run 47132768904 SUCCESS.
- Extracción y mapeo: DOCX/PDF de 9 fuentes; 296 referencias DOCX mapeadas; inventario 645 filas, 293 PDF únicos nuevos, 24 páginas fallback, 261 medios DOCX, 97 duplicados reutilizados, 0 errores. Prueba local: 645 referencias, 524 archivos únicos, 97 duplicados reutilizados.
- Los integradores image16/17, image14/15, seguridad M3, vectoriales WMF/EMF, formulario M3, herramientas M5 e iconos M7 finalizaron PASS, sin commits de contenido duplicado. Paridad Word/HTML generada y artefactos publicados.
- Artefactos: fuentes-texto-trazabilidad ID 15739955147; fuentes-extraidas ID 15738585405 (expiran 2026-12-08).
- Se descargaron y cotejaron DOCX/PDF de ST-907 y JC371; auditoría en documentos/gestion/Auditoria_MAN-UX-ST907-JC371-SOURCES-001.md; planes M11/M12 creados. DOCX es fuente canónica de medios; PDF cotejo y visual; no se duplican recursos.
- Hallazgo M12: contradicción en ubicación de la unidad (parte inferior central vs superior central detrás del retrovisor); confirmar antes de publicar.
- Siguiente: ejecutar auditoría del bloque SMS/programación GPS y las correcciones editoriales/gráficas ya registradas; redactar M11/M12 tras revisión técnica. main intacta.



### MAN-CP-MAN-EDITORIAL-GPS-COMMANDS-001-AUDIT
- Fecha: 2026-12-03. Rama: redesign/manual-ux-2026-11-30.
- HEAD base: 0968d0ad2c711bebd17801f4e4136200b13376be.
- Auditoría M1–M10: único bloque de comandos SMS en M1 líneas 70–103 (APN, servidor/IP y frecuencia con AT+APN/AT+SERVER/AT+REPORT).
- Respaldo exacto de modulos/modulo1.html: blob 5f694327d8831e39875a4ffb3971d54d9881e274.
- M6 §6.7 reprogramación autorizada y M10 definiciones de comandos remotos son menciones generales sin instrucciones internas; se conservan. M1 definiciones IMEI/ICCID también se conservan.
- Cambio autorizado: retirar solo el bloque SMS específico de modelo, sin sustitución.
- Próximo: implementar diff mínimo, comparar contra respaldo, buscar de nuevo M1–M10, validar HTML/Pages. main intacta.




### MAN-CP-MAN-EDITORIAL-GPS-COMMANDS-001-IMPLEMENTED
- Fecha: 2026-12-03. Rama: redesign/manual-ux-2026-11-30.
- Archivo: modulos/modulo1.html.
- Respaldo exacto pre-cambio: blob 5f694327d8831e39875a4ffb3971d54d9881e274.
- Se elimina exclusivamente el bloque «Configuración vía SMS (ejemplos estándar)», su introducción y los tres comandos AT+APN, AT+SERVER y AT+REPORT con sus descripciones.
- Se conserva la transición entre «Diferenciación de Usos» y «GPS vs. Rastreador», las definiciones IMEI/ICCID y las menciones generales de M6/M10.
- Diff local: solo rango auditado; no se modifican CSS, JS ni otros módulos.
- Próximo: búsqueda global M1–M10, Code Review y QA Pages/responsive. main intacta.



### MAN-CP-MAN-IMG-ALIGNMENT-001-AUDIT-START
- Fecha: 2026-12-03. Rama: redesign/manual-ux-2026-11-30.
- HEAD auditado: 77b3320e5c31fe84950c327c3a074159463a5ec0; tree: a5576d57fc380c6facc385b50341117e97d2227b. main observada: 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (sin modificaciones).
- MAN-EDITORIAL-GPS-COMMANDS-001: M1–M10 sin comandos SMS/AT; run 47135012339: navigation 115/115, responsive 67/67, axe 22 scans/0 violations; Pages 47135007485 SUCCESS.
- Auditoría y respaldos: M3 blob e445333b34cfc45a1f748b9c9d60444e18684ef9; CSS blob a7076183714c802902c3f299ed63e776a26b400f; QA script blob 1e53bb4bc8d60ffcf894f3b54405f1351be21dd2.
- MAN-IMG-SIZE-ALIGN-001: inventario nativo y divergencia CSS registrados; se unificarán límites visuales, sin rasterizar.
- MAN-IMG-FORM-REPLACE-001: comparación visual confirma duplicidad PNG/WebP; conservar WebP canónico, retirar presentación repetida, preservar PNG hasta búsqueda ampliada de consumidores.
- MAN-IMG-HEIGHT-001: CSS ya iguala las tres imágenes a 120px desktop/100px móvil; falta test calculado.
- MAN-REMOTE-ICON-COPY-001: frase redundante localizada en M3; M4/M7 no se modifican.
- MAN-IMG-PAIR-001: pareja 21/22 sin wrapper; plan de fila única y scroll interno móvil accesible.
- Plan: documentos/gestion/Plan_implementacion_MAN-UX-ALIGNMENT-001.md. Auditoría: documentos/gestion/Auditoria_MAN-IMG-ALIGNMENT-001.md.
- Próximo: commit documental de auditoría; luego implementación atómica por tarea con respaldo, diff, Code Review y Chromium. main intacta.


### MAN-CP-MAN-IMG-SIZE-ALIGN-001-IMPLEMENTED
- Fecha: 2026-12-03. HEAD base: 237fd590fd5aca410d5bcb6946f01113b6f0a310. Rama: redesign/manual-ux-2026-11-30.
- Backups exactos: assets/css/style.css blob a7076183714c802902c3f299ed63e776a26b400f; scripts/qa/visual-manual.cjs blob 1e53bb4bc8d60ffcf894f3b54405f1351be21dd2.
- CSS nuevo blob 0cd0b0234e753299c4b30c4996bf9842fde4487c; QA nuevo blob 3ff566ba35a06e8062d097662fc6da14b9c1732f.
- Cuatro infografías M3 ahora comparten los límites de presentación del formulario de referencia; raster intactos, proporción preservada. Se consolidan y eliminan reglas CSS duplicadas.
- QA añade comprobación de límites calculados de las cuatro infografías y alturas 120px/100px de imágenes de encendido.
- MAN-IMG-SIZE-ALIGN-001: IMPLEMENTADA; QA pendiente. MAN-IMG-HEIGHT-001: aserción añadida; QA pendiente.
- Próximo: push, revisar run responsive, axe, navegación, capturas y Pages; corregir cualquier regresión antes de cerrar. main intacta.


### MAN-CP-MAN-IMG-FORM-REPLACE-001-IMPLEMENTED
- Fecha: 2026-12-03. HEAD base: 91a888babab46a5d0e22e7d7d5f7415fbb72ce2c. Rama: redesign/manual-ux-2026-11-30.
- Respaldo exacto M3: blob e445333b34cfc45a1f748b9c9d60444e18684ef9. QA script previo: blob 3ff566ba35a06e8062d097662fc6da14b9c1732f.
- M3 nuevo blob 3625f223092bdc9211638132e4445e0601ca365a; QA nuevo blob 78a6d85be735b5b67832c5186a0a7584de2a7a2f.
- M3 §3.1.2 ahora presenta una sola fuente WebP canónica con enlace ampliado; se elimina la presentación repetida en §3.1.4. PNG antiguo retenido sin referencias M1–M10.
- QA exige una sola instancia, imagen cargada y enlace visible con href correcto, target _blank y rel noopener noreferrer.
- MAN-IMG-FORM-REPLACE-001: IMPLEMENTADA; QA pendiente. Próximo: ejecutar Actions y revisar captura móvil/escritorio. main intacta.


### MAN-CP-MAN-IMG-PAIR-001-IMPLEMENTED
- Fecha: 2026-12-03. HEAD base: 76c9e9f97bc9ce0c3eeba311d6bc1321ed8019f4. Rama: redesign/manual-ux-2026-11-30.
- Backups: M3 3625f223092bdc9211638132e4445e0601ca365a; CSS 0cd0b0234e753299c4b30c4996bf9842fde4487c; QA script 78a6d85be735b5b67832c5186a0a7584de2a7a2f.
- Nuevos blobs: M3 b9bf3c675b9d3d40b552ac479a4bc1f43d8b3d35; CSS 5172b4f0e377c4dd7f9dcdfc189add51d5444111; QA script 5df3cf8725e84a81de0b453cf9735673baff1820.
- M3 §3.1.8.1: imágenes 21/22 en fila horizontal con scroll interno accesible, sin reducción del tamaño 260px; móvil desplaza el contenedor, no la página.
- QA verifica 2 imágenes, carga, alineación, altura, rol/label/tabindex y scroll interno móvil.
- MAN-IMG-PAIR-001: IMPLEMENTADA; QA pendiente. Próximo: Actions responsive, navegación, axe, Pages y capturas 390/1366. main intacta.


### MAN-CP-MAN-REMOTE-ICON-COPY-001-IMPLEMENTED
- Fecha: 2026-12-03. HEAD base: 973eebd0054204cd8d9fd4651849d5d91c5e6810. Rama: redesign/manual-ux-2026-11-30.
- Backups M3/QA: b9bf3c675b9d3d40b552ac479a4bc1f43d8b3d35 / 5df3cf8725e84a81de0b453cf9735673baff1820.
- Nuevos blobs M3/QA: 382f94d2f58d7b66da6ef01460c7ffb4f41078fa / 9ad8b6752275227046cd6316b39ffa08d16d45db.
- Se retira solo el párrafo redundante de referencia del control remoto en M3; fotografía y demás textos intactos. M4/M7 mantienen iconos operativos lock/unlock.
- QA añade comprobación de ausencia del párrafo en M3.
- MAN-REMOTE-ICON-COPY-001: IMPLEMENTADA; QA pendiente. main intacta.


### MAN-CP-MAN-IMG-FORM-REPLACE-001-QA-ASSERTION-FIX
- Fecha: 2026-12-03. HEAD base: 37d852e463b019d3f4c746c8b80c1ba2ed1d8cea.
- Run 47137406802: 3 suites Chromium concluyeron; navegación/axe PASS; responsive FAIL únicamente por test que contaba m1_inspeccion_de_vehiculo_4.png como formulario duplicado porque comparte la clase CSS img-formulario-orden.
- Producción correcta: el PNG antiguo target fue sustituido; existe una sola instancia de m3_formato_orden_trabajo_recepcion.webp con enlace ampliado; m1_inspeccion_de_vehiculo_4.png es un ejemplo diferente que se conserva.
- Backup QA script: 9ad8b6752275227046cd6316b39ffa08d16d45db. Nuevo blob QA corregido: 0365a00272e827116b0f13a7238a481db8e6098b. El filtro de prueba se restringe al archivo canónico.
- Siguiente: commit de corrección QA y repetir workflow completo. No se revierte ni altera contenido productivo. main intacta.


### MAN-CP-MAN-IMG-ALIGNMENT-QA-BASE-PASS
- Fecha: 2026-12-03. HEAD base: d61579c9f4fb3bf254a8f2aefeb0c5faa42d17a7. Rama: redesign/manual-ux-2026-11-30.
- Actions run 47138604866: 67/67 PASS; navegación/teclado SUCCESS; axe-core SUCCESS. Pages run 47138598679 SUCCESS.
- M3 responsive 390/1366: 4 infografías con límites del formulario; 1 formulario WebP canónico y enlace seguro; alturas 100/120 px de imágenes de encendido; pareja 21/22 horizontal y 260px; scroll móvil 812/308px; 0 overflow documento; frase redundante ausente.
- Artefacto QA: 15744465285. Capturas inspeccionadas: production-module-m3-390.png y production-module-m3-1366.png.
- Se agrega hint móvil «Desliza horizontalmente para ver la segunda imagen.» y aria-describedby; CSS/script nuevos pendientes de QA.


### MAN-CP-MAN-IMG-ALIGNMENT-COMPLETE
- Fecha: 2026-12-03. HEAD base: d020603c54f3309f8825a64fba1b91a9e0777a51. Rama: redesign/manual-ux-2026-11-30.
- Run final 47139830559: 67/67 PASS; navegación/teclado SUCCESS; axe-core SUCCESS; Pages run 47139825964 SUCCESS.
- M3 390/1366: cuatro infografías con límites del formulario; formulario único WebP canónico con enlace ampliado; alturas 100/120px de las imágenes de encendido; párrafo redundante ausente y M4/M7 preservados.
- Pareja 21/22: 2 imágenes cargadas, 260px, misma fila; scroll interno móvil 812/308px, hint visible solo móvil, aria-describedby/region/tabindex correctos; sin overflow de página.
- Artefacto QA visual: 15745415758. QA navigation: 15744471572. QA accessibility: 15744181146.
- Bloque de imágenes M3 COMPLETADO. Siguiente prioridad: redactar e integrar M11 ST-907; después M12 JC371 requiere resolver discrepancia de ubicación del parabrisas antes de fijar el punto de montaje. main no modificada.



### MAN-CP-MAN-IMG-HORIZONTAL-GROUPS-002-REGISTERED
- Fecha: 2026-12-03. Rama: redesign/manual-ux-2026-11-30. HEAD de inicio: a17cb33022eed5f72e544fcb54b712983ff2175b.
- Se registra la alineación horizontal de seis imágenes M7 (cuatro de configuración de relé y dos de empalmes) y la auditoría global de M1–M10.
- Regla de aceptación: vertical solo para infografías, órdenes de instalación y órdenes de trabajo; otras imágenes agrupadas por tema deben quedar horizontales. Móvil: scroll interno accesible si es necesario, sin reducir imágenes ni causar overflow de página.
- Archivos a auditar: módulos M1–M10, assets/css/style.css, scripts/qa/visual-manual.cjs y scripts que procesan layout.
- Próximo: auditar secuencias/contexto en todos los módulos, estilos y scripts; documentar grupos legítimos, excepciones y cambios mínimos antes de editar. main intacta.



### MAN-CP-MAN-IMG-HORIZONTAL-GROUPS-002-AUDIT-COMPLETE
- Fecha: 2026-12-03. HEAD auditado: 60b7ea28120cf44ef472378b61b628afda46fcf8. Rama: redesign/manual-ux-2026-11-30.
- Auditoría: documentos/gestion/Auditoria_MAN-IMG-HORIZONTAL-GROUPS-002.md; plan: documentos/gestion/Plan_implementacion_MAN-IMG-HORIZONTAL-GROUPS-002.md.
- Respaldos: M7 4a3abcb81295cce9766b35cacae744a30a800c8d; CSS feef9900d81f1121fb5040b0a6e05335b94966e8; clasificador 9311e0f5d4d6156f657e3ea37c4c2851633a1423; QA 45f5ddf2a17146e09201e5cf772d89f61512d915.
- Hallazgo: image-layout.js solo procesa .text-block; las tres parejas M7 son hijos contiguos de .panel. CSS móvil apila .image-sequence.
- Próximo: detectar grupos contiguos en .panel y .text-block, agregar región accesible/aviso móvil, CSS horizontal sin reducción y QA global M1–M10 a 390/1366. Excepciones verticales: infografías y órdenes independientes. main intacta.




### MAN-CP-MAN-IMG-HORIZONTAL-GROUPS-002-IMPLEMENTED
- Fecha: 2026-12-03. HEAD base: 09aee7b8f774fa98cd1ab06ddb9afb0a760e8272. Rama: redesign/manual-ux-2026-11-30.
- Respaldos exactos: image-layout.js 9311e0f5d4d6156f657e3ea37c4c2851633a1423; CSS feef9900d81f1121fb5040b0a6e05335b94966e8; QA 45f5ddf2a17146e09201e5cf772d89f61512d915.
- image-layout.js procesa .text-block y .panel; crea grupos para hijos img-container contiguos y añade región role=region, aria-label, tabindex=0 y aviso móvil.
- CSS mantiene cada grupo en una sola fila, scroll interno y tamaño de imagen no limitado por el viewport; aviso visible en móvil y oculto en escritorio.
- QA inspecciona grupos en M1–M10 a 390/1366px, carga/alineación/accesibilidad y las seis imágenes requeridas de M7.
- Pendiente: Code Review y Actions (responsive, navegación, axe, Pages), inspección de capturas y correcciones si fallan. main intacta.



### MAN-CP-MAN-IMG-HORIZONTAL-GROUPS-002-QA-FIX
- Fecha: 2026-12-03. Rama: redesign/manual-ux-2026-11-30. Commit padre: 73b47028e60f9ac2600f3b939e415bb96df58b54.
- Causa: `visual-manual.cjs` calculaba `imageSequences` en el bloque productivo, pero no lo incluía en el objeto `metrics` retornado. Las aserciones accedían a `metrics.imageSequences` y generaban fallos por propiedad undefined en M1–M10, móvil/escritorio.
- Cambio: se agrega `imageSequences` al retorno productivo, reutilizando el cálculo existente de grupos, carga/alineación, role, aria-label, tabindex, overflowX y aviso móvil.
- No se modificaron estilos ni contenido del manual y no se relajaron controles. Próximo: ejecutar Chromium responsive, inspeccionar capturas, repetir navegación/axe y confirmar Pages. No cerrar sin PASS.


### Preparación de validación automática
- Tras el commit `3a06bd13f3ba40f5afe80ac386dff043e83fab4c`, se prepara un nuevo push sobre la rama de trabajo para activar el workflow `qa-visual-manual.yml` (trigger por cambios en `scripts/qa/visual-manual.cjs`).
- El cambio funcional ya está aplicado; esta fase busca obtener ejecución real de Chromium, axe y navegación desde Actions. No marcar validación como PASS hasta leer sus resultados.

- Commit de activación CI: a05c7a46a16ef92c830b50f29e6403ee5d6f8dbb (comentario explícito del contrato `imageSequences`; push diseñado para activar QA visual). Pendiente resultado Actions.


### MAN-CP-MAN-IMG-HORIZONTAL-GROUPS-002-ACCESSIBLE-LABELS
- Fecha: 2026-12-03. Rama: redesign/manual-ux-2026-11-30. Commit padre: c1cd9d7eb3fa06c334d2e9162113a1b23dcee69f.
- QA run 47166943252: responsive 67/67 PASS; navegación/teclado 115/115 PASS; GitHub Pages SUCCESS.
- Axe-core: 10 violaciones moderadas `landmark-unique` en M2, M3, M4, M5 y M7 (dos viewports por módulo), por reutilizar el mismo `aria-label` en varias regiones `.image-sequence`. Sin hallazgos críticos/serios. Los casos `incomplete` de contraste se conservan para revisión manual.
- Cambio: `image-layout.js` genera nombres accesibles descriptivos y únicos por grupo, usando el acordeón/encabezado contextual y un consecutivo por página. QA responsive verifica que los nombres existan y no se repitan.
- Próximo: ejecutar de nuevo axe, responsive y navegación; inspeccionar capturas e incomplete. No cerrar hasta axe sin violaciones y Pages SUCCESS. main intacta.

- Ajuste de revisión estática: se corrige el escape de la expresión regular usada para normalizar el texto de contexto de los `aria-label`; debe colapsar espacios en blanco reales (`/\s+/g`). La validación automatizada queda pendiente.


### Activación QA — nombres accesibles únicos
- El commit de corrección `897cdbe00b2bf0e704af90efba37e9d5e26ec356` añade nombres contextuales únicos para regiones `.image-sequence`; `6228209917e5c84649ec90e18c1f178b8b250603` corrige el normalizador de espacios.
- Se prepara un push en el script de QA para activar las suites Chromium, navegación y axe sobre esos cambios. Esperar resultados del run nuevo y revisar capturas/incomplete.

- Commit de activación axe/Chromium: 47b04a7eb37803d4ed594a0ec79643851196ddb4.


### Corrección de sintaxis QA
- Run 47167812392: responsive falló antes de ejecutar pruebas por un `\\n` literal insertado al añadir un comentario dentro del `page.evaluate`; Node 22 reportó `SyntaxError: await is only valid in async functions` en la siguiente línea.
- Se corrige el separador comentario/return para restaurar la estructura del callback; no cambia el cálculo ni los criterios.
- Repetir las tres suites y verificar el resultado de axe y las capturas.

- Commit de corrección sintáctica QA: 9a65e2e5fe2485744d9d5d974bd147f5a53785a6.


## MAN-CP-MAN-MODULE-ST907-BACKUP-001 — Módulo ST-907 creado
- Fecha: 2026-12-03. Rama: redesign/manual-ux-2026-11-30. Commit de implementación: bfcab56fa6f34c46748825fcc50e2ef40ac664f6.
- Se crea modulos/modulo11.html con alcance CrediQ, separación física e independencia eléctrica respecto al GPS principal, asignación documentada de pines 86/85/30/87a, registro de IMEI/SIM con prefijo R2 y validación de ubicación únicamente mediante monitoreo.
- Se enlaza la vista de referencia a las páginas 1 y 2 del PDF fuente GPS Tracker ST.pdf; no se duplican imágenes extraídas del DOCX.
- Pendiente inmediato: enlazar M11 desde navegación global, adaptar CSS de vistas PDF, ampliar QA de páginas productivas/navegación/accesibilidad a M11, actualizar registros y ejecutar Actions/Pages.
- No modificar main.

- Continuidad MAN-MODULE-ST907-BACKUP-001: commit bfcab56 creó M11 y commit 1d53b10 incorporó el módulo 11 al índice global y a la paginación; se amplió el rango de carga del TOC de 10 a 11 módulos. Pendiente: estilos de vista PDF y cobertura QA M11.

- Continuidad MAN-MODULE-ST907-BACKUP-001: commit 4e2dd1c añadió `.source-document-preview` con ancho contenido y altura adaptable para las vistas PDF del ST-907 en escritorio y móvil. Pendiente: ampliar scripts de QA a M11 y ejecutar validaciones.

- Continuidad MAN-MODULE-ST907-BACKUP-001: commit e1efca5 amplió QA visual productivo a M1–M11, añadió aserciones ST-907 para cuatro pines, dos vistas PDF, prefijo R2 y prueba limitada a ubicación; cobertura esperada 69 ejecuciones. Pendiente: navegación, axe, documentación y Actions.

- Continuidad MAN-MODULE-ST907-BACKUP-001: commit 3244ec0eb7d75cbadb6bc55d3df323b5f4ba449f amplió QA de navegación a 11 módulos, incluidas las rutas profundas y la paginación M10 → M11 → fin de manual.

- Continuidad MAN-MODULE-ST907-BACKUP-001: commit 36352878f1d0a0c24f650142b6def342efaa8549 amplió la auditoría axe-core a M1–M11 en 390 y 1366 px.

- Continuidad MAN-MODULE-ST907-BACKUP-001: commit 5b689a1ce377b3f41637fb97c6fe934438c5c412 actualizó README.txt para reflejar once módulos y once páginas HTML. El repositorio no contiene README.md en la raíz; README.txt es el archivo de arquitectura existente.

- Continuidad MAN-MODULE-ST907-BACKUP-001: commit b8352baa2cc537d282351c4a741e0eac4840470b actualizó el plan M11 para reflejar la implementación real y la decisión de previsualizar páginas del PDF original en vez de duplicar imágenes extraídas.

- Continuidad MAN-MODULE-ST907-BACKUP-001: commit 32295a7a22eab27767e42cee349c9b8b6218d451 actualizó Tareas_activas_26.md a IMPLEMENTADO / QA pendiente y conserva JC371 como siguiente módulo tras cerrar ST-907.

- Continuidad MAN-MODULE-ST907-BACKUP-001: commit f0d4bf8b98a761eac7536563efedb2dc27aa6ee8 agregó la entrada de implementación M11 al changelog, con lista de archivos y pruebas aún pendientes.

- Corrección QA M11: el primer run de navegación 74 mostró 120/122 PASS; las dos fallas eran expectativas estáticas `groups===10` en los asserts de sidebar desktop, no defectos de navegación. Commit 969288385b39d2ad33df1982fef7080ed1db26d4 actualiza ambas a 11 y queda pendiente rerun.


## MAN-CP-MAN-DRAFT-INGEST-001 — fuentes y artefactos recuperados
- Fecha: 2026-12-03. Rama: redesign/manual-ux-2026-11-30.
- Corrección del inventario anterior: el borrador completo sí estaba en el repositorio, en `documentos/fuentes/`. Se localizan `Manual Borrador.pdf` y los siete DOCX segmentados (partes I–VII). La búsqueda anterior fue incompleta y no debió concluir que los archivos no existían.
- Extracción confirmada: Actions run `47132772301` SUCCESS, commit `e510c262b85e269b15b4897d55941c81cd39acf3`. Artefactos: `fuentes-texto-trazabilidad` ID `15739955147` y `fuentes-extraidas` ID `15738585405`.
- El artefacto de texto contiene los TXT de las siete partes y el PDF, además de `docx_image_context.tsv`, `inventario_medios_fuentes.tsv`, `web_assets_manifest.tsv` y `word_html_parity.tsv`. La matriz reúne 1,650 bloques: 338 PROBABLEMENTE_PRESENTE, 77 EXACTO, 499 REVISAR_PARAFRASIS y 735 POSIBLE_OMISION; la clasificación automática requiere validación humana.
- Método: DOCX como fuente primaria de texto/contexto; PDF para cotejo visual y paginación; deduplicación de medios mediante SHA-256 y comparación perceptual. No duplicar imágenes reexportadas del PDF.
- Smart Key, verificación de encendido: la revisión del DOCX parte II aclara que no hay contradicción entre las dos indicaciones. Dos pulsaciones sin pisar freno/embrague corresponden a colocar el sistema en modo ignición para revisar testigos; una pulsación con freno y embrague (si aplica) corresponde al arranque del motor. La parte V menciona también dos pulsaciones sin pedales para activar temporalmente ciertas líneas de bomba en una prueba específica; no mezclar esa comprobación con el procedimiento de arranque.
- Check Engine: localizado en `Manual Borrador_parte II.docx_media/image25.png` (889×523), una lámina compuesta con varios testigos. Se puede aislar el símbolo como icono independiente y representarlo a escala compacta; no reducir toda la lámina ni confundirlo con `EPC_CHECK.png`.
- Implementación previa M3: commit `9df446f4e71c3b7120344529110ef75a49db89a6`, lista textual accesible de testigos y registro como condición inicial. Debe cotejarse con el conjunto completo para confirmar que no haya redundancia.
- Siguiente paso: validar los candidatos de omisión por sección y módulo, implementar solo diferencias confirmadas, integrar medios originales necesarios y corregir el tamaño del icono Check Engine. Rama `main` intacta.

- Implementación M8: commit `1d46bad5296bfcc0a906d956720c372f45cb90f8` incorpora la sección 8.4 de diagnóstico de descarga de batería. Incluye escenarios de batería interna, cálculo orientativo 0,58 mA, comparación de consumo parasitario con/sin GPS, tensiones orientativas de batería de 12 V, sistema de carga y causas externas. Se aclara que cifras de prueba no son especificaciones universales y se limita la medición a personal/procedimientos autorizados. Pendiente QA y revisión restante de candidatos del borrador.

- Check Engine: commit `302be3901a0095585f2cec69e062c53bf4a9e6a5` añade `assets/images/check_engine_icon.webp`, extraído de la lámina fuente `Manual Borrador_parte II.docx_media/image25.png` (símbolo aislado, 140×139). Commit `918e2b929643b84ef32238adba967360e94f4fa5` reemplaza en M3 la lámina compuesta por el icono independiente; `de21ed562946e1c838846ed51df886e746551e6f` limita su presentación a 56×56 px. La lista textual conserva los otros testigos y no se modifica `EPC_CHECK.png`.

- Ajuste de precisión M8: commit `1dda3923cd68f5aa52f2d231291b18e74515c426` incorpora el rango orientativo de 20–50 mA para consumo estabilizado en muchos vehículos convencionales, aclarando que no es un límite universal y que prevalecen las especificaciones del fabricante.

- Restricciones de bloqueo por fabricante: commit `f2285c844a4df4ec9ea39bfef8bd2e5a7e4171a3` añade en M9 la relación de Chevrolet Tahoe/Silverado/Suburban, Ford Ranger/Expedition/Everest/series F diésel, Mazda CX-9/CX-90, Chery Tiggo 9 Hybrid y Deepal S05. Se presenta como referencia preventiva sujeta a año, versión y configuración; sin método autorizado, no aplicar bloqueo y evaluar solo ubicación GPS si es compatible.

- Privacidad del servicio de micrófono: commit `724bff5390e63b3dbc42245d7bee5795c65f7c71` incorpora en M2 confidencialidad de la información de instalación, comunicación con titular/personal autorizado, divulgación mínima y limitación al alcance autorizado y normativa aplicable. Se mantiene la autorización previa existente.

- M2, ubicación del micrófono: commit `e24531b682515ba3996d6e3a732e659cd0b19d8d` incorpora los dos emplazamientos orientativos de la fuente (esquina superior izquierda del parabrisas y panel central de la luz de cabina), condicionados a la seguridad del montaje, captación adecuada, fijación y alcance autorizado.

- M2, parlante y buzzer: commit `a248fa9c87244dbc586abd3111e6aa03859156ac` añade el pinout de parlante descrito para GV300W/GV310LAU (pines 9/10) y la referencia del buzzer (pin 7/cable café), siempre sujetos a confirmación en diagrama oficial del modelo/revisión. Se añade ubicación/fijación segura del parlante. La fuente recomienda soldadura de señales de audio, pero M4 prioriza empalmes mecánicos/crimpados y advierte contra soldadura; no se incorpora esa instrucción contradictoria hasta validación.

- M3, Smart Key: commit `093683112011a86ce58c3d70e1d977a6c8febd66` separa la activación del modo ignición para observar testigos (dos pulsaciones sin pedales, según fuente y sujeto al manual del vehículo) del arranque del motor (una pulsación con freno/embrague cuando corresponda). No se presenta la secuencia como universal.

- Corrección visual de testigos: se conserva la lámina completa de siete símbolos en `assets/images/m3_testigos_tablero_compacto.webp` (560×248), reduciendo todos los iconos y preservando sus etiquetas; M3 usa esta lámina compacta y mantiene la lista accesible. Commit asset `4ea9075e4526c013d906962ad38e29384a91d086`, M3 `0a458e63a6b20f6065fea5851313d82deb073102`, CSS `c5c49bd1ec07db4d75c8f3416d5b9c0c7166ee86`. El recorte individual temporal se eliminó en `cf1afb8997e5674b070bb3d0a5c116d82ecb18e6` para evitar dejar un asset sin uso.

- Ajuste final de la lámina compacta: commit `1d5147113615f818aef96de33d9a2ea2c138965d` corrige el salto de línea de la etiqueta TMS y separa las etiquetas de los iconos; se inspeccionó la imagen generada y los siete testigos quedan legibles y sin superposición.

- Correcciones tras Actions run `47178128524`: QA responsive detectó agrupación accidental en M3 entre la lámina de testigos, EPC y diagrama interior; commit `f7551af118218340d6d6696be0d488fc1606b2da` añade separadores semánticos para que cada conjunto mantenga su contexto. Axe detectó un conteo esperado obsoleto en M8 (18 frente a 44 celdas reales tras las tablas añadidas); commit `9b22cf4fb9ae487fed621bfac14ee0fe5c72f77a` actualiza el inventario sin relajar el control de contraste. M11 reportó `ERR_ABORTED` al cargar PDF embebido; commit `aa57cf6a0144b4b8a02d4c55144af3c05754c3b0` ignora solo ese aborto esperado del visor PDF y sigue comprobando respuestas HTTP fallidas. Pendiente rerun completo.

- Corrección estática del filtro PDF: commit `c179a655efa9044c169f67f8cd4c852b6b07174d` ajusta el escape de la expresión regular para reconocer `.pdf` en URL; el control conserva la verificación HTTP y excluye únicamente `net::ERR_ABORTED` del visor.

- QA de navegación posterior a las integraciones: run `47179260780`, job Chromium navegación SUCCESS, 122/122 PASS. Verifica índice con 11 módulos, 67 enlaces, búsqueda, teclado, formulario ampliado y deep links/paginación M1–M11. Artefacto `qa-navigation-manual-92`, ID `15762292422`. Responsive y axe del mismo run siguen en ejecución.

## Continuidad — migración Word y auditoría visual (2026-12-03)
- Plan por fases registrado en `documentos/gestion/Plan_migracion_completa_Word_y_auditoria_imagenes.md` (commit `b8701af597507b813001d14fdc66808ed8554aa1`).
- Confirmado en árbol GitHub que están los siete DOCX `Manual Borrador_parte I.docx` a `parte VII.docx`, el PDF consolidado, el workflow `extraccion-fuentes.yml` y el script `auditar_paridad_word_html.py`. El auditor actualmente solo recorre M1–M10; debe incluir M11. El workflow genera artefactos `fuentes-extraidas` y `fuentes-texto-trazabilidad`; verificar los artefactos del HEAD actual antes de usar sus contenidos.
- M3: se envolvieron la lámina compacta de siete testigos y el indicador EPC en `.dashboard-warning-layout`, grid de dos columnas con `minmax(0,1fr)` y control de ancho mínimo; CSS reduce la segunda columna a 72 px en pantallas estrechas. Commits `60508e6404a8f1fff529f1fde833f19d87be9b87` y `6f8d690e72730cecb51a053bfe5b1ddce5856c5d`. Pendiente revisar capturas y confirmar ausencia de scroll horizontal accidental.
- Nuevas tareas: `MAN-WORD-MIGRATION-002` y `MAN-IMG-GROUPS-AUDIT-003`, ambas EN EJECUCIÓN. No cerrar la migración hasta comparar los siete Word completos con todos los módulos y resolver cada omisión/ambigüedad.

- Auditoría de paridad: `scripts/auditar_paridad_word_html.py` amplió `MODULES` de M1–M10 a M1–M11 en commit `36864d746c0c92c87d3dc56e6bd29514a7acfb45`, para no omitir contenido ya existente en el módulo de respaldo. El workflow de extracción aún debe generar/publicar artefactos con el HEAD actualizado; no hay artefacto descargable confirmado de los runs anteriores consultados.


### MAN-CP-MAN-M2-INTRO-SECTION-001-REGISTERED
- Fecha: 2026-12-03. Rama: redesign/manual-ux-2026-11-30.
- Se audita M2 §2.1 «Introducción Técnica» en `modulos/modulo2.html`, líneas 28–42.
- Hallazgo: el texto vuelve a presentar el propósito general, público objetivo y alcance de todo el manual. No es duplicado literal de M1, pero repite su función introductoria y no contextualiza específicamente la sección de Sistemas GPS.
- M1 §«Propósito del manual» se usa como referencia de comparación.
- Auditoría registrada en `documentos/gestion/Auditoria_MAN-M2-INTRO-SECTION-001.md`; commit `d18ac7527233540c4bc681b13df85518bbbde044`.
- Tarea creada: MAN-M2-INTRO-SECTION-001. Pendiente reescribir exclusivamente M2 §2.1 como introducción temática de Sistemas GPS, sin duplicar la introducción general ni anticipar instrucciones no respaldadas.
- No se modificó contenido productivo en esta fase. Antes de implementación se exige respaldo exacto, diff acotado, Code Review y QA. `main` permanece intacta.


### MAN-CP-MAN-WORD-MIGRATION-002-BATCH-01
- Fecha: 2026-12-03. Rama: `redesign/manual-ux-2026-11-30`. Base protegida: `main`, sin modificaciones.
- Se recuperó el artefacto `fuentes-extraidas.zip` de Actions, con los siete TXT Word, el TXT PDF y el reporte `word_html_parity.md` (1,649 bloques). La paridad automática es orientativa; no se importan candidatos sin revisión manual.
- M1 §1.4: se integró el glosario de términos operativos desde Parte I. Se creó respaldo previo exacto en `documentos/gestion/respaldo_previo/modulo1.html.pre-MAN-WORD-MIGRATION-002`.
- M2 §2.1: implementación MAN-M2-INTRO-SECTION-001 en commit `51ccdb803de2f0e74f070c5e1f167372b5da62a0`. Respaldo exacto en `documentos/gestion/respaldo_previo/modulo2.html.pre-MAN-M2-INTRO-SECTION-001`, commit `8ad209b5a0ca1f2f4b07b5875decb64f2b1d7613`. La apertura ahora explica receptor satelital, comunicación móvil, plataforma y componentes, sin repetir la introducción general.
- M5 «Probador de línea»: se incorporaron las diferencias y limitaciones de probadores digitales/incandescentes, verificación con multímetro y precauciones sobre circuitos electrónicos, airbags y redes multiplexadas. Fuente: Parte I. Respaldo exacto: `documentos/gestion/respaldo_previo/modulo5.html.pre-MAN-WORD-MIGRATION-002`, commit `baf0578e346c05f38411486f55e91cface93ae5c`. Implementación: `75f2a91bd0d4c1b942bc88e96939ae9d7a7c4914`.
- M8 §8.3: se amplió el diagnóstico del relé con zumbido/vibración y la revisión de periféricos, basado en Parte VII. Respaldo exacto: `documentos/gestion/respaldo_previo/modulo8.html.pre-MAN-WORD-MIGRATION-002`, commit `3492391665ecb8546f600e97194b0307b1f2efa7`. Implementación: `165374c7976bad59e854832067c8687e463aec55`.
- QA run `47194816151` está en curso para navegación/teclado, responsive y axe. Run previo `47188744038` finalizó FAILURE; revisar sus logs y corregir antes de declarar PASS.
- Siguiente prioridad: seguir migrando omisiones confirmadas desde las siete partes Word y cotejar con el PDF; priorizar contenido operativo general y seguro. No extrapolar pinouts, colores, valores ni procedimientos específicos de modelo.


### MAN-CP-MAN-WORD-MIGRATION-002-BATCH-01-QA
- Run `47194816151`: navegación/teclado SUCCESS; axe-core WCAG SUCCESS; responsive FAILURE.
- Informe visual descargado, 69 ejecuciones: no se detectó overflow horizontal, imágenes rotas ni alt ausente en M1–M11; M2 renderizó correctamente en 390 y 1366 px. El fallo está concentrado en aserciones existentes de M3 (una imagen editorial no mide 260 px y conteo esperado de 5 pasos frente a 6) y en la carga del PDF de fuente en M11 que Chromium reporta como `ERR_ABORTED` al inspeccionar el embed. No son fallos causados por los cambios de M2/M5; revisar si las aserciones M3 están desactualizadas y filtrar el aborto esperado del PDF sin ocultar errores reales.
- No cerrar responsive como PASS hasta corregir/revalidar estos puntos. La migración editorial continúa en paralelo.


### MAN-CP-MAN-QA-RESPONSIVE-M3-M11-001 — corrección de instrumentación
- Fecha: 2026-12-03. Rama: `redesign/manual-ux-2026-11-30`. HEAD auditado: `94cd3fcb812b63c585cbfd2988e447c6f4670883`; `main` observada en `9371492ebe968f9b4f6913d1d6f5e319c5e063e9`, sin modificaciones.
- Run `47194816151`, artefacto `qa-visual-manual-97` ID `15767869034`: 69 ejecuciones; seis incidencias localizadas en M3 (altura genérica de composición compacta y conteo de pasos) y M11 (aborto esperado del PDF embebido).
- Respaldo exacto previo de `scripts/qa/visual-manual.cjs`: blob no versionado `eb8b1741da6dc3842b2fd0d350262ef88714c7b9`.
- Corrección: excepción de `.img-testigos-compactos`; conteo real de seis pasos M3 conservando siete imágenes en orden; decodificación de URL para reconocer el aborto esperado del visor PDF. Errores HTTP PDF >=400 permanecen bloqueantes.
- Sin cambios productivos. Navegación y axe del run 47194816151 SUCCESS; responsive FAILURE hasta repetir Actions.
- Siguiente: revisar el nuevo run y capturas; tras PASS, continuar lote 2 de `MAN-WORD-MIGRATION-002` y auditoría de grupos de imágenes M1–M11. `main` intacta.


### MAN-CP-MAN-WORD-MIGRATION-002-BATCH-02A — preparación logística M3
- Fecha: 2026-12-03. Rama: `redesign/manual-ux-2026-11-30`.
- Fuente DOCX Parte II verificada por blob SHA `ca4b40a7f713224b93b77fc8923445afa6a94cf0`, coincidente en HEAD y en el commit de extracción `e510c262b85e269b15b4897d55941c81cd39acf3`.
- Auditoría de `modulos/modulo3.html` §3.1.1: la lista previa resumía los materiales y omitía el detalle del arnés, formato de OT, estado de herramientas, terminales de tierra, relé con arnés y pulsador de señal negativa.
- Respaldo exacto previo: blob no versionado `b5ca13a6aeabb855b3dc97d49d4b828f883c3d5e`.
- Implementación: lista HTML semántica de ocho grupos; mantiene consumibles existentes y transcribe el requisito de no iniciar el servicio si falta un elemento.
- Sin cambios a imágenes, CSS, JS ni procedimientos de conexión. QA/Code Review pendientes.
- Próximo: revisar Actions del commit QA `d7a190dc62a8fb540f24287caceae3424d0a269a`; después ejecutar QA del lote y continuar con la siguiente omisión confirmada de Parte II. `main` intacta.


### MAN-CP-MAN-BETA-TESTS-M11-001 — cobertura Beta del módulo ST-907
- Fecha: 2026-12-03. Rama: `redesign/manual-ux-2026-11-30`.
- Auditoría: `documentos/gestion/Auditoria_MAN-BETA-TESTS-M11-001.md`; plan: `documentos/gestion/Plan_MAN-BETA-TESTS-M11-001.md`.
- Hallazgo: la lista Beta limitaba la cobertura de escritorio a M1–M10 y no comprobaba las vistas PDF originales del módulo M11.
- Respaldo exacto previo: blob no versionado `f6560e1978748031d5b281462180d6c62a2cab0d`.
- Cambio: cobertura escritorio M1–M11 y pruebas Beta específicas de visualización PDF, enlaces a páginas correctas, carga y overflow móvil/escritorio.
- Pendiente: ejecución manual en Beta desplegada. No se declara realizada.


### MAN-CP-MAN-QA-RESPONSIVE-M3-M11-001 — segunda iteración PDF
- Run `47196707030`, artefacto `qa-visual-manual-99`: 69 ejecuciones, solo dos fallos PDF M11 en 390/1366; las correcciones de M3 pasan. Causa: dos listeners adicionales en la suite productiva/presentaciones no compartían el filtro aplicado al listener inicial.
- Respaldo exacto del script previo a la segunda corrección: blob `85c81927a0aa2598aca749bedaa725e123aee81c` no versionado.
- Se corrigen ambos listeners; el control de respuestas HTTP >=400 se conserva. Navegación y axe SUCCESS. Pendiente nuevo Actions y revisión de capturas.


### MAN-CP-MAN-WORD-MIGRATION-002-BATCH-02B — auditoría Pelacables M5
- Fecha: 2026-12-03. Rama: `redesign/manual-ux-2026-11-30`.
- Fuente Parte II DOCX verificada: SHA `ca4b40a7f713224b93b77fc8923445afa6a94cf0`, coincidente en HEAD y commit de extracción.
- M5 §5.1 ya requiere comprobar que los filamentos no estén cortados o dañados; la fuente añade conservar la mayor cantidad posible, especialmente en líneas de alimentación y tierra.
- Auditoría/plan: `Auditoria_MAN-WORD-MIGRATION-002-BATCH-02B.md` y `Plan_MAN-WORD-MIGRATION-002-BATCH-02B.md`.
- Estado: auditada; implementación pendiente de respaldo exacto.


### MAN-CP-MAN-WORD-MIGRATION-002-BATCH-02B — implementación Pelacables M5
- Fecha: 2026-12-03. Rama: `redesign/manual-ux-2026-11-30`.
- Respaldo exacto previo de `modulos/modulo5.html`: blob no versionado `39bad30c222eb50c0d88bf0ac4eb93311733e5bf`.
- Se añade una sola viñeta en «Uso correcto» para conservar la mayor cantidad posible de filamentos, especialmente en líneas de alimentación y tierra, siguiendo Parte II Word.
- No se cambian las demás instrucciones, imágenes, CSS ni JS.
- Code Review estático: cambio acotado a una viñeta; pendiente Actions responsive, navegación, axe y Pages.
