# Plan de implementación UX097 — iconos, advertencias y control documental

Fecha: 2026-12-02
Rama: `redesign/manual-ux-2026-11-30`
Checkpoint de inicio: MAN-CP-MAN-UX097-REGISTRATION

## Alcance
Registrar y ejecutar cuatro tareas independientes, con auditoría y respaldo antes de cualquier modificación funcional.

### MAN-UX-IMG-LOCK-001 — controles de seguros
- Confirmar disponibilidad, formato, dimensiones, transparencia y SHA-256 de los PNG originales de cierre y apertura.
- Mapear todas las instrucciones del manual que indiquen pulsar cierre/apertura del control remoto.
- Integrar el icono correcto en línea con el texto, con tamaño compacto y proporción conservada.
- Si los PNG no están disponibles, mantener la tarea bloqueada sin recrearlos ni sustituirlos por el WebP de conjunto.

### MAN-UX-INDICATORS-001 — testigo de motor y EPC
- Inventariar menciones y contexto en M1–M10.
- Diferenciar check-engine de EPC y de otros testigos específicos.
- Reutilizar recursos existentes únicamente cuando el significado visual corresponda; crear o integrar recursos OEM solo con fuente/licencia.

### MAN-UX-WARN-CLASS-002 — semántica de notas
- Revisar cada nota informativa/precaución/advertencia/peligro.
- Usar warning_icon.png para «Nota importante» y warning_icon1.png para riesgos cuya omisión pueda causar falla, daño o riesgo.
- Justificar cada clasificación por consecuencia técnica; no cambiar instrucciones subyacentes sin fuente/aprobación.

### MAN-UX-DOC-CONTROL-001 — historial al final
- Auditar ubicación actual, IDs, TOC, enlaces y dependencia de navegación.
- Trasladar el bloque al final del manual con exactamente cuatro registros: 1.0 PDF, 1.5 web, 1.6 rediseño web y 1.7 expansión web.
- No inventar fechas, responsables, aprobaciones ni versiones adicionales.

## Secuencia
1. Completar auditoría de imagen-flow/altura ya implementadas y QA estático disponible.
2. Auditar M7 y todas las menciones a cierre/apertura/testigos/EPC; verificar recursos originales.
3. Auditar todas las notas y su clasificación por riesgo.
4. Auditar control documental y navegación antes de reubicar.
5. Para cada cambio: respaldo exacto, cambio mínimo, comparación inversa, Code Review, pruebas estáticas y QA navegador si el entorno autorizado está disponible.
6. Actualizar Tareas_activas_7.md, Auditoría.md, CHANGESLOGS.md y checkpoint.md en cada commit.

## Restricciones y limitaciones
- No modificar `main`.
- No fabricar archivos de imagen ni inferir equivalencias EPC/check-engine.
- No modificar procedimientos eléctricos/vehiculares sensibles sin fuente OEM y aprobación técnica.
- No declarar QA visual/browser si no se ejecuta.
- La búsqueda web externa no está disponible en esta sesión; documentar esta limitación y no inventar referencias.

## Criterios de aceptación
- Iconos de seguros correctos, pequeños, inline, sin deformación ni interrupción del texto.
- Testigos usados solo en contexto semántico correcto.
- Todas las notas clasificadas y justificadas; icono coherente con nivel de riesgo.
- Control documental al final, cuatro registros exactos y navegación funcional.
- Diff acotado, revisión favorable, pruebas reproducibles y checkpoint actualizado.


## Auditoría MAN-UX-DOC-CONTROL-001
- M1 contiene la tabla de control dentro del acordeón de presaberes; M10 termina actualmente con el glosario 10.4.
- La navegación se construye dinámicamente desde los acordeones; mantener el panel M1 y añadir 10.5 en M10 evita cambiar el motor de TOC.
- Respaldo M1: 1b77c0285a77eb50ac15bb1996e30ed774624645. Respaldo M10: 1045550a7f5388f7372789d87c22e750d1182ef5. Ambos coinciden exactamente con los blobs originales.
- Se autoriza implementación de alcance mínimo: tabla de dos columnas, cuatro registros exactos, sin fechas ni autores.


## Resultado parcial MAN-UX-DOC-CONTROL-001
- Implementación estática M1/M10 completada con respaldo exacto, diff limitado y TOC dinámico sin cambios.
- Cuatro registros exactos y dos columnas; sin fechas/autores.
- Pruebas estáticas PASS. QA responsive y activación real del acordeón/TOC pendiente.


## Auditoría MAN-UX-IMG-LOCK-001 / MAN-UX-INDICATORS-001
- Iconos de control remoto: dos ubicaciones confirmadas en M7 (cierre en §16 paso 5; apertura en nota técnica del apartado de apertura). Los PNG individuales no existen aún en la rama, por lo que no se integra ni recrea el recurso.
- Testigos: M3 ya usa referencias visuales de testigos en encendido/inspección; M7 usa el icono de motor junto a su nota. EPC no aparece en el texto y no hay asset dedicado; no se infiere equivalencia con Check Engine.


## Auditoría MAN-UX-WARN-CLASS-002
- Mantener 8 cuadros de advertencia/peligro con warning_icon1 y 4 notas importantes con warning_icon, salvo los ajustes derivados de la auditoría.
- Destacar discrepancia de alimentación M2 y cautelas de batería/SRS en M5 con warning_icon1.
- Renombrar dos etiquetas PRECAUCIÓN en M3 a IMPORTANTE, conservando warning_icon, porque son notas de integridad documental y no riesgo de seguridad.


## Resultado MAN-UX-WARN-CLASS-002
- M2/M3/M5 actualizados por nivel de riesgo; comparación inversa byte por byte PASS.
- QA visual responsive pendiente.


## Verificación MAN-UX-WARN-CLASS-002
- Conteo estático final: 15 cuadros; 11 warning_icon1 y 4 warning_icon.
- M3 tiene dos notas importantes correctamente rotuladas.
- QA visual responsive pendiente.


## Estado consolidado y siguiente ejecución
- Control documental 10.5 implementado con cuatro registros exactos.
- Flotación contextual de figuras corregida y simulada localmente; falta QA visual real.
- Clasificación de notas aplicada; 15 cuadros (11 advertencias y 4 notas importantes).
- Iconos de seguros pendientes por falta de los PNG originales.
- Testigos de motor existentes conservados; EPC sin fuente/recurso identificado.
- Próximo: QA navegador; recuperar assets de cierre/apertura; luego continuar tareas UX096 no bloqueadas por OEM.


## Ejecución MAN-UX-IMG-LOCK-001 — 2026-12-02
- Revisión de rama: los dos PNG originales ya están disponibles en assets/images; ambos son PNG RGBA de 385 × 496 px. Blob SHA: cierre `3fddedb439eec12475725e66aa8ce292cfea5b01`; apertura `1ef42c5543ada7d9be67a98716709639e3c96e12`.
- Auditoría de M7: una mención de doble pulsación de cierre en §7.2.1 y una de doble pulsación de apertura en la nota técnica de §7.2.2. No se encontraron otras instrucciones equivalentes en M1–M10 según el inventario previo.
- Respaldo previo en memoria de trabajo: M7 blob `74e794426bb5c16a39da6c4b5facb50269df5b25`; CSS blob `e1efe44adac3b36d2bd9802852b71079e64ece43`. No se versionan copias temporales.
- Se conserva el WebP de Sleep Mode como referencia visual de secuencia; los dos PNG se integran como iconos inline independientes junto a sus instrucciones correspondientes.
- Estilo previsto: clase dedicada compacta, proporción conservada, alineación central y fondo neutro oscuro para mantener contraste de los trazos claros del PNG.
- No se modifica el texto del procedimiento, ni se alteran conexiones, pasos o condiciones técnicas.


## Actualización MAN-UX-IMG-LOCK-001 — aclaración de recurso fuente (2026-12-02)
- El usuario confirmó que el WebP con múltiples candados es un error de extracción y no debe mantenerse como imagen de referencia. Los recursos correctos son los dos PNG individuales: lock para cierre y unlock para apertura.
- Esta aclaración sustituye la decisión previa de conservar el WebP combinado. Se eliminó su contenedor de M7 y su representación de galería en el mockup; ambos PNG quedan inline junto a las instrucciones de pulsación.
- Búsqueda global en index, M1–M10, mockups M1–M10, CSS y JavaScript: 0 referencias restantes. El WebP huérfano fue eliminado en commit `786431b9712167b1e1303ae3e864eaca59a8b180`.
- Comparación inversa y Code Review estático PASS; CSS productivo y contenido técnico sin cambios. QA visual real pendiente.
- La tarea MAN-UX-IMG-LOCK-001 queda implementada estáticamente; conservarla abierta solo por QA visual responsive autorizado.


## Actualización MAN-UX-INDICATORS-001 — EPC (2026-12-02)
- Se localiza el PNG `assets/images/EPC_CHECK.png` (1303 × 539 px, RGBA), con el rótulo EPC en ámbar.
- Se incorpora únicamente como ejemplo visual en M3 §3.1.6, dentro de la verificación de testigos del tablero, después del panel general existente.
- Alt descriptivo literal y nota de variación por vehículo/consulta OEM. No se explica diagnóstico ni se equipara EPC con Check Engine.
- M7 conserva `m7_testigo_motor.webp` para el testigo de motor; no se modifica.
- Respaldos: M3 `8809f21f0ed8df5df57b6d7aee75722b379ab5b9`; mockup M3 `187a7cb13431afa99542eb8617101825ca14d588`. CSS sin cambios.


### Resultado MAN-UX-INDICATORS-001 — 2026-12-02
- EPC_CHECK.png integrado en M3 §3.1.6 junto a la verificación de testigos, con alt y nota cautelar de variación por vehículo/consulta OEM.
- M7 conserva el testigo de motor; EPC y Check Engine no se equiparan.
- Mockup M3 actualizado. Comparación inversa exacta; IDs duplicados 0; div balanceados; CSS sin cambios; Code Review estático sin bloqueantes.
- QA visual real pendiente. No se añaden diagnósticos ni procedimientos.


### Extensión MAN-UX-IMG-LOCK-001 — M3/M4 (2026-12-02)
- M3 muestra lock/unlock como leyenda de los botones del control remoto en la figura de controles.
- M4 incluye los iconos en las filas de verificación de bloqueo y apertura de seguros.
- M3/M4 mockups alineados; comparación inversa exacta; IDs y estructura balanceados; CSS productivo sin cambios; Code Review estático sin bloqueantes.
- Los iconos solo identifican los botones. No se generaliza su relación con bomba de combustible o ignición sin evidencia OEM específica. QA visual de navegador pendiente.


## Revisión visual final MAN-UX-IMG-LOCK-001 — hallazgo y corrección pendiente (2026-12-03)
- El mockup editorial M7 (blob 75329fa4abcfe4ab5a3ed84397125c5cc4d5592b) incluye el icono lock junto a la acción de cierre y el icono unlock junto a la acción de apertura.
- En producción M7 (blob actual 1f5a34cc3cefe10ab0b044b89ae8c2e44e1da971) solo aparece m7_sleep_mode_unlocks.png en §7.2.2; la acción «Accione el cierre remoto» de §7.2.1 paso 4 no tiene icono lock. Es una omisión visual confirmada, no un cambio técnico.
- Asset lock original disponible: assets/images/m7_sleep_mode_locks.png, blob 3fddedb439eec12475725e66aa8ce292cfea5b01, PNG RGBA 385×496 px. Asset unlock: blob 1ef42c5543ada7d9be67a98716709639e3c96e12.
- Respaldo exacto M7 antes de corrección: blob 1f5a34cc3cefe10ab0b044b89ae8c2e44e1da971.
- Corrección autorizada y acotada: insertar <img class="remote-control-icon" src="../assets/images/m7_sleep_mode_locks.png" alt="Icono del botón de cierre de seguros" /> inmediatamente después de «Accione el cierre remoto» en el paso 4. No cambiar texto, secuencia, condiciones OEM ni procedimientos.
- Después: comparar diff, validar referencias/alt/IDs, ejecutar Chromium responsive y actualizar checkpoint.


## Implementación puntual MAN-UX-IMG-LOCK-001 — 2026-12-03
- En M7 §7.2.1 paso 4 se agrega el icono original lock inmediatamente después de «Accione el cierre remoto».
- Se conserva el texto y procedimiento sin cambios; clase remote-control-icon (24 px) y alt contextual.
- Respaldo exacto M7 previo: blob 1f5a34cc3cefe10ab0b044b89ae8c2e44e1da971.
- Assets originales usados: lock 3fddedb439eec12475725e66aa8ce292cfea5b01; unlock 1ef42c5543ada7d9be67a98716709639e3c96e12.
- QA Chromium responsive pendiente.


## Cierre QA — M7/M10 y avisos — 2026-12-03
- M7: lock/unlock originales visibles en sus acciones, con alt y clase remote-control-icon; QA Chromium 390/1366 PASS.
- M10: control documental §10.5 con cuatro registros, dos columnas, sin fecha/autor; M1 sin tabla histórica.
- Advertencias: inventario actualizado 17 cuadros, 13 advertencias y 4 notas; iconos con dimensiones correctas.
- Run 47121400697: responsive 67/67, navigation 110/110; Pages 47121400273 SUCCESS; axe 0 violaciones pero REVIEW por tres incomplete. Screen reader, tablas y videos quedan en Beta.


## Cierre MAN-UX-IMG-LOCK-001 (2026-12-04)
- Los dos PNG originales existen en `assets/images/` y se utilizan una vez cada uno en M7, junto a la instrucción correcta.
- CSS `.remote-control-icon` conserva dimensiones inline compactas y alineación vertical; no se referencia el WebP combinado.
- QA responsive 84/84 PASS; navegación 156/156 PASS; M7 sin imágenes rotas/alt ausentes/errores; axe 0 violaciones, con `frame-tested` incomplete por YouTube; Pages PASS.
- Tarea completada.


## Cierre MAN-UX-DOC-CONTROL-001
- El control de versiones queda al final de M10 en el acordeón 10.5, con las cuatro versiones permitidas y dos columnas; M1 conserva su panel de presaberes.
- QA M10 390/768/1366 PASS, sin overflow/errores/recursos rotos; navegación 156/156 y responsive 84/84 PASS; Pages PASS.
- Tarea completada.
