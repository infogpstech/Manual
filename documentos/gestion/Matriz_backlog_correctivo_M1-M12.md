# Matriz de backlog correctivo — Manual M1–M12

- **Fecha:** 2026-12-07.
- **Rama:** `redesign/manual-ux-2026-11-30`; `main` no se modifica.
- **Origen:** `Auditoria_QA_Visual_Funcional_2026-12-07.md`, QA-VIS-001–089.
- **Fase:** consolidación y priorización; esta matriz no autoriza implementación.
- **Criterio:** se incluyen discrepancias confirmadas, decisiones pendientes y validaciones abiertas. Los cierres de auditoría por módulo no cierran automáticamente sus hallazgos individuales.

## P1 — decisiones técnicas antes de modificar procedimientos

| Alcance | Referencias | Decisión/validación requerida | Dependencia |
|---|---|---|---|
| GV58LAU: fusible aéreo, versiones y secuencia de conexión | QA-VIS-005, QA-VIS-009 | Confirmar el procedimiento específico por revisión/modelo y preservar la condición de versiones sin conector | Manual/ficha OEM o decisión técnica autorizada |
| GV75W: empalme directo frente a conservar conector | QA-VIS-006, QA-VIS-007 | Resolver la contradicción con la fuente y validar las especificaciones añadidas (IP67/maquinaria pesada) | Confirmación técnica/OEM |
| GV300 y modelos relacionados: puntos de tierra, colores y pines | QA-VIS-008, QA-VIS-061, QA-VIS-062 | Confirmar pinout y puntos de conexión antes de alterar tablas o instrucciones | Fuente vigente por modelo/revisión |
| Medición con probador de línea | QA-VIS-012, QA-VIS-017 | Resolver el criterio contradictorio M3/M5; no convertir el brillo en medición cuantitativa sin aprobación técnica | Decisión técnica del responsable |
| Servicio de micrófono y soldadura | QA-VIS-014, QA-VIS-015, QA-VIS-065 | Resolver la contradicción entre prohibición general y método fuente; confirmar conexiones MICP/AGND y ubicación | Decisión técnica del responsable |
| Alternador/sistema de carga | QA-VIS-025, QA-VIS-043 | Establecer prevalencia entre PDF y DOCX y alcance del contenido web | Decisión documental del responsable |

## P2 — fidelidad de contenido, estructura y recursos

| Módulo | Referencias | Trabajo por definir |
|---|---|---|
| M1 | QA-VIS-002, QA-VIS-003, QA-VIS-004 | Recuperar detalles condensados de competencias/glosario y resolver terminología GNSS sin cambiar términos por suposición |
| M1 | QA-VIS-024, QA-VIS-026 | Decidir el respaldo/alcance de conceptos eléctricos añadidos y cobertura de electrónica vehicular; no atribuirlos a fuentes que no los contienen |
| M1 | QA-VIS-032, QA-VIS-041, QA-VIS-044 | Clasificar semánticamente los triángulos de aviso y registrar el recurso/color correcto según consecuencia |
| M1 | QA-VIS-034 | Revisar títulos extensos y metatexto, conservando información técnica útil |
| M2 | QA-VIS-057, QA-VIS-060, QA-VIS-065, QA-VIS-066 | Resolver omisiones de figuras y detalles de micrófono, parlante, buzzer y sensores |
| M2 | QA-VIS-059, QA-VIS-068 | Revisar jerarquía de tablas y orden de figuras/modelos |
| M2 | QA-VIS-063 | Comparar escala y tratamiento visual del triángulo amarillo con la fuente |
| M2 | QA-VIS-064, QA-VIS-069 | Decidir el estado del bloque «Configuración de instalación estándar» sin respaldo localizado en las fuentes; no inventar atribución |
| M3 | QA-VIS-010, QA-VIS-011 | Revisar secuencia de recepción y discrepancia fuente Smart Key; mantener el procedimiento dependiente del fabricante |
| M3 | QA-VIS-042 | Revisar orden y ubicación de fotografías/diagramas de baterías; no reabrir la omisión QA-VIS-013, cerrada por verificación de imagen compuesta |
| M4/M5 | QA-VIS-016-M4, QA-VIS-016-M5 | Revisar afirmación «Norma Técnica» Western Union y medidas/especificaciones de herramientas sin respaldo |
| M6/M9 | QA-VIS-019, QA-VIS-020, QA-VIS-078 | Evaluar recuperación del método/figura del botón de pánico, umbral de un mes y condición REC; revisar 9.2 M9 sin inventar un caso no documentado |
| M6 | QA-VIS-022 | Confirmar si la repetición del recurso compuesto Lock/Unlock es redundante o cumple una función distinta |
| M11 | QA-VIS-080 | Completar la etiqueta del pin 87a azul en el diagrama y revisar la secuencia literal «\\n» |
| M12 | QA-VIS-081–086 | Revisar ubicación de la tabla de operación, colores LED, numeración duplicada, composición de fotografías, figura celular duplicada/pixelada y secuencia del encabezado 4.7 |

## P3 — navegación, responsive y presentación

| Alcance | Referencias | Trabajo por definir |
|---|---|---|
| Navegación global | QA-VIS-001 | Verificar sincronización del estado activo durante scroll manual, además de hash/enlaces |
| M1 | QA-VIS-029, QA-VIS-033 | Revisar justificación/alineación del propósito y tabla comprimida en móvil |
| M7 | QA-VIS-076 | Revisar espacios verticales de galerías y validar reproducción real de videos; captura negra automatizada no demuestra por sí sola un fallo |
| M1–M12 | QA-VIS-071, 073, 076–078, 080, 087 | C08 resuelve M2; C09 audita encabezados sin ID en M3/M4/M7/M8/M9/M11 y prepara offset responsive común con QA geométrico |
| M1/M2/M12 | QA-VIS-032, QA-VIS-041, QA-VIS-044, QA-VIS-063, QA-VIS-082 | Revisar tamaño, semántica, color y legibilidad de iconos/indicadores frente a cada fuente |

## P4 — aceptación Beta y controles manuales

- M12: ampliación manual de imágenes, teclado/axe y aceptación en dispositivo real siguen pendientes.
- M11: legibilidad de figura, tabla y comportamiento de ampliación en navegador/dispositivo real siguen pendientes.
- M1–M10: mantener abiertas las pruebas Beta físicas/manuales que no se cubren con render CI; consultar la lista Beta para cada módulo.
- No marcar PASS por métricas automatizadas cuando el requisito exige interacción, lectura o validación en hardware real.

## Hallazgos en espera de fuente o decisión

- QA-VIS-064/069 (M2): bloque sin correspondencia localizada tras cotejo DOCX; no eliminar ni reescribir hasta decisión.
- QA-VIS-079 (M10): no se identificó fuente directa para fabricantes/glosario/control documental; mantener alcance limitado.
- QA-VIS-078 (M9 §9.2): no se encontró desarrollo del caso de parabrisas térmico en las fuentes Word consultadas; no inventar procedimiento.
- QA-VIS-024/026 (M1): contenido ampliado sin correspondencia directa localizada; requiere aprobación técnica/editorial.

## Control de identificadores

QA-VIS-089 documenta las colisiones históricas. Utilizar los alias `QA-VIS-016-M4/M5`, `QA-VIS-023-HALLAZGO/EXTRACCION/MATRIZ`, `QA-VIS-024-CONTENIDO/OBSERVACIONES` y `QA-VIS-031-CAPTURAS/METODOS`. No renumerar ni borrar registros previos. Los nuevos hallazgos continúan desde QA-VIS-090.

## Criterio de salida

- [ ] Cada hallazgo no resuelto tiene decisión, prioridad, dependencia y criterio de aceptación.
- [ ] Las discrepancias técnicas están validadas por fuente OEM o responsable autorizado.
- [ ] Los cambios están divididos en tareas atómicas por archivo.
- [ ] Se prepara un plan de implementación por lotes.
- [ ] Se obtiene autorización expresa antes de modificar archivos productivos.

### Adenda — hallazgo P1 de ubicación JC371 (QA-VIS-090)
- Añadir a P1: resolver la contradicción de ubicación del equipo JC371: PDF p.7/Word p.8 indica parte inferior central; diagrama de esa página y paso 6 en PDF p.9/Word p.10 indican parte superior central detrás del retrovisor. La web conserva ambas indicaciones. No elegir una ubicación sin decisión técnica/OEM.
- La decisión de montaje JC371 es una dependencia independiente de los defectos visuales de M12 (QA-VIS-081–087); no cerrar la aceptación de ubicación hasta resolverla.


### Adenda — continuidad sticky MAN-CORR-C08/C09
- C08: QA-VIS-070 M2 completado; gap 31–32 px en 320/360/390/430/768/850 px.
- C09: causa común confirmada por inspección CSS/HTML en M3/M4/M7/M8/M9/M11; pendiente implementación global y prueba geométrica por módulo.


### Estado MAN-CORR-C09
- La regla CSS común ya cubre encabezados h2/h3/h4 sin ID en móvil/tablet.
- QA geométrico por módulo/viewport pendiente para QA-VIS-071/073/076/077/078/080.


### MAN-CORR-C10 — M11 ST-907
- Corrección descriptiva del pin 87a y literal `\n` implementadas.
- Estado de uso de pin 87a bloqueado por BLK-006 hasta validación técnica.


### MAN-CORR-C09 — títulos h1
- M11 visual run detectó h1 superpuesto; la corrección compartida incluye h1 del header/main y test M1–M12.
- Cierre pendiente de Chromium y revisión visual.


### Estado C09 — completado
- Offset sticky cubre h1–h4; QA M1–M12 en 390/768: 448 encabezados, gap mínimo 31 px, cero incidencias.
- Render M11 confirma h1 sin solapamiento en 360/390/768/1366.

### Estado C10 — parcial
- Corrección de etiqueta pin87a y literal HTML completada con QA PASS.
- Afirmación de no uso del pin87a bloqueada por BLK-006.


### MAN-CORR-C11 — P2 M12
- QA-VIS-081–086 implementadas; QA Chromium 390/768/1366 pendiente.
- QA-VIS-087 sticky ya resuelto por C09.
- QA-VIS-090 permanece bloqueada por validación técnica independiente.
