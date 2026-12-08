# Lista de pruebas Beta — Manual Técnico GPS

**Propósito:** validar el manual desplegado en su entorno real. Esta lista es seguimiento posterior al despliegue y no bloquea la implementación, Code Review ni QA automatizado en Chromium.

## Antes de iniciar
- [ ] Confirmar URL y versión/commit desplegado.
- [ ] Registrar navegador, sistema operativo y dispositivo.
- [ ] Guardar fecha, responsable y evidencia de cada incidencia.

## Presentación y responsive
- [ ] Portada y navegación en móvil (360 y 390 px).
- [ ] MAN-UX-011: confirmar que «Manual de capacitación» queda en una línea y «Técnica» en segunda, centradas, sin recorte ni overflow a 360/390 px.
- [ ] Portada y navegación en tablet (768 px).
- [ ] MAN-UX-010/011: confirmar las dos líneas centradas del título y la presentación compacta de la portada a 768/1366 px.
- [ ] M1–M12 en escritorio (1440 px).
- [ ] M1–M12: comprobar en 320, 360, 390, 430, 768, 850, 1024 y 1440 px; repetir orientación vertical/horizontal y zoom en dispositivos físicos.
- [ ] Comprobar que no exista desplazamiento horizontal inesperado.
- [ ] Revisar alineación de títulos, párrafos, tarjetas, tablas, avisos e imágenes.
- [ ] Confirmar que diagramas, formularios e infografías se puedan leer y ampliar cuando corresponda.
- [ ] Confirmar que no haya imágenes rotas, recortes ni superposiciones.
- [ ] M11: abrir el manual desplegado en un navegador real y confirmar que la figura local del arnés ST-907 cargan en móvil y escritorio; comprobar zoom, proporción y ausencia de overflow horizontal.

## Navegación y operación
- [ ] Abrir cada módulo desde la portada.
- [ ] Probar índice, enlaces internos, enlaces profundos y retorno al inicio.
- [ ] Abrir/cerrar acordeones en móvil y escritorio.
- [ ] Verificar botones, enlaces y estados activos.
- [ ] Recorrer controles con teclado y comprobar foco visible.
- [ ] Revisar que el contenido no quede oculto tras el panel móvil.

## Contenido y medios
- [ ] M7: confirmar que los cuatro videos externos (Sleep Mode, bomba de combustible — método tradicional y tipo ignición, y motocicletas) cargan y reproducen el contenido esperado; registrar pantallas negras, errores o restricciones de acceso.
- [ ] Confirmar que cada imagen corresponde al paso o explicación junto a la que aparece.
- [ ] M2 §Serie GV300: confirmar que las vistas «IMAGEN 1» y «IMAGEN 2» aparecen antes de «IMAGEN 3» y que las figuras se leen completas.
- [ ] M11: confirmar que no hay visor PDF, iframe, embed, object ni enlace al PDF fuente en la interfaz.
- [ ] Revisar que los avisos críticos e importantes estén presentes y sean legibles.
- [ ] Comprobar títulos, numeración, tablas y pies de figura.
- [ ] Registrar cualquier discrepancia con módulo, sección y captura.

## Registro de resultados
- [ ] Clasificar cada hallazgo como bloqueante, importante o menor.
- [ ] Adjuntar captura y pasos para reproducir.
- [ ] No ejecutar procedimientos eléctricos del manual como parte de la prueba visual.
- [ ] Registrar resultados y crear tareas correctivas independientes.

**Criterio:** la ausencia de ejecución Beta no detiene el desarrollo. Las correcciones de seguridad que requieran fuente OEM/aprobación técnica conservan su propio estado y no bloquean tareas independientes.


## Accesibilidad manual post-despliegue
- [ ] M3: comprobar con lector de pantalla el orden de lectura de los datos de recepción, la advertencia ante discrepancias y las indicaciones Neutral/P; verificar foco y lectura de encabezados.
- [ ] M8 y M10: recorrer las tablas con teclado y lector de pantalla; comprobar asociación de encabezados, lectura de celdas y desplazamiento horizontal sin pérdida de foco.
- [ ] M7: revisar manualmente los reproductores externos que axe marca como incomplete y confirmar carga/reproducción de los cuatro videos.


## M11 — referencia visual ST-907 sin visor PDF
- [x] Confirmar estáticamente que la figura local del arnés existe en el repositorio y que M11 la referencia con alt y figcaption descriptivos; la tabla de pines también está presente.
- [x] Confirmar estáticamente que M11 no contiene visor PDF, iframe ni enlace al PDF fuente (no sustituye la prueba visual desplegada).
- [ ] Confirmar en navegador real que la figura aparece en móvil y escritorio.
- [ ] Ampliar la figura y comprobar legibilidad de las referencias, proporción y ausencia de recorte.
- [ ] Revisar la tabla de pines y registrar navegador, dispositivo, resolución, fecha y evidencia..


## M12 — Dashcam JC371
- [ ] Revisar texto, tablas e imágenes frente al DOCX y PDF fuente.
- [ ] Verificar carga y ampliación de imágenes en 360/390/768/1366 px.
- [ ] Verificar navegación, teclado, axe y ausencia de visor PDF.
- [ ] Validar ubicación de montaje antes de presentarla como definitiva.


## M12 — Dashcam JC371
- [ ] Comparar las 18 secciones HTML con el DOCX y el PDF de 15 páginas.
- [ ] Revisar las 29 figuras y sus 28 imágenes WebP únicas en el contexto correcto.
- [ ] Verificar carga y ampliación de imágenes en 360/390/768/1366 px.
- [ ] Verificar navegación, teclado, axe y ausencia de visor/enlace PDF.
- [ ] Confirmar que la ubicación controvertida no se presenta como definitiva.


## MAN-SOURCE-EXTRACT-SEPARATION-001 — extracción PDF/Word
- [ ] Confirmar que ninguna página PDF completa se publique como imagen.
- [ ] Comprobar extracción textual de PDF nativo y PDF escaneado mediante OCR.
- [ ] Comprobar que diagramas, iconos y señalizaciones se extraen como figuras independientes y conservan su texto integrado.
- [ ] Verificar orden de párrafos, tablas e imágenes en DOCX frente al documento original.
- [ ] Confirmar que cada imagen aparece junto a su explicación y que no existen notas de procedencia/editoriales en el contenido visible.
- [ ] Revisar carga, proporción, nitidez y ampliación a 360/390/768/1366 px.


## Resultados automatizados — MAN-SOURCE-EXTRACT-SEPARATION-001 (2026-12-03)

| Verificación | Resultado |
|---|---|
| Extracción PDF/Word y self-test | PASS |
| Cero páginas completas en artefactos | PASS |
| Orden DOCX párrafo/tabla/imagen | PASS |
| Responsive, 71 ejecuciones | PASS, 0 fallos |
| Overflow horizontal | 0 |
| Imágenes rotas | 0 |
| Imágenes sin alt | 0 |
| Navegación y teclado | PASS |
| Axe-core WCAG | Job SUCCESS; 1 violación moderada landmark-unique en M12, corrección en curso |
| Revisión manual en dispositivos físicos | Pendiente; no simulada |

M11 ST-907: dos imágenes WebP canónicas, sin duplicados; capturas revisadas a 390 y 1366 px. M12 JC371: 29 referencias y 28 WebP únicos; diagramas con rótulos conservados y capturas revisadas a 390 y 1366 px.


## M5 — herramientas, lote 2D
- [ ] Confirmar que la indicación del cúter orienta la hoja en dirección opuesta al cuerpo y al cableado interno.
- [ ] Verificar lectura y presentación de la sección en móvil y escritorio.

- [ ] M5: verificar que las precauciones de la remachadora describen las fallas por crimpeado incorrecto y la protección frente a humedad, vibración y corrosión.

- [ ] M2: comprobar en la versión física del GV300 la numeración, colores y funciones de los pines 4, 5, 7, 12, 15 y 16 contra la etiqueta/ficha de la revisión instalada.
- [ ] M2: confirmar que la nota aclara que las entradas/salidas programables no se conectan sin validar su configuración y que los cables no utilizados quedan aislados.

- [ ] M12: comprobar con lector de pantalla que las regiones de identificación, estados LED, accesorios y especificaciones se distinguen por sus nombres accesibles.


## Resultados automatizados — extracción y QA (2026-12-04, commit b92c3dd)
| Verificación | Resultado |
|---|---|
| Extracción PDF/DOCX, mapa e integradores M3/M5/M7/M11/M12/M4 | PASS — run 47254852055 |
| Auditoría de paridad Word→HTML | PASS — run 47254852055 |
| Navegación y teclado M1–M12 | PASS — run 47254852071 |
| Responsive Chromium | PASS — run 47254852071 |
| Axe-core WCAG M1–M12 | Job SUCCESS — run 47254852071; revisar informe y resultados incomplete, no equivale a cero hallazgos |
| Beta en dispositivos físicos y lector de pantalla | Pendiente; no simulada |

Artefactos publicados: fuentes-extraidas, fuentes-texto-trazabilidad, qa-visual-manual-137, qa-navigation-manual-137 y qa-accessibility-manual-137.


## M5 — coherencia de herramientas de desmontaje
- [ ] Confirmar en móvil y escritorio que la indicación de desarmadores reserva la herramienta plana a tapas/puntos de fijación compatibles y recomienda herramientas plásticas para clips de presión.


## QA automatizada — autoavance de acordeones (2026-12-05)
- Commit validado: 4c8484958c338dd66a895e7657965647e4232a17.
- HTML5 run 47485788240: SUCCESS; 154 mensajes informativos, 0 errores; node --check de JS PASS; CSS tinycss2 0 errores.
- Chromium run 47485788227: navegación/teclado 213/213 PASS; responsive 136/136 PASS, 0 incidencias; axe 26 escaneos, 0 violaciones y 0 críticas/serias, REVIEW por incomplete.
- Casos añadidos: no apertura al clic, autoavance al final, no cascada, scroll ascendente, cierre manual, hash directo, conservación de foco/hash y PageDown.
- Las pruebas físicas en vehículos, lectores de pantalla reales y validación en dispositivos GPS quedan como pruebas Beta manuales; no se marcan como realizadas por CI.


## M4 — verificación final y evidencias por servicio
- [ ] §4.4.2: comprobar que la indicación de verificar los LED remite a la documentación del modelo y la configuración del servicio; no presenta colores ni secuencias universales.
- [ ] §4.4.6: confirmar que la solicitud de pruebas y el envío de evidencias se describen mediante canales internos autorizados y destinatarios correspondientes.
- [ ] §4.4.7: comprobar que la lista Tracklink se distingue de la lista ControlCar y que ambas remiten al formulario vigente.
- [ ] Confirmar que el manual no publica IMEI/SIM reales, formularios completados, fotos de vehículos ni ubicaciones precisas del GPS o del botón de pánico.
- [ ] Verificar que las evidencias operativas reales se conservan únicamente en el sistema interno aprobado con acceso restringido. No usar datos reales ni fotografías sensibles en la prueba pública.


## QA automatizada — portada y secuencias visuales (2026-12-05, commit `3db59fae5f5de79bc38a9d251189adcbfa6272da`)
| Verificación | Resultado |
|---|---|
| HTML5 | SUCCESS — run 47526513685 |
| CSS | SUCCESS — run 47526513718 |
| Navegación/teclado | PASS — 230/230, run 47526513791 |
| Responsive Chromium | PASS — 136/136, 0 incidencias, run 47526513791 |
| axe-core | 28 escaneos, 0 violaciones y 0 hallazgos críticos/serios; REVIEW por comprobaciones incomplete |
| GitHub Pages build/deploy | SUCCESS — run 47526513015 |

Capturas finales: artifact `qa-navigation-manual-207.zip`, ID `15935029682` (`index-360.png`, `index-768.png`, `index-1366.png`). La inspección física en dispositivos reales y lector de pantalla sigue pendiente; CI no se considera sustituto de Beta.


## QA automatizada — matriz responsive de ocho anchos (2026-12-05, commit `da77eec631fd5f0bf815149af7db545bbef58a6f`)
| Verificación | Resultado |
|---|---|
| Responsive Chromium M1–M12 y M5 | PASS — 149 ejecuciones, 0 incidencias; run 47527518399 |
| Navegación/teclado | PASS — 230/230; run 47527518399 |
| axe-core | 28 escaneos, 0 violaciones/0 críticas-serias; REVIEW por incomplete |

La prueba física, orientación horizontal/vertical, zoom y lector de pantalla siguen pendientes; CI no sustituye Beta.


## Accesibilidad automatizada — transferencia de pendientes (2026-12-05)
- axe-core run `47541808858`: 28 escaneos, 0 violaciones, 0 críticas/serias; estado REVIEW.
- Revisión pendiente `color-contrast`: M10, M12, M2, M8 y prototipo editorial; 36 nodos agregados en anchos 390/1366. Las celdas/leyendas productivas de M2/M8/M10/M12 ya cuentan con medición runtime independiente (mínimo 13.57:1 en tablas y 14.82:1 en leyendas; sin centros cubiertos). El prototipo editorial queda pendiente de revisión visual manual.
- Revisión pendiente `frame-tested`: M7, 8 nodos en 390/1366; revisar reproductor externo cross-origin, nombre accesible, controles y carga. axe no puede inspeccionar su DOM interno.
- Mantener pendientes las pruebas con lector de pantalla real (M3, M7, M8 y M10) y dispositivos físicos. No marcar ejecutadas por resultados de CI.


## Seguimiento de accesibilidad — cierre de ejecución CI (2026-12-05)
| Verificación | Resultado |
|---|---|
| axe-core | SUCCESS — 28 escaneos, 0 violaciones, 0 críticas/serias; REVIEW por incomplete, run 47541808858 |
| Navegación y teclado | SUCCESS, job 145741521361 |
| Responsive Chromium | SUCCESS, job 145741521405 |
| GitHub Pages build/deploy | SUCCESS, run 47542200843 |
| Lector de pantalla real M3/M7/M8/M10 | Pendiente; no ejecutado por CI |
| Reproductor externo M7 (nombre accesible, controles y carga) | Pendiente de revisión manual; iframe cross-origin |
| Prototipo editorial: revisión visual de contraste | Pendiente de revisión manual |
| Pruebas físicas, orientación, zoom y uso real | Pendiente; no simuladas |

El resultado automatizado no equivale a conformidad WCAG global ni sustituye la aceptación Beta manual.


## M11 — reconciliación de prueba Beta ST-907 (2026-12-05)
- [ ] Verificar en navegador real que la figura local del arnés ST-907 carga correctamente, conserva proporción y permite leer las referencias en móvil y escritorio.
- [ ] Comprobar la continuidad visual del contenido M11, la tabla de pines y el pie/alternativo de la figura.
- [x] Auditoría estática: confirmar que M11 ya no contiene visor PDF/iframe; commit histórico de retirada `4063dceb7fcea7e2af7fe5077b604acb8c37a153`.
- Nota: se elimina de esta lista la comprobación de renderizado de dos PDF embebidos porque esos visores ya no existen en el HTML vigente. La comprobación real de figura/dispositivo sigue pendiente y no se marca como ejecutada por CI.


## Parte VII — reconciliación Beta posterior a lotes 21–24
- [ ] M4 §4.4.1: verificar comunicación, GNSS y cada periférico instalado, registrando correcto/con incidencia/no aplicable.
- [ ] M4 §§4.4.2–4.4.4: comprobar tendido del arnés, fijación, ausencia de tensión/rozamiento, conectores y reinstalación de paneles/mecanismos.
- [ ] M9 §§9.4–9.5: revisar navegación y lectura de desinstalación/reactivación; no utilizar datos reales IMEI/SIM ni fotografías sensibles en evidencia pública.
- [ ] M8 §8.4.5: confirmar que la advertencia de autodescarga no se interpreta como autorización para desconectar una batería instalada sin procedimiento OEM.


## M4 — criterio de aceptación de instalación en norma
- [ ] Confirmar que M4 §4.4.8 reúne seguridad, electricidad, arnés, componentes, integridad física, pruebas, documentación y limpieza.
- [ ] Verificar que una prueba obligatoria pendiente, falla sin corregir o documentación incompleta impide declarar la instalación aprobada.
- [ ] Comprobar en navegador real que el nuevo apartado 4.4.8 aparece en el acordeón correcto y mantiene lectura en móvil/escritorio.


## M8 — diagnóstico de no-arranque posterior a bloqueo
- [ ] Confirmar que el flujo indica detener nuevas pruebas y mantener el vehículo detenido en lugar seguro.
- [ ] Verificar que la identificación de fusible/relé remite al manual y diagrama OEM, sin asignaciones universales.
- [ ] Confirmar que solo se permite fusible del mismo tipo/amperaje y que no se sugieren puentes ni inversión de terminales.
- [ ] Comprobar que el caso se escala cuando la falla persiste o no se identifica el circuito.


## PDF — revisión de cobertura 63–115
- [ ] M7 §7.5: revisar en navegador la sección de localización de bomba/ignición y sus ejemplos específicos.
- [ ] M9 §9.1/9.3: verificar restricciones de vehículos y motocross 2T; confirmar que GPS Móvil aparece como alternativa cuando corresponde.
- [ ] M4 §§4.4.1–4.4.8: ejecutar checklist de pruebas, Monitoreo, tendido, paneles y aceptación en un vehículo de prueba autorizado.
- [ ] M8 §§8.2–8.4: revisar los flujos de no ubicación, no-arranque, movimiento falso, botón de pánico y batería.
- [ ] Medios: confirmar procedencia y variante de image15–17/image31; no incorporar imágenes con marca de agua ni diagramas genéricos de pinout.


## M1 — precisión GNSS y glosario (2026-12-05)
- [x] Revisión estática: M1 distingue GNSS/constelaciones, trilateración y comunicación móvil GSM/LTE.
- [x] Revisión estática: A-GPS se presenta como asistencia y no como sustituto de las señales satelitales.
- [ ] Revisar la legibilidad y el desplazamiento de las siete nuevas entradas del glosario en móvil y escritorio.
- [x] Revisión estática: IMEI e ICCID se definen como identificadores y su uso/registro se limita a canales o sistemas corporativos autorizados.
- Nota: los checks marcados corresponden al contenido HTML; la presentación y el desplazamiento siguen pendientes de Beta real.

## M2 — capacidades y conectores GV58LAU/GV75W (2026-12-05)
- [x] Revisión estática: las cuatro áreas funcionales se describen como capacidades posibles dependientes del modelo, accesorios, configuración y servicio.
- [x] Revisión estática: ante holgura, daño o falso contacto del GV75W, se indica suspender la instalación y solicitar un conector/arnés compatible; se prohíben empalmes directos como solución general.
- [x] Revisión estática: GV58LAU remite a la etiqueta/ficha técnica de la revisión instalada y descarta una secuencia universal basada solo en color.
- [ ] Verificar presentación responsive de los nuevos párrafos y listas en M2.


## M5 — multímetro digital y medición de corriente (2026-12-05)
- [x] Revisión estática: resistencia/continuidad se realizan solo con circuito desenergizado y aislado según el procedimiento del fabricante.
- [x] Revisión estática: la corriente se mide en serie; se prohíbe conectar el amperímetro en paralelo con la batería.
- [x] Revisión estática: se explican borne de corriente, límite del instrumento, fusible interno, rango inicial y exclusión de corrientes elevadas de arranque.
- [x] Revisión estática: al terminar, se indica desenergizar, retirar el instrumento y devolver la punta roja al borne de voltaje/resistencia.
- [ ] Verificar el procedimiento en práctica supervisada con un multímetro real; no se simula la prueba.


## M7 — medios originales de bomba e ignición
- [x] Integrar image15 (Ford Territory 2025, RY02), image16 (Ford Territory 2025, F29 10 A) e image31 (Honda Africa Twin 2022, FUEL PUMP 10 A) desde los medios originales, sin recreación.
- [x] Revisión estática de HTML: las tres figuras tienen texto alternativo, pie descriptivo y carga diferida; los pies conservan modelo/año y los valores fuente.
- [x] Confirmar estáticamente que image17 no se publica como figura y que su correspondencia exacta sigue pendiente.
- [x] Confirmar que el texto limita números, amperajes y ubicación a los modelos/años documentados y remite a verificación OEM.
- [ ] En navegador real, comprobar carga, proporción, legibilidad, recorte, pies y responsive en móvil/escritorio.


## M7 — lectura guiada de las referencias OEM (2026-12-05)
- [ ] En navegador, comprobar que las dos figuras Ford aparecen inmediatamente después del ejemplo Ford y que los cuatro pasos de lectura se entienden en móvil/escritorio.
- [ ] Confirmar que la figura Honda aparece junto a la referencia EFI y que el texto limita FUEL PUMP 10 A a Africa Twin 2022.
- [ ] Verificar carga, proporción, legibilidad y texto alternativo de las tres imágenes WebP.
- [x] Revisión estática: image17 no se presenta como figura y no se sugieren pruebas de corte, puentes ni pinouts universales.


## Reconciliación estática M7 — 2026-12-05
- Se marcan como verificadas únicamente las condiciones observables en el repositorio: rutas y figuras, alt, pies, carga diferida, límites de modelo/año y ausencia de publicación de image17.
- Las comprobaciones de carga real, proporción renderizada, legibilidad, recorte y responsive en navegador/dispositivos siguen sin marcar y requieren aceptación Beta real.


## Reconciliación estática M11 — 2026-12-05
- La figura `imagen st907_referencia_arnes2.png` está presente (blob `e8e377577aaefe415655c080b823f43d1dadead9`) y su HTML contiene alt y pie. La sección conserva la tabla de pines; no hay referencias PDF ni iframe.
- La verificación de carga en navegador, zoom, legibilidad, proporción y responsive continúa pendiente de Beta manual.


## Reconciliación estática M1/M2/M5 — 2026-12-05
- Se comprobaron los criterios textuales de GNSS/glosario, conectores GV58LAU/GV75W y uso seguro del multímetro directamente en los HTML vigentes.
- Las comprobaciones de lectura, desplazamiento, responsive y práctica con multímetro real permanecen abiertas. No se declara aceptación Beta visual ni práctica.


## M3 — aseguramiento del área de trabajo (revisión estática 2026-12-05)
- [x] Confirmar en HTML que M3 §3.1.3 contiene preparación/delimitación del área y condiciones de acceso despejado.
- [x] Confirmar que aparecen cinco verificaciones previas y la figura local `m3_aseguramiento_area_trabajo.webp` con texto alternativo.
- [ ] Cotejar los cinco criterios y la secuencia contra el documento DOCX fuente; la presencia en HTML no demuestra paridad completa.
- [ ] Validar la comprensión y aplicación de los criterios en un área de trabajo real, además de la presentación visual en móvil/escritorio.
- Nota: las marcas [x] corresponden exclusivamente a inspección estática del HTML, no a aceptación Beta práctica.


## M2 — unidades descontinuadas (2026-12-05)
- [x] Revisión estática: la definición contempla tanto el retiro de suministro para nuevas instalaciones como la obsolescencia de tecnología de comunicación, con 2G/apagón tecnológico como ejemplo contextual.
- [x] Revisión estática: se conserva el flujo de reemplazo por modelo vigente y reporte a Central de Monitoreo y a un superior ante fallas de comunicación, reinicios o daño físico.
- [ ] Confirmar en revisión editorial que el ejemplo de redes 2G se interpreta como caso contextual y no como regla universal de compatibilidad.
- Nota: las marcas [x] reflejan el texto del HTML y su comparación con la fuente; no constituyen prueba de operación de equipos ni aceptación Beta visual.


## M2 — guía de conexión rápida GV300 (2026-12-05)
- [x] Revisión estática: el texto indica comparar el arnés con la infografía lateral de la unidad antes de energizar.
- [x] Revisión estática: la comprobación queda condicionada a etiqueta y ficha técnica de la variante/revisión exactas; los conductores no utilizados deben aislarse individualmente.
- [ ] En una instalación de prueba autorizada, confirmar que el técnico identifica el arnés y consulta la documentación OEM de la unidad real antes de energizar; no usar pinouts genéricos.
- Nota: las marcas [x] reflejan presencia y alcance del texto HTML, no validación eléctrica de conexiones.


## M3 — aproximación inicial con el cliente (2026-12-05)
- [x] Revisión estática: M3 §3.1.4 contempla atención en taller y domicilio, saludo cordial, presentación del técnico y solicitud de llaves/control.
- [x] Revisión estática: se solicita documentación vehicular para confirmar los datos antes de continuar con la inspección.
- [ ] Comparar la infografía fuente de Parte II con la figura web y confirmar que no se omite ningún paso visual.
- [ ] Validar la secuencia en una recepción real supervisada y revisar su lectura en móvil/escritorio.
- Nota: las marcas [x] confirman solo presencia del texto HTML, no ejecución de recepción real.


## M3 — procedimiento de encendido y registro de testigos (2026-12-05)
- [x] Revisión estática: el procedimiento diferencia llave mecánica y Smart Key.
- [x] Revisión estática: para Smart Key, la activación de ignición/arranque remite a instrucciones OEM y evita fijar una secuencia universal de pulsaciones.
- [x] Revisión estática: se indica registrar en la hoja de trabajo los testigos que permanezcan encendidos después del arranque.
- [ ] Validar la secuencia con modelos de vehículo de prueba autorizados y confirmar que el procedimiento OEM se sigue correctamente.
- Nota: las marcas [x] verifican texto HTML; no representan arranque real ni aceptación Beta de vehículo.


## M3 — voltaje y verificación del sistema de baterías (2026-12-05)
- [x] Revisión estática: el contenido distingue sistemas de 12/24 V y explica configuraciones de baterías en serie/paralelo.
- [x] Revisión estática: la tensión se confirma con instrumento/documentación; no se recomienda inferirla por el brillo de un probador de línea.
- [x] Revisión estática: se incorpora la regla de no desconectar la batería durante la instalación y se limita el ejemplo Honda; no se indica conducir el vehículo para apagar testigos.
- [ ] Validar el flujo con un vehículo de prueba y responsable autorizado, sin desconectar batería ni ejecutar procedimientos no autorizados.
- Nota: las marcas [x] confirman contenido HTML; la práctica de campo permanece pendiente.


## M4 — higiene y limpieza durante/después de instalación (2026-12-05)
- [x] Revisión estática: el apartado 4.4.5 incluye protección de superficies, guantes cuando corresponda, orden de herramientas y retiro inmediato de residuos.
- [x] Revisión estática: incluye limpieza final, revisión de tablero/puertas/asientos/alfombras/consola, retiro de adhesivos ajenos a la instalación y checklist de entrega.
- [ ] Verificar en una instalación supervisada que el vehículo se entrega limpio, sin herramientas/residuos y con superficies en condición equivalente a la inicial.
- Nota: las marcas [x] confirman presencia del contenido en HTML, no una inspección física de vehículo.


## M5 — identificación de coaxial, fibra óptica y conductores comunes (2026-12-05)
- [x] Revisión estática: el contenido diferencia estructura y características de cables coaxiales, fibra óptica y conductores eléctricos comunes.
- [x] Revisión estática: se advierte sobre cables de sensores trenzados, circuitos SRS/airbag y líneas sensibles; no se recomienda cortar ni probar conductores desconocidos.
- [ ] Verificar la legibilidad de la figura comparativa en móvil/escritorio y validar el reconocimiento de conductores con práctica supervisada, sin intervenir líneas sensibles.
- Nota: las marcas [x] confirman presencia de contenido y advertencias en HTML, no una prueba práctica.


## M6 — desmontaje de paneles y almacenamiento de piezas (2026-12-05)
- [x] Revisión estática: se indican herramientas plásticas, localización de tornillos/retenciones ocultas y aplicación gradual de fuerza.
- [x] Revisión estática: se indica apagar el vehículo antes de desconectar periféricos, revisar seguros/orientación y no tirar de cables.
- [x] Revisión estática: se contempla proteger superficies, fotografiar conectores cuando sea necesario, ordenar piezas y reportar daños accidentales al superior.
- [ ] Validar el procedimiento en vehículo de prueba autorizado, incluyendo clips/fijaciones específicos del modelo y almacenamiento de piezas.
- Nota: no se recomienda aplicar lubricantes en clips sin validación de compatibilidad; las marcas [x] son verificaciones del HTML, no práctica de desmontaje.


## M3 — aseguramiento del área de trabajo / figura fuente image16 (2026-12-05)
- [ ] Confirmar que el workflow publica el artifact selectivo `parte-ii-image16-selectiva`.
- [ ] Verificar SHA-256 `61bbbe5d18d6e31b8d20f9fed98c3b05b566862716d0fbc34e9e651282433cad` y tamaño 1,751,641 bytes del PNG extraído.
- [ ] Comparar visualmente la figura fuente con `m3_aseguramiento_area_trabajo.webp`; registrar diferencias de contenido, no solo de formato/compresión.
- [ ] Confirmar que los cinco criterios textuales de M3 reflejan la figura sin omisiones ni añadidos.
- Nota: no se declara equivalencia visual hasta inspeccionar ambos recursos reales.


### M3 — aseguramiento del área de trabajo / figura fuente image16 (2026-12-05)
- [x] Extraer selectivamente el PNG fuente mediante workflow CI y verificar SHA-256/tamaño.
- [x] Comparar visualmente el PNG original con el WebP publicado: cinco bloques, textos, iconos, fotografías, marca y orden coincidentes; sin omisiones/añadidos detectados.
- [ ] Validar la comprensión y aplicación de los criterios en un área de trabajo real.
- [ ] Revisar presentación responsive en navegador/dispositivos móvil y escritorio.
- Nota: la comparación de archivos no equivale a aceptación práctica ni Beta responsive.


### M7 — fotografía de fusilera image17 Parte V
- [ ] Ejecutar extracción selectiva y verificar SHA-256/tamaño de image17.png.
- [ ] Revisar visualmente caja, etiquetas y elementos identificables frente al contexto fuente Ford Territory 2025.
- [ ] Confirmar si la variante fotografiada coincide con tabla image15 y esquema image16; si no es demostrable, mantener excluida.
- [ ] Si se aprueba su integración en una tarea separada, revisar presentación responsive en móvil/escritorio.
- Nota: no inferir compatibilidad ni publicar una correspondencia OEM que la imagen no demuestre.


### M7 — fotografía de fusilera image17 Parte V
- [x] Extraer selectivamente image17 y verificar SHA-256/tamaño.
- [x] Revisar la fotografía: caja de fusibles/relés y flecha naranja visibles.
- [x] Evaluar correspondencia con image15/image16: no se identifica de forma legible modelo, variante o referencia de caja; no queda demostrada la correspondencia exacta.
- [x] Decisión Beta/documental: mantener la imagen excluida; no publicar por inferencia.
- [ ] Reconsiderar únicamente si se obtiene evidencia OEM que identifique la variante y confirme la correspondencia.


### M3 §3.1.5 — cotejo de figura fuente Parte II V.4
- [x] Extraer image17 de Parte II y verificar SHA-256/tamaño (run `47562891291`, artifact `15951076975`).
- [x] Comparar PNG original con WebP M3: título, objetivo, ilustración, ocho componentes, pertenencias y registro fotográfico coincidentes.
- [x] Separar la lectura OCR adyacente de los pasos de encendido; no pertenecen a la imagen V.4.
- [x] Decisión: conservar el recurso actual; sin cambios productivos.
- [ ] Revisar presentación responsive y comprensión en Beta real.
- Nota: cotejo de archivo completado; no equivale a aceptación práctica/dispositivo.


### M3 §3.1.6.1 — figura de confirmación de identidad del vehículo
- [ ] Extraer image15.png de Parte II y verificar SHA-256/tamaño.
- [ ] Comparar visualmente con m3_identificacion_vehiculo.webp: campos, textos, iconos, orden y datos de ejemplo.
- [ ] Confirmar que la figura no incorpora ni omite requisitos de identificación frente a la fuente.
- [ ] Registrar decisión y mantener datos de ejemplo sin tratarlos como datos reales.


### M3 §3.1.6.1 — identidad del vehículo (revisión fuente)
- [x] Ejecutar extracción selectiva y verificar tamaño/SHA-256 (run `47563230602`, artifact `15950883092`).
- [x] Confirmar los seis campos de la fuente: marca, modelo, color, año, placa y VIN.
- [x] Confirmar que M3 documenta comparación con orden/documentos y detención/registro/reporte de discrepancias antes de intervenir.
- [ ] Recuperar WebP destino y comparar visualmente textos, iconos, orden y datos de ejemplo.
- [ ] Revisar presentación responsive en Beta real.
- Nota: la cobertura semántica no sustituye cotejo visual ni aceptación práctica.


## Reconciliación pendiente — Parte II V.5 / M3 §3.1.6 (2026-12-05)
- Fuente: Parte II DOCX §§V.5, párrafos 239–245; siete figuras image18–image24 (WMF/PNG/JPEG/EMF).
- Destino: M3 §3.1.6, procedimiento de encendido.
- Extracción selectiva instrumentada con validación individual de tamaño/SHA-256; CI y cotejo pendientes.
- Criterio: respetar diferencias de sistemas de arranque, mantener Smart Key sujeto al fabricante y revisar procedencia/atribución antes de publicar medios.


### M3 §3.1.6 — procedimiento de encendido (Parte II V.5)
- [ ] Ejecutar extracción selectiva de image18–image24 y verificar tamaño/SHA-256 de cada original.
- [ ] Inspeccionar las cinco figuras del párrafo 239 y las dos del párrafo 245; convertir copias WMF/EMF solo para visualización.
- [ ] Comparar secuencia de llave mecánica, Smart Key, pedales y registro de testigos con M3.
- [ ] Revisar procedencia, marcas de agua y atribución de recursos.
- [ ] Confirmar que M3 no fija pulsaciones Smart Key ni aplica embrague a todos los vehículos.
- [ ] Revisar responsive y legibilidad en Beta real.


### M2 — GV58LAU / rango de alimentación (MAN-WORD-MIGRATION-002-GV58LAU-VOLTAGE-001)
- [x] Confirmar tabla fuente de Parte I y lista existente en M2.
- [x] Incorporar rango 8–32 V en el conductor rojo, con alcance limitado al bloque GV58LAU y verificación de etiqueta/ficha técnica.
- [x] Revisar diff: una frase añadida, sin cambios adyacentes.
- [ ] Revisar presentación visual en escritorio/móvil.
- [ ] Confirmar el rango contra la ficha técnica/etiqueta de la revisión exacta de la unidad; no declarar validación OEM hasta disponer de esa evidencia.


### M3 — Parte II V.6–V.8 / testigos y funciones eléctricas
- [x] Confirmar cobertura textual de testigos del tablero y registro de los que persisten tras el arranque.
- [x] Confirmar instrucción de revisar, comunicar y registrar anomalías eléctricas.
- [x] Confirmar revisión de funciones disponibles y figuras relacionadas en M3.
- [x] Identificar duplicados de medios por SHA-256 para evitar repetición.
- [ ] Comparar visualmente image25/image26/image27–image30 con los recursos publicados en M3.
- [ ] Revisar legibilidad y composición responsive en móvil/escritorio.



### M3 §3.1.6 — V.5 / revisión estática del procedimiento de encendido
- [x] Inspeccionar el bloque M3 de preparación, freno de estacionamiento, transmisión, llave mecánica, Smart Key y registro de testigos persistentes.
- [x] Confirmar que M3 no fija pulsaciones Smart Key universales ni exige embrague en todos los vehículos.
- [x] Registrar la discrepancia de la presentación derivada sin trasladarla al procedimiento normativo.
- [ ] Extraer y verificar image18–image24 desde el DOCX original.
- [ ] Comparar los siete medios originales con los recursos publicados en M3 y revisar procedencia/atribución.
- [ ] Revisar responsive en móvil y escritorio.
- Nota: la revisión estática no equivale a cotejo visual primario ni a prueba práctica.


### M3 — Parte II V.6–V.8 / inspección visual secundaria
- [x] Inspeccionar las diapositivas 9–10 de la presentación derivada como referencia secundaria.
- [x] Confirmar cobertura temática general de testigos y grupos de funciones con texto/alt de M3.
- [ ] Cotejar image25/image26/image27–image30 del DOCX original contra assets M3.
- [ ] Resolver cualquier diferencia de agrupación solo con la fuente DOCX primaria.
- [ ] Revisar legibilidad y composición responsive en móvil/escritorio.
- Nota: no declarar equivalencia exacta por comparación con la presentación derivada.



### M3 §3.1.6.1 — identidad del vehículo / revisión secundaria
- [x] Inspeccionar la diapositiva 4 de la presentación derivada y confirmar los seis campos de identificación.
- [x] Confirmar cobertura textual en M3: marca, modelo, color, año, placa y VIN.
- [x] Confirmar regla de detener, registrar y reportar discrepancias antes de intervenir.
- [ ] Recuperar image15.png del DOCX original y validar tamaño/SHA-256.
- [ ] Comparar el PNG original con `m3_identificacion_vehiculo.webp`: textos, iconos, orden, composición y datos ilustrativos.
- [ ] Revisar responsive móvil/escritorio.
- Nota: la presentación derivada solo aporta referencia secundaria; no prueba paridad del original.



### M3 §3.1.6.1 — identidad del vehículo / cotejo primario
- [x] Recuperar artifact selectivo `15950883092` y verificar PNG original.
- [x] Confirmar tamaño, dimensiones y SHA-256.
- [x] Comparar visualmente image15 con `m3_identificacion_vehiculo.webp`: seis campos, textos, iconos, ilustración, marca, regla y distribución coincidentes.
- [x] Confirmar que los datos de ejemplo permanecen ilustrativos.
- [x] Decisión: conservar recurso M3; sin cambios productivos.
- [ ] Revisar responsive en móvil/escritorio y comprensión en Beta real.
- Nota: el cotejo de archivo no sustituye la aceptación práctica ni responsive.



### M3 — Parte II V.6–V.8 / contraste de assets secundarios
- [x] Visualizar `m1_inspeccion_de_vehiculo_12.png` y contrastar con lámina de tablero/mandos de presentación derivada.
- [x] Visualizar `m1_inspeccion_de_vehiculo_14.png` y `m1_inspeccion_de_vehiculo_15.png`; coinciden con los grupos de funciones de la diapositiva 10.
- [ ] Inspeccionar `m3_testigos_tablero_compacto.webp`; la descarga base64 recibida quedó truncada.
- [ ] Cotejar los originales DOCX image25–image30 con los recursos M3.
- [ ] Revisar responsive móvil/escritorio.
- Nota: revisión secundaria no sustituye cotejo primario.



### M3 §3.1.6 — V.5 / contraste visual secundario de assets
- [x] Visualizar los siete recursos actuales usados en el procedimiento de encendido.
- [x] Confirmar correspondencia temática con freno de estacionamiento, P/neutral, llave, testigos, pedal y Start/Stop.
- [x] Mantener Smart Key conforme al fabricante, sin adoptar pulsaciones fijas de la presentación derivada.
- [ ] Extraer image18–image24 del DOCX primario y verificar tamaño/SHA-256.
- [ ] Comparar cada original con su asset M3 y revisar procedencia/marcas de agua.
- [ ] Revisar responsive móvil/escritorio.
- Nota: la inspección secundaria no demuestra paridad primaria.



### M3 — recurso de testigos del tablero / incidencia de imagen
- [x] Comprobar referencia HTML a `m3_testigos_tablero_compacto.webp`.
- [x] Verificar tamaño reportado por GitHub (5,817 bytes) y cabecera RIFF/WebP (9,044 bytes declarados).
- [x] Confirmar que el decodificador no puede abrir el archivo.
- [ ] Recuperar image25.png original y verificar SHA-256/tamaño.
- [ ] Reconstruir WebP desde la fuente primaria y verificar que se decodifique.
- [ ] Comparar contenido y revisar presentación responsive.
- Nota: no usar imágenes de la presentación derivada como sustituto de la fuente original.



### M2 — GV58LAU / revisión visual de etiqueta
- [x] Inspeccionar la imagen M2 del equipo y registrar que el rótulo visible identifica rojo como VIN.
- [x] Confirmar que la etiqueta visual no contiene un rango numérico 8–32 V.
- [x] Mantener el rango únicamente en el bloque textual GV58LAU y sujeto a la revisión exacta.
- [ ] Confirmar 8–32 V con ficha técnica oficial/etiqueta de la unidad física correspondiente.
- [ ] Resolver la discrepancia documental «GV50Lau»/«GV58LAU» con evidencia OEM/editorial.
- [ ] Revisar el bloque en móvil/escritorio.
- Nota: la imagen respalda identificación de conductores, no la especificación de voltaje.


### M3 — MAN-IMG-ASSET-TESTIGOS-001 / recuperación secundaria local
- [x] Extraer xref125 de `Modulo 1.pdf`, página física 8 / impresa 28.
- [x] Verificar visualmente los siete símbolos y rótulos.
- [x] Generar WebP 889×377 (20,056 B); SHA-256 `ab7603ac32f8837ac490716fc2358f88b9e1599c8d410ceae2dcca35eb2b4fc2`.
- [x] Comprobar decodificación y coincidencia del tamaño RIFF con bytes reales.
- [x] Confirmar que M3 HTML mantiene referencia y texto alternativo correctos.
- [ ] Publicar el nuevo WebP en la rama de trabajo; el binario productivo sigue dañado.
- [ ] Recuperar DOCX image25 y cotejar; prevalece la fuente primaria.
- [ ] Revisar responsive móvil/escritorio y lectura en Beta.
- Nota: recuperación local secundaria; no equivale a paridad primaria ni a aceptación Beta.


### M3 — MAN-IMG-ASSET-TESTIGOS-001 / fuente primaria DOCX
- [x] Recuperar artifact de medios `15933803623`.
- [x] Extraer image25 y verificar tamaño/hash/dimensiones contra inventario.
- [x] Revisar visualmente siete testigos y precaución integrada.
- [x] Generar candidato WebP desde image25; decodificación e integridad RIFF PASS.
- [x] Extraer image26–image30 y verificar hash/tamaño/dimensiones; confirmar duplicados image27=image29 e image28=image30.
- [ ] Publicar WebP primario; el asset productivo sigue truncado.
- [ ] Cotejar image26–image30 con recursos M3 y verificar que no se dupliquen figuras.
- [ ] Ejecutar Beta responsive móvil/escritorio y revisar legibilidad.


### M3 — V.5 encendido y preparación del arranque / cotejo primario DOCX
- [x] Extraer image18–image24 y validar tamaño/SHA-256 contra inventario.
- [x] Comparar visualmente las siete figuras originales con los recursos vigentes M3; correspondencia de cada paso confirmada.
- [x] Verificar que WMF/EMF se inspeccionaron mediante copias y que los originales permanecen intactos.
- [x] Confirmar que no se adopta una secuencia fija de pulsaciones Smart Key; seguir instrucciones OEM del vehículo.
- [ ] Revisar legibilidad y distribución de las figuras en navegador móvil y escritorio.
- [ ] Validar el procedimiento en vehículo de prueba autorizado y bajo supervisión.
- Nota: el cotejo visual de fuente no equivale a prueba práctica ni a aceptación Beta.


### M3 — V.6–V.8 / cotejo visual primario DOCX
- [x] Recuperar image25–image30 directamente del artifact de medios del DOCX y validar los hashes/tamaños registrados.
- [x] Comparar image25 con el candidato WebP generado desde la fuente primaria; siete indicadores y precaución preservados, decodificación/RIFF PASS.
- [x] Comparar image26 con el recurso de inspección interior ya existente en M3/M1.
- [x] Confirmar duplicados image27=image29 e image28=image30 y su correspondencia con los dos grupos ya publicados; no duplicar medios.
- [x] Cerrar cotejo visual primario de fuente; no se requieren cambios HTML por contenido faltante.
- [ ] Publicar el WebP de image25 y verificar la recuperación del recurso en GitHub.
- [ ] Ejecutar Beta responsive móvil/escritorio en navegador y dispositivo.
- Nota: cotejo visual estático completado no equivale a reparación productiva ni aceptación Beta.


### M3 — Parte III §§9–12 / inspección y comunicación
- [x] Comparar inspección interior: paneles, parabrisas/polarizado, asientos/tapizados, herramientas y llanta de repuesto.
- [x] Comparar inspección exterior: carrocería, daños, faros, retrovisores, insignias y neumáticos.
- [x] Confirmar registro de anomalías en orden de trabajo.
- [x] Confirmar comunicación de observaciones, teléfono de contacto y firma del cliente.
- [x] Confirmar condición de completar inspección e informar al cliente antes de instalar.
- [ ] Ejecutar Beta visual responsive móvil/escritorio y prueba práctica supervisada.
- Nota: paridad documental/HTML estática completada; no equivale a aceptación Beta.


### Parte III — sección VI / consideraciones pre-instalación
- [x] Confirmar cobertura de 12/24 V, serie/paralelo y capacidad Ah.
- [x] Confirmar medición de tensión con multímetro; no usar brillo de probador como estimación de voltaje.
- [x] Confirmar selección de relé por tensión operativa.
- [x] Unificar criterio de desconexión de batería bajo procedimiento OEM, sin regla automática.
- [x] Añadir precaución para identificación/manipulación de CAN, coaxial y fibra óptica.
- [x] Revisar diffs y Code Review focalizado.
- [x] Validar sintaxis HTML de fragmentos modificados con HTMLParser.
- [ ] Validación práctica OEM y Beta visual móvil/escritorio.
- Nota: PASS estático no equivale a prueba en vehículo.


### Parte III — sección VII / desmontaje y ensamble de arnés
- [x] Confirmar herramientas plásticas, liberación de clips, tornillos ocultos y fuerza gradual en M5.
- [x] Confirmar fotos de orientación de conectores, almacenamiento ordenado y reporte de daños.
- [x] Confirmar ensamble, selección de calibre por especificación, tendido y protección del arnés en M4.
- [x] Retirar consejo genérico de lubricante; exigir compatibilidad OEM para plásticos/acabados.
- [x] Revisar diff y Code Review focalizado.
- [x] HTMLParser del fragmento modificado: PASS.
- [ ] Beta de desmontaje/reensamble en vehículo y validación de producto compatible.


### M7 — MAN-ELECTRICAL-CONTENT-102-LOTE31 / coherencia de relés (2026-12-06)
- [x] Confirmar que M7 §7.1 ya no publica el puente genérico 30–85 ni la activación negativa por pin 86 como procedimiento universal.
- [x] Confirmar que el caso Mitsubishi L200 2025 y sus figuras de cableado no permanecen en el contenido visible de §7.1.
- [x] Confirmar que se conserva la descripción general de terminales y la sección independiente de motocicletas.
- [x] Confirmar que el enlace de remisión a criterios OEM en §7.5 funciona y que no hay enlaces internos rotos.
- [ ] Revisión visual móvil/escritorio en navegador desplegado.
- [ ] Validación OEM para cualquier futuro procedimiento específico y prueba práctica solo bajo autorización técnica.
- Nota: verificación estática de contenido/HTML; no se realizó conexión ni prueba eléctrica.


### M7 — MAN-SRC-007A / bloqueo de arranque y medición IGN (2026-12-06)
- [x] Confirmar que el bloqueo de arranque se describe como impedimento de un nuevo arranque, no como método para detener un vehículo en marcha.
- [x] Confirmar que la medición IGN exige punto de prueba autorizado y método no invasivo, sin perforar aislamiento.
- [ ] Validar valores ON/START y secuencia de medición contra el diagrama OEM de cada variante aplicable.
- [ ] Revisión visual móvil/escritorio del módulo desplegado.
- Nota: corrección y revisión estática del texto; no se realizó medición eléctrica ni prueba en vehículo.


## M7 — rectificación de contenido fuente e imágenes (2026-12-06)

- [x] Restituir en M7 §7.1 la configuración general del relé y el caso particular Mitsubishi L200 GL 2025 desde la fuente Parte III.
- [x] Restituir las referencias a las figuras m2_configuracion_del_relee_3.png, _4.png y _5.png; los assets existen en assets/images/.
- [ ] Cotejar y migrar las imágenes originales faltantes de identificación de relés/fusibles de bomba de combustible e ignición.
- [ ] Incorporar las figuras fuente para señales de botones, Kill Switch/señal de ahogador, bloqueo de arranque, BCM y demás tipos de corte.
- [ ] Verificar que cada imagen conserve el contexto exacto de marca, modelo, año y variante, con pie explicativo.
- [ ] Ejecutar revisión visual real de M7 en móvil y escritorio tras completar la migración.
- [ ] Validación técnica/OEM y prueba práctica supervisada: pendientes; no marcar como aprobadas por la revisión estática.


## MAN-M7-IMG-SOURCE-001 — cobertura visual pendiente
- [ ] Push Start: figuras fuente para identificación de señal y configuración positiva.
- [ ] Bomba de combustible: leyenda de fusilera, fusible/relé, acceso posterior y conductor asociado.
- [ ] Alimentación de bomba: figuras de estados y comportamiento de las variantes documentadas.
- [ ] Ignición: identificación de relé/fusible, bobina y circuito IG1.
- [ ] BCM: figuras fuente y contexto del caso.
- [ ] Bloqueo de arranque: cable mecánico, circuito START y alimentación del switch.
- [ ] Motocicletas: fusible de ignición, Kill Switch, conductores de entrada/salida y recorrido.
- [ ] Señal de ahogador/CDI y relé de interfaz.
- [ ] Bomba EFI de motocicleta y ejemplo de fusible.
- [ ] Revisar cada imagen en móvil/escritorio, con texto alternativo y pie contextual.
- [ ] Prueba Beta visual real y revisión técnica/OEM cuando aplique.

### Integración parcial verificada
- [x] Imagen de referencia del botón Start/Stop añadida a la sección Push Start.
- [x] Imagen de referencia del mando Kill Switch añadida al apartado de motocicletas.
- [x] Diagrama de relé de pulso negativo para motocicleta añadido con advertencia de no extrapolar.
- [x] Comprobación estática: 17 referencias únicas, 0 recursos faltantes, div 35/35, p 65/65, figure 6/6.
- [ ] Completar el resto de imágenes fuente y ejecutar revisión visual móvil/escritorio.


## Norma de conservación y Ford Territory 2025 — seguimiento
- [x] Añadir norma: no retirar contenido ni imágenes salvo duplicado u obsoleto demostrado; documentos originales como fuente de verdad.
- [x] Retirar del contenido visible de M7 las referencias editoriales a archivos Word/PDF y notas internas de cotejo.
- [ ] Incorporar el archivo binario original de la fotografía de fusilera Ford Territory 2025 (image17.png) en assets/images, sin recreación.
- [ ] Mostrar la fotografía junto a la tabla RY02 y el esquema F29, con pie y texto alternativo.
- [ ] Revisar la visualización de la fotografía en móvil y escritorio y corregir la imagen que se ve negra.
- [ ] Completar figuras faltantes de bomba, ignición, BCM, START, Kill Switch y CDI/ahogador.


### Ford Territory 2025 — revisión de imágenes
- [x] Detectar que el bloque negro estaba en el margen de la tabla RY02, no en la fotografía física de la fusilera.
- [x] Aplicar recorte de presentación a la tabla RY02 sin reemplazar el archivo original.
- [x] Confirmar que la fotografía física original de la fusilera se ve correctamente al inspeccionar el recurso original.
- [ ] Incorporar la fotografía física original como asset independiente.
- [ ] Comprobar RY02, F29 y fotografía física en navegador móvil y escritorio.


### M7 — cobertura textual adicional
- [x] Comparación relé frente a fusible y consideraciones de bobina 85/86 añadidas.
- [x] Variantes Push Start señal única, doble y positiva añadidas.
- [x] Ejemplo ZNA Rich 6/Rich 7 incorporado como caso específico.
- [x] Ejemplos de cable de salida GPS GV310LAU azul y GV58LAU verde aclarados como referencias del equipo, no del cableado del vehículo.
- [ ] Comprobar las figuras originales que acompañan estos procedimientos y migrarlas sin omitirlas.
- [ ] Mantener en la migración image5/image6 con marcas de agua; revisar atribución sin eliminarlas.


### M7 — BCM y bloqueo de arranque
- [x] Diferenciar intervención sobre señal de ignición BCM y alimentación positiva del módulo.
- [x] Incorporar las dos configuraciones documentadas de relé para START y positivo del switch, con advertencias de aplicación específica.
- [ ] Incorporar y revisar las figuras originales asociadas.


### M7 — procedimientos de motocicletas
- [x] Ampliar identificación de entrada y salida del Kill Switch y recorrido hacia CDI/ECU.
- [x] Añadir criterios de calibre, ruta y detención ante pruebas que puedan apagar el motor.
- [x] Ampliar señal de ahogador/CDI y uso de relé de interfaz.
- [ ] Integrar fotografías originales de mando, cableado, CDI/ahogador y recorrido del arnés.
- [ ] Revisar visualmente el procedimiento completo en móvil y escritorio.


## Requisito visual transversal — MAN-M7-IMG-LAYOUT-002 (2026-12-06)
- [ ] Comparar cada grupo de figuras del módulo con su disposición original: dimensiones relativas, proporción, orientación, alineación, orden y posición respecto al texto.
- [ ] Confirmar que imágenes originalmente separadas no estén agrupadas en galería/carrusel/fila horizontal.
- [ ] En móvil, comprobar que las imágenes se adapten proporcionalmente, permanezcan completas y no generen scroll horizontal.
- [ ] Revisar escritorio y móvil; registrar las diferencias y no marcar el bloque como aprobado sin inspección visual.


### M7 — continuidad de ejemplos BCM e ignición (2026-12-06)
- [x] Confirmar que M7 incorpora Toyota Tacoma y Buick Envision como ejemplos de casos BCM, y Ford Territory híbrido como ejemplo de terminal negativo de bobina del relé de ignición.
- [x] Confirmar que los ejemplos se presentan como casos particulares y no como asignaciones universales.
- [ ] Cotejar e integrar las figuras originales asociadas a BCM/ignición.
- [ ] Verificar dimensiones, proporciones, alineación, orden y ubicación contextual de cada figura en móvil y escritorio.
- Nota: revisión documental/estática; no equivale a validación OEM ni prueba eléctrica.


### M7 — MAN-M7-IMG-LAYOUT-002 / tabla RY02 (2026-12-06)
- [x] Confirmar que la tabla RY02 se presenta completa, sin ampliación ni recorte CSS/inline.
- [x] Confirmar que el elemento conserva un contenedor de figura independiente y texto alternativo/pie.
- [ ] Verificar visualmente dimensiones relativas, alineación y proporción en navegador móvil/escritorio.
- [ ] Confirmar incorporación de la fotografía física original image17 junto a RY02/F29; permanece pendiente mientras no esté publicado el binario.
- Nota: revisión estática de HTML; no equivale a Beta visual real.


## MAN-MIGRACION-INTEGRAL-PDF-DOCX-001 — control de cierre de migración (2026-12-06)
- [ ] Inventario y hashes de las 14 fuentes verificados contra HEAD vigente.
- [ ] Extracción de texto, tablas, listas, notas, pies y figuras verificada por fuente.
- [ ] Partes Word I–VII cotejadas íntegramente con M1–M12.
- [ ] PDF consolidado cotejado íntegramente con las partes Word y el manual.
- [ ] Dos PDF históricos comparados y clasificados con evidencia, sin exclusión por su nombre.
- [ ] GPS Tracker ST DOCX/PDF migrado a M11 con texto y recursos pertinentes sin visor PDF.
- [ ] Dashcam JC371 DOCX/PDF migrado a M12 con contenido y medios pertinentes; discrepancias preservadas.
- [ ] Matriz final de cobertura sin omisiones confirmadas sin resolver.
- **Regla de secuencia:** no iniciar la auditoría/editoría visual global hasta que los puntos de migración e integridad anteriores estén completos.
- Las verificaciones de esta lista son puertas de control; no se marcan PASS sin evidencia trazable.


### MAN-M7-IMG-SOURCE-001 — Ford Territory image17
- [ ] Confirmar publicación binaria de `ford-territory-2025-fusilera-fisica.webp` y su referencia en M7 tras el workflow.
- [x] Preparar inserción contextual después de F29, con texto alternativo y pie, sin recreación.
- [ ] Continuar la migración de figuras originales restantes de Parte V.


### MAN-M7-IMG-SOURCE-001 — publicación binaria Ford Territory image17
- [ ] Confirmar que el workflow publique `assets/images/ford-territory-2025-fusilera-fisica.webp` (no basta con que el script la genere localmente).
- [ ] Confirmar que la ruta referenciada en M7 exista en el árbol Git.


### MAN-M7-IMG-SOURCE-001 — medios selectivos Parte V
- [ ] Confirmar publicación del artefacto `parte-v-m7-media-selective`.
- [ ] Inspeccionar todos los medios fuente incluidos y reconciliar cada uno con el contexto del DOCX y M7.


### MAN-MIGRACION-INTEGRAL-PDF-DOCX-001 — publicación M12
- [ ] Confirmar que el integrador Dashcam publique M12 sin rechazo non-fast-forward.
- [ ] Revisar el contenido de M12 frente al DOCX y PDF; la generación desde DOCX por sí sola no demuestra paridad PDF.


### MAN-M7-IMG-SOURCE-001 — lote Parte V image1–13 y image18–30
- [ ] Confirmar commit de los 26 medios originales y sus hashes.
- [ ] Confirmar que M7 referencia todos los recursos y que no hay rutas inexistentes.
- [x] Preservar QR originales y sus enlaces de video; no sustituir los QR por el reproductor embebido.
- [x] Mantener image13 compuesta como recurso original junto a los iconos lock/unlock individuales.
- [ ] Tras la migración de todas las fuentes, realizar cotejo editorial y visual global contra Word/PDF.


### MAN-M7-IMG-SOURCE-001 — medios Parte V publicados
- [x] 31/31 imágenes fuente de Parte V representadas en M7 (26 nuevos recursos y cinco recursos previamente migrados).
- [x] 48 referencias de imagen y 44 nombres únicos; cero referencias faltantes en el inventario requerido.
- [x] Hashes fuente validados para los 26 archivos originales copiados; se conservan los cinco recursos previos con trazabilidad.
- [x] QR de los cuatro videos conservados como imágenes y enlaces.
- [ ] Paridad textual Parte V con DOCX/PDF.
- [ ] Auditoría visual comparativa manual móvil/escritorio, que se realizará después de la migración integral.


## MAN-MIGRACION-EXTRACT-ALL-001 — cobertura real de fuentes
- [ ] Confirmar extracción de los siete DOCX de partes I–VII.
- [ ] Confirmar extracción del PDF consolidado y los dos PDF históricos.
- [ ] Confirmar extracción DOCX/PDF de GPS Tracker ST y Dashcam JC371.
- [ ] Confirmar que el comparador registra bloques de las siete partes (sin descartar `[PARRAFO N]`) y todos los PDF/DOCX disponibles.
- [ ] Revisar páginas OCR_NO_TEXT, páginas escaneadas y medios PDF pendientes.
- [ ] Crear matriz final de cobertura antes de modo auditor/editor.


### MAN-BATTERY-CONSISTENCY-M3-M5-001
- [ ] Confirmar que M3 y M5 no recomiendan desconexión general ni la presentan como alternativa para identificar líneas.
- [ ] Confirmar que la excepción queda limitada a aislamiento requerido por procedimiento OEM específico.
- [ ] Confirmar que se conserva la advertencia Honda: el técnico no conduce el vehículo para apagar testigos.
- [ ] Revisar consistencia con M4 y `Normas_repositorio.md`.


### M2 — cierre de cobertura textual Parte I
- [x] Confirmar definición de unidades descontinuadas con obsolescencia de red (ejemplo 2G) y flujo de reemplazo/reporte.
- [x] Confirmar cotejo del arnés GV300 con infografía lateral de la unidad exacta antes de energizar.
- [ ] Comparación visual manual de estos recursos con el Word/PDF, reservada para la fase auditor/editor posterior a la migración integral.


### MAN-DASHCAM-STRUCTURE-001 / MAN-DASHCAM-PDF-P15-001
- [ ] Confirmar publicación de los encabezados 01–06 y subsecciones 1.2, 4.1 Avisos y 4.7 Pruebas de funcionamiento.
- [ ] Inspeccionar el medio único del PDF Dashcam página 15 y decidir si contiene información que deba migrarse.
- [ ] Revisar los 14 medios PDF únicos de GPS Tracker ST y Dashcam frente a sus módulos.
- [ ] No marcar la migración PDF Dashcam completa hasta documentar el recurso de página 15.


### MAN-ELECTRICAL-CONTENT-102-LOTE30 — PDF pp.109–115
- [ ] Confirmar publicación del lote de texto M8 y que M9 §9.5 mantiene la reactivación.
- [ ] Revisar referencias a terminales 30/87a y cable blanco/café-pin85: siempre condicionadas al diagrama exacto.
- [ ] Confirmar que no se recomienda desconectar batería ni puentear conductores.
- [ ] Revisar recursos gráficos PDF únicos de las páginas cuando el artefacto selectivo se publique.

### MAN-PDF-DEVICE-MEDIA-SELECTIVE-001
- [ ] Confirmar que el workflow publique el artefacto `device-pdf-unique-media` tras corregir el delimitador TSV.


### M11/M12 — medios PDF únicos de manuales de dispositivo
- [ ] Confirmar que M11 incluye la fotografía interna del ST-907 con hash fuente verificado.
- [ ] Confirmar que el diagrama de arnés y el formulario de trabajo del ST-907 están representados; no duplicar el formulario manuscrito.
- [ ] Cotejar los 38 medios PDF únicos de Dashcam con las imágenes DOCX y M12.
- [ ] Confirmar que las figuras relevantes de componentes, cableado, fusilera, instalación y cámaras adicionales están representadas.
- [ ] Confirmar que M12 genera encabezados 01–06 y subsecciones 1.2/4.1/4.7 en cada ejecución del integrador.


### M11 — imagen interna ST-907 desde PDF
- [ ] Confirmar que la imagen interna del equipo corresponde al recurso PDF original y se muestra correctamente.
- [ ] Verificar que el diagrama de arnés y el formulario siguen presentes sin visor PDF.


### M11/M12 — cierre de migración de manuales de dispositivo
- [x] Cotejar 38 medios PDF únicos Dashcam con 33 imágenes raster Word y 29 referencias HTML; 28 recursos técnicos únicos están representados en M12.
- [x] Documentar exclusión de dos logotipos y ocho recursos negros/transparentes sin información visual útil.
- [x] Confirmar texto de Consideraciones finales PDF p.15 en M12.
- [x] Incorporar fotografía interna del ST-907 desde PDF p.1 image1 con SHA-256 verificado.
- [x] Confirmar diagrama de arnés, registro R2, tabla de pines y prueba de monitoreo limitada a ubicación en M11.
- [x] Confirmar candidatos automáticos 1.2 LED en M12.
- [x] Verificar integradores y Pages build/deploy exitosos.


### MAN-PDF-MEDIA-M4-M7-001
- [ ] Confirmar artefacto selectivo PDF páginas 41–42, 67–68 y 72–73.
- [ ] Cotejar recursos con M4/M7 y las fuentes Word; registrar los que ya estén representados.
- [ ] Verificar contexto Ford Territory 2025 y Yamaha WR155 sin extrapolar configuraciones.
- [ ] Confirmar QR/video y procedencia antes de enlazar o publicar.
- [ ] Revisar estructura y referencias de imagen tras integración.


### MAN-PDF-MEDIA-M4-M7-001
- [x] Extraer y revisar 14 medios PDF únicos de páginas 41–42 y 67–73.
- [x] Identificar duplicados visuales Ford Territory y motocicleta contra assets actuales.
- [ ] Revisar renders de páginas completas para resolver cuatro imágenes extraídas en negro.
- [ ] Integrar el diagrama de localización p.41 y la fotografía de ruta p.42 si el cotejo final confirma que no están representados.
- [ ] Añadir contexto Yamaha WR155 al recurso ya integrado si corresponde al mismo ejemplo.
- [ ] Ejecutar revisión estática de referencias y registrar cierre.


### M8 — PDF consolidado p.115: diagnóstico externo
- [x] Incorporar explicación de batería descargada y medición inicial de voltaje en reposo sin desconectar batería.
- [x] Incorporar terminales flojas, corroídas, sucias o con mal contacto.
- [x] Incorporar batería dañada con pérdida de capacidad de almacenamiento/descarga rápida.
- [x] Incorporar causas mecánicas relacionadas con compresión y sincronización.
- [ ] Confirmar HTML5/Pages tras publicar el cambio.
- [ ] Validar en Beta lectura y jerarquía de los nuevos subtítulos.

### M4/M7 — cotejo de medios PDF páginas 41–73
- [ ] Revisar en móvil y escritorio las dos nuevas figuras de M4: proporción, nitidez, contexto y pies.
- [ ] Revisar la figura Yamaha WR155 y la figura Italika DM150 en M7.
- [ ] Escanear el QR Yamaha WR155 desde el manual desplegado y confirmar que abre el video esperado.
- [ ] Confirmar que las imágenes no generan desbordamiento horizontal.


### Estado de QA automatizada de base — run 47680583399
- Navegación/teclado: PASS.
- axe-core: FAIL, 4 violaciones (estructura de listas/figuras en M7 y contraste en M10/M12/M2/M8); revisar en etapa de auditor/editor.
- Responsive: FAIL, 24 incidencias en 149 ejecuciones; revisar artefacto y repetir después de la integración final M4/M7.
- [ ] Confirmar QR Yamaha corregido y escaneable desde la versión desplegada.
- [ ] Repetir QA HTML5, accesibilidad y responsive después del recorte corregido.


### Repetición del integrador M4/M7
- [ ] Confirmar que el recorte QR corregido se genera y se registra sin error.
- [ ] Confirmar publicación del artefacto historical-pdf-media con 37 recursos.
- [ ] Repetir HTML5/Pages y QA visual después del commit final.


### M7 — Ford Territory 2025: procedencia y orden de figuras
- [ ] Confirmar que el rótulo de procedencia del manual de usuario Ford Territory 2025 aparece junto a F29.
- [ ] Comparar el orden de figuras con PDF y Word; no modificarlo sin cerrar el cotejo de ambas fuentes.


### MAN-PDF-MEDIA-M4-M7-001 — inspección del artefacto selectivo
- [x] Artefacto del run `47678069602` completado y 14 recursos inspeccionados.
- [x] Figuras M4 p.41/p.42 representadas en el módulo.
- [x] Figuras M7 de advertencia, Ford Territory, Yamaha WR155 e Italika DM150 cotejadas con recursos actuales.
- [x] QR Yamaha decodificado y destino coincidente con el enlace M7.
- [ ] Resolver p.73 img003: comparar la variante de relé con los diagramas existentes y migrar si es exclusiva.
- [ ] Revisar los cuatro recursos oscuros en el render de página completa para descartar pérdida de visualización.
- [ ] Revisar orden de figuras Ford y responsive M4/M7 en la fase auditor/editor.


### MAN-HISTORICAL-PDF-MIGRATION-001 — comparación visual
- [x] Confirmar artefacto corregido con 37 imágenes únicas y revisar hoja de contacto.
- [x] Asignar mapeo preliminar por página a M2–M7.
- [ ] Cotejar uno a uno con los 221 medios Word y los assets M1–M12.
- [ ] Revisar los 10 medios no estándar WDP/WMF/EMF.
- [ ] Integrar las imágenes exclusivas vigentes o justificar cada exclusión.


### MAN-HISTORICAL-PDF-CROSSCHECK-002
- [ ] Run de extracción actualizado termina SUCCESS.
- [ ] Confirmar artefactos `docx-media-verified` (221), `docx-media-nonstandard` (10) y `manual-assets-current`.
- [ ] Comparar los 37 medios PDF históricos con DOCX y HTML actuales; documentar coincidencias exactas, equivalencias visuales y recursos exclusivos.


### MAN-PDF-MEDIA-M4-M7-003
- [ ] Integrar diagrama original PDF p.73 img003 en M7 junto a señal Shock.
- [ ] Confirmar hash SHA-256 y tamaño del PNG copiado.
- [ ] Confirmar pie conserva «No es necesario cortar ningún cable» y limita el ejemplo al circuito representado.
- [ ] Verificar que el integrador es idempotente y que no duplica la figura.


### MAN-EXTRACTION-URL-DECODE-001
- [x] Diagnosticar fallo de extracción: ruta `src` percent-encoded no se resolvió.
- [ ] Repetir extracción y confirmar publicación de `manual-assets-current`.
- [ ] Confirmar éxito completo del job y conservar artefactos de comparación.


### MAN-PDF-HISTORICAL-UNIQUE-IMAGE-001
- [ ] Integrar fotografía original del interruptor de encendido PDF histórico II p.25 img001 en M7.
- [ ] Validar tamaño (577,445 bytes) y SHA-256 `8587ad985594b45e8f40885b4b8c9841fa5fc0f2817a2e72b757683c8d031a39`.
- [ ] Añadir pie contextual: la foto no identifica por sí sola 12V+, ACC, IGN ni START; validar con diagrama y método no invasivo.
- [ ] Verificar inserción idempotente del integrador y presentación responsive.

### MAN-PDF-MEDIA-M4-M7-003
- [ ] Integrar diagrama original PDF consolidado p.73 img003 (69,768 bytes; SHA-256 `136db1811ae1fa26c4f9bd5e94303a331ed1355e7d4910b91987d35d02687681`).
- [ ] Conservar la leyenda «No es necesario cortar ningún cable» y limitarla al circuito representado.


### MAN-PDF-MEDIA-M4-M7-004
- [ ] Ejecutar integrador M4/M7 y validar tamaño/SHA de ambos recursos.
- [ ] Confirmar las dos nuevas referencias de imagen en M7 sin duplicados.
- [ ] Confirmar HTML5/Pages y ausencia de enlaces rotos.
- [ ] Revisar ambas figuras y pies en móvil/escritorio.


### MAN-PDF-MEDIA-M4-M7-004 — corrección de publicación
- [x] Diagnosticar fallo: PNG generados no estaban incluidos en `git add`.
- [ ] Repetir workflow y confirmar que M7 y los dos assets se publican en el mismo commit.
- [ ] Confirmar Pages build/deploy SUCCESS.


### MAN-PDF-MEDIA-M4-M7-004 — publicación directa
- [x] Confirmar staging correcto: commit local incluyó ambos PNG y cambios HTML.
- [ ] Repetir workflow con push directo fast-forward, sin pull/rebase sobre artefactos no rastreados.
- [ ] Confirmar commit remoto y Pages deploy.


### MAN-PDF-MEDIA-M4-M7-004 — validación de push
- [x] Identificar y retirar las dos llamadas a `git pull --rebase` que impedían publicar commits de integración.
- [ ] Repetir extracción/integración y confirmar push remoto fast-forward.

### MAN-PDF-HISTORICAL-UNIQUE-IMAGE-001 — integración
- [x] Integrador copia el PNG histórico II p.25 con tamaño/SHA validados.
- [x] Figura incluida en M7 junto al bloque 12V+/ACC/IGN/START.
- [x] Pie evita inferir señales por la imagen y exige diagrama/método no invasivo.
- [ ] Revisar presentación móvil/escritorio y lectura del pie.

### MAN-PDF-MEDIA-M4-M7-003 — integración
- [x] Integrador copia el PNG PDF p.73 con tamaño/SHA validados.
- [x] Figura incluida en el bloque de señal Shock y conserva la leyenda «No es necesario cortar ningún cable».
- [ ] Revisar legibilidad del diagrama en móvil/escritorio.


### MAN-DOCX-NONSTANDARD-MEDIA-001
- [x] Convertir y revisar visualmente los 10 medios no estándar sin alterar originales.
- [x] Registrar nueve decisiones de duplicación/no publicación.
- [ ] Confirmar si `Manual_Borrador_parte_II__hdphoto1.wdp` está referenciado en OOXML y determinar su destino.
- [ ] Ejecutar prueba final de referencias una vez resuelto el WDP pendiente.


### MAN-DOCX-NONSTANDARD-MEDIA-001 — relaciones OOXML
- [ ] Run actualizado termina SUCCESS y publica `docx-nonstandard-reference-audit`.
- [ ] Revisar estado REFERENCED/ORPHAN_NO_RELATION de `Manual Borrador_parte II.docx` hdphoto1.wdp.


### Migración de medios DOCX no estándar
- [ ] Verificar que el artefacto incluya los 11 medios que reporta la auditoría OOXML, sin omisiones.
- [ ] Confirmar conversión visual de WDP/WMF/EMF y correspondencia con el contexto original.
- [ ] Comprobar que cada recurso útil esté representado en el módulo correcto o tenga una exclusión documentada.


### MAN-HISTORICAL-PDF-CROSSCHECK-002 — verificación documental
- [x] Artefacto histórico corregido contiene 37 medios únicos.
- [x] Contrastar los 37 medios con 166 assets actuales; 36 coincidencias SHA-256 y un recurso único ya integrado en M7.
- [x] Confirmar referencias de imagen de M1–M12 y registrar las decisiones en auditoría.
- [x] Run de extracción 47693991502 SUCCESS.
- [ ] Resolver contexto OOXML de las cuatro relaciones WDP pendientes antes de cerrar el lote DOCX.
- [ ] En fase posterior, revisar visualmente orden, pies, escala y responsive de las figuras; esta prueba no reemplaza la migración.

### MAN-DOCX-NONSTANDARD-OOXML-002 — verificación de medios
- [x] Confirmar 11/11 relaciones WDP/WMF/EMF con estado REFERENCED.
- [x] Confirmar 11/11 archivos presentes en el artefacto corregido.
- [x] Confirmar duplicado binario Parte II hdphoto2 / Parte I hdphoto1 mediante SHA-256.
- [ ] Recuperar contexto y destino de rId13, rId23, rId25 y rId27.
- [ ] Verificar si el relé gris y las imágenes de relés/prueba eléctrica requieren integración adicional.


### MAN-OOXML-CONTEXT-001 — prueba de trazabilidad
- [ ] Workflow SUCCESS con TSV OOXML ampliado.
- [ ] El TSV registra usos y párrafo de contexto para las 11 relaciones.
- [ ] Confirmar que rId13/rId23/rId25/rId27 quedan asociados a párrafos y texto legible.
- [ ] Validar que el informe no clasifique como huérfano un recurso con relación presente y uso en el XML.


### MAN-DASHCAM-PUSH-002 — concurrencia de publicación
- [x] Confirmar que el run 47695257183 falló por rebase automático en CHANGESLOG.md.
- [x] Verificar que el integrador ya no ejecuta pull/rebase.
- [ ] Repetir el workflow desde el HEAD actualizado y confirmar push fast-forward de M12.
- [ ] Confirmar que no se alteró main.


### MAN-DOCX-WDP-M7-003 — ejecución de integrador
- [ ] Confirmar conversión de los tres WDP a PNG y hash de origen.
- [ ] Confirmar referencias y pies en M7, sin duplicados.
- [ ] Verificar lectura en móvil/escritorio y Pages build.
- [ ] Revisar técnicamente en fase editorial el uso de brillo del probador como referencia de voltaje.


### MAN-WDP-WORKFLOW-YAML-001 — sintaxis y compilación
- [x] Corregir trigger YAML con salto de línea real.
- [x] Añadir el integrador WDP a py_compile.
- [ ] Confirmar run SUCCESS y conversión de medios.


### MAN-WDP-M7-004 — verificación de publicación
- [ ] Confirmar que el HEAD remoto contiene las tres referencias WDP en M7.
- [ ] Confirmar que los tres PNG existen y no están vacíos.
- [ ] Confirmar que los pies y textos alternativos están presentes.


### MAN-WDP-M7-005 — staging y publicación
- [ ] Confirmar staging de M7 y los tres PNG en el commit del integrador.
- [ ] Confirmar referencias y tamaños remotos después del push.


### MAN-DOCX-WDP-M7-006 — validación de publicación
- [x] Confirmar tres PNG publicados en assets/images.
- [x] Confirmar las tres referencias en modulo7.html.
- [x] Confirmar workflow de extracción SUCCESS.
- [ ] Confirmar Pages build 47697588816.
- [ ] Revisar legibilidad de marcados de relé y comportamiento responsive.


### MAN-PARIDAD-PARTE-I-001 — término de glosario M10
- [ ] Confirmar visualización del término 19 en el glosario M10.
- [ ] Revisar que no duplique «Datos de Orden de Trabajo».
- [ ] Confirmar el ajuste de la lista numerada y navegación responsive.
- [ ] Mantener sin publicar una tabla GV50Lau separada hasta validación del modelo.


### MAN-PARTE-III-CABLES-001 — ejecución del integrador M4
- [ ] Confirmar workflow SUCCESS y publicación de image41/image42.
- [ ] Confirmar que M4 muestra calibre 16, calibre 22 y la advertencia de sustitución.
- [ ] Revisar imágenes y pies en móvil y escritorio.


### MAN-PARTE-III-CABLES-002 — reintento de publicación
- [ ] Confirmar push fast-forward del commit con M4 y dos PNG.
- [ ] Confirmar registro actualizado de checkpoint y tareas.


### MAN-MIGRACION-WDP-M4-M12-007 — validación del lote integrado
- [x] Workflow de extracción 47698792160 SUCCESS.
- [x] Verificar artefacto con las 11 relaciones OOXML y 11 archivos fuente no estándar.
- [x] Verificar referencias y assets WDP en M7.
- [x] Verificar texto, advertencia y dos imágenes de calibre/empalmes en M4.
- [x] Confirmar commit de integración Dashcam M12.
- [ ] Confirmar Pages build/deploy posterior a los commits M12/WDP/M4.
- [ ] Revisar legibilidad y responsive de las figuras nuevas en Beta móvil y escritorio.
- [ ] Continuar paridad semántica de las fuentes restantes antes de auditoría visual global.


### MAN-PARIDAD-PARTE-VI-001 — viabilidad del bloqueo remoto en M4
- [ ] Confirmar que la sección distingue ubicación GPS y bloqueo remoto.
- [ ] Revisar que vehículos eléctricos/alta tensión no reciben instrucciones de intervención.
- [ ] Verificar que los criterios se leen correctamente en 360/390/768/1366 px.
- [ ] Confirmar navegación, encabezados y ausencia de desbordamiento.


### MAN-PARIDAD-PARTE-VII-001 — periféricos y uniones
- [ ] Revisar en Beta la ubicación y figuras de micrófono/parlante en M2.
- [ ] Confirmar que las referencias de pines de audio y buzzer mantienen advertencia de verificación por modelo/revisión.
- [ ] Resolver técnicamente la discrepancia de empalme tipo «cola de rata».
- [ ] Continuar triage de los candidatos restantes de Parte VII.


### MAN-A11Y-M7-M12-001 — listas y encabezados
- [ ] Confirmar axe-core sin violaciones de lista en M7.
- [ ] Confirmar axe-core sin salto de encabezado en M12.
- [ ] Revisar visualmente las figuras dentro de listas en M7 para asegurar que no alteran el diseño.
- [ ] Revisar resultados incomplete de iframes y contraste.



### MAN-PARTE-VII-PARKING-AREA-CLEANUP-001 — limpieza del área de estacionamiento
- [ ] Confirmar que M4 §4.4.5 indica revisar el área donde estuvo estacionado el vehículo y retirar restos de cable de la instalación.
- [ ] Comprobar que el punto no duplica la lista de residuos dentro del vehículo ni altera el resto del apartado.
- [ ] Revisar legibilidad en móvil y escritorio durante la Beta del módulo M4.


### MAN-PARTE-VII-GPS-STARTUP-001 — puesta en marcha del dispositivo
- [ ] Confirmar que M4 indique asegurar el conector y esperar el inicio/comunicación antes de continuar con las pruebas.
- [ ] Verificar que los indicadores LED se remitan a la documentación del modelo y servicio, sin secuencia universal.
- [ ] Confirmar que no se recomiende desconectar la batería.
- [ ] Revisar legibilidad en móvil y escritorio.


### MAN-PDF-BLOCK-ACTIVE-LOCK-001 — confirmación de bloqueo activo
- [ ] Confirmar que M8 indique consultar con Monitoreo si existe una solicitud vigente de bloqueo emitida por un usuario autorizado o tercero autorizado según el servicio.
- [ ] Verificar que la referencia a una entidad financiera sea condicional al contrato.
- [ ] Confirmar que no se instruya a desactivar/puentear el bloqueo ni a modificar relés/fusibles durante el triage.
- [ ] Revisar legibilidad de la tabla en móvil y escritorio.


### MAN-PARTE-VII-FUSE-FORMATS-001 — formatos físicos de fusibles
- [ ] Confirmar que M7 enumere Micro2, Micro3, Low Profile Mini, Mini Blade/ATM, ATO/ATC, Maxi Blade y PAL.
- [ ] Verificar que se indique confirmar formato, amperaje y especificación en la documentación OEM.
- [ ] Confirmar que no se utilice el color para inferir el circuito ni se sugiera intercambiar formatos.
- [ ] Revisar legibilidad en móvil y escritorio.


### MAN-PARTE-VII-FUSE-TEST-001 — comprobación de fusibles
- [ ] Confirmar que la inspección visual no se presenta como única prueba concluyente.
- [ ] Verificar que el probador/multímetro se use según instrucciones del instrumento y OEM.
- [ ] Confirmar que la continuidad solo se pruebe con el circuito desenergizado.
- [ ] Confirmar que se sustituya por el mismo formato y capacidad; sin puentes ni mayor amperaje.
- [ ] Revisar legibilidad en móvil y escritorio.


### MAN-PARTE-III-M6-DISASSEMBLY-001 — desmontaje y reensamble
- [ ] Confirmar que M6 indique revisar tapas y tornillos alrededor de manijas, portavasos y accesorios.
- [ ] Confirmar que la orientación y posición original de piezas, clips y tornillos pueda documentarse mediante fotografías cuando sea necesario.
- [ ] Verificar que la advertencia sobre lubricantes genéricos se mantenga y no recomiende aerosoles de forma universal.
- [ ] Revisar legibilidad de M6 §6.2 y §6.5 en móvil y escritorio.


- [ ] MAN-PARTE-III-M6-DISASSEMBLY-001: revisar M6 §§6.2 y 6.5 en móvil/escritorio; comprobar lectura de instrucciones de fijaciones, orientación y fotografías de referencia.


### MAN-PARTE-III-M3-TACHOMETER-001 — indicador de voltaje
- [ ] Confirmar que la mención al tacómetro está condicionada a que el vehículo disponga de indicador de voltaje.
- [ ] Confirmar que la lectura se presenta como referencia y se mantiene la comprobación con multímetro.
- [ ] Revisar legibilidad de la sección M3 en móvil y escritorio.


- [ ] MAN-PARTE-III-M3-TACHOMETER-001: comprobar en móvil/escritorio la lectura del apartado de voltaje y verificar que el tacómetro se presenta como opción dependiente del vehículo.


### MAN-PARIDAD-PARTE-III-001 — cierre textual y seguimiento visual
- [ ] Revisar en navegador móvil y escritorio M3 (indicador de voltaje), M6 (desmontaje) y M4/M7 (cobertura de arnés y relé).
- [ ] Confirmar que la lectura del tacómetro siga condicionada a que el vehículo disponga de indicador y se confirme con multímetro.
- [ ] Confirmar que no se use el brillo del probador como medición de voltaje.
- [ ] Confirmar que no se recomiende lubricante genérico para clips.
- [ ] Revisar las 13 figuras fuente de Parte III pendientes de coincidencia perceptual y su ubicación contextual.


### MAN-PARTE-III-MEDIA-001 — cotejo de imágenes fuente
- [ ] Confirmar integridad SHA-256 de cada medio extraído de Parte III.
- [ ] Comparar las 13 figuras sin coincidencia perceptual cercana con los recursos existentes de M1–M12.
- [ ] Confirmar que las imágenes originales no se recorten, recreen ni sustituyan.
- [ ] Revisar orden, proporción, alineación y ubicación contextual en escritorio y móvil.


### MAN-PARTE-III-MEDIA-001 — revisión de imágenes originales
- [ ] Verificar las 5 figuras nuevas de M3 (baterías, voltímetro y toma 12/24 V).
- [ ] Verificar las 3 figuras de M2 (arnés GV300 y GV58LAU) y sus advertencias de variante.
- [ ] Verificar las 3 fotografías de relé/arnés GV58LAU en M7.
- [ ] Confirmar que imagen 22 e imagen 26 no se dupliquen porque ya existe cobertura visual equivalente.
- [ ] Revisar en móvil y escritorio proporciones, orden, pies y legibilidad.


### MAN-PARTE-III-MEDIA-001 — figuras integradas
- [ ] Confirmar las dos figuras de baterías serie/paralelo en M3 y sus pies.
- [ ] Confirmar indicador de voltaje y toma de corriente 12/24 V en M3.
- [ ] Confirmar arnés GV300 y vistas de arnés GV58LAU en M2.
- [ ] Confirmar las tres vistas de relé/arnés GV58LAU en M7 y su advertencia de especificidad.
- [ ] Revisar que las figuras equivalentes de coaxial/fibra y guantes no se dupliquen.
- [ ] Revisar proporción, orden, carga y legibilidad en móvil y escritorio.


### MAN-DOCX-NONSTANDARD-OOXML-003 — verificación de cierre técnico
- [x] Confirmar la relación `rId13` con el contexto «Relay 12v o 24V».
- [x] Confirmar que `m7_rele_carcasa_sellada.png` existe y está referenciada en M7.
- [x] Confirmar que `hdphoto2.wdp` (`rId16`) es duplicado del icono de advertencia.
- [x] Confirmar presencia y referencias de los tres WDP únicos aprobados en M7.
- [ ] Revisar visualmente proporción, legibilidad y ubicación de las figuras en móvil y escritorio.


### MAN-PARTE-IV-IGNITION-CUT-001 — ubicación y figuras del corte de ignición
- [x] Confirmar que M7 conserve la distancia mínima de 20 cm desde el conector más cercano.
- [x] Confirmar que las ubicaciones alternativas de la fusilera, clúster, radio y módulo de clima estén contextualizadas.
- [x] Verificar la figura original de separación del corte y su relación con el procedimiento.
- [x] Verificar la figura original del ejemplo Ford Escape 2013–2019 y su pie contextual.
- [ ] Comprobar proporción, orden, legibilidad y ausencia de recorte en móvil y escritorio.


### MAN-PARTE-IV-MOTO-RELAY-001 — configuración de pulso negativo
- [ ] Confirmar que la mención de 87a sin uso esté limitada al diagrama específico.
- [ ] Confirmar que no se indique cortar el conductor original en la configuración ilustrada.
- [ ] Verificar que la referencia negativa desde batería esté condicionada al esquema exacto.
- [ ] Revisar legibilidad, orden y pie de figura en móvil y escritorio.


### MAN-PARIDAD-PARTE-IV-001 — triage de contenido
- [x] Revisar 20 candidatos POSIBLE_OMISION de Parte IV.
- [x] Verificar que los bloques excluidos/bloqueados no se conviertan en instrucciones universales.
- [ ] Revisar la paridad textual de los candidatos REVISAR_PARAFRASIS y PROBABLEMENTE_PRESENTE.


### MAN-PARTE-IV-CUT-SAFETY-001 — aislamiento de extremos
- [ ] Confirmar que la precaución esté condicionada a un procedimiento autorizado.
- [ ] Verificar que los extremos se mantengan separados y aislados.
- [ ] Confirmar la indicación de restaurar continuidad con un conector/terminal aprobado si el conductor no corresponde.
- [ ] Revisar presentación en móvil y escritorio.


### MAN-PARTE-IV-CUT-ENDS-001 — identificación de extremos
- [ ] Inspeccionar image35.png y confirmar su contexto visual.
- [ ] Confirmar integridad SHA-256 y dimensiones del original.
- [ ] Verificar que M7 identifique ambos extremos solo con instrumento y diagrama del vehículo.
- [ ] Confirmar que no se publique el pinout 30/87a sin validación específica.
- [ ] Revisar proporción y legibilidad móvil/escritorio.


- [ ] MAN-PARTE-IV-CUT-ENDS-001: confirmar en navegador real la carga de image35 en M7, proporción 1280:572, legibilidad del pie y adaptación en 360/390/768/1440 px.


### MAN-PARIDAD-PARTE-V-001 — imagen image28
- [x] Confirmar que image28 corresponde al arnés Yamaha WR155.
- [x] Confirmar equivalencia visual con `m7_moto_kill_switch_arnes.png`; no duplicar.
- [ ] Revisar en navegador móvil/escritorio el recurso existente y su pie contextual.




## MAN-PARTE-VI-MEDIA-001 — figuras y recursos de Parte VI
- [ ] Verificar figuras nuevas de M2/M4/M7 frente al contexto de origen.
- [ ] Confirmar proporción, orden, posición junto al texto y ausencia de recortes en 360/390/768/1366 px.
- [ ] Confirmar que recursos reutilizados entre partes no se publiquen duplicados.
- [ ] Verificar que diagramas de relé/CDI, señales de apertura, antenas y micrófono no sugieran pinouts o conexiones universales.


## M7 — Parte V, medios originales
- [ ] Confirmar en navegador que las figuras Push Start, bomba, ignición, BCM, bloqueo de arranque y motocicletas conservan orden, proporción y pies.
- [ ] Resolver image5 (marca de agua ManualsLib) y documentar la decisión de publicación.
- [ ] Verificar que image17 no se presente como asignación de fusibles de un modelo no identificado.
- [ ] Escanear image29 desde un dispositivo móvil y confirmar apertura del video de motocicletas; la decodificación estática ya coincide con el enlace M7.



## MAN-PARTE-V-MEDIA-RECONCILE-001 — retiro de imágenes con marca de agua
- [ ] Confirmar que M7 ya no carga image5/ManualsLib ni image6/RustyAutos.
- [ ] Confirmar que las dos URLs de assets devuelven 404 tras publicación.
- [ ] Verificar que image7 se mantiene con alt/pie de ejemplo Kia y advertencia de variante desconocida.
- [ ] Revisar la sección de bomba en 360/390/768/1366 px para confirmar que no queda espacio vacío ni salto de composición.


### MAN-M7-QR-VIDEO-EMBED-001 — reproductores en lugar de QR (2026-12-07)
- [ ] Confirmar que M7 no referencia ni muestra imágenes `*_video_qr.png`.
- [ ] Confirmar seis reproductores en las cinco posiciones fuente más el reproductor Sleep Mode existente, con cuatro IDs únicos.
- [ ] Pulsar Play y verificar reproducción real de bomba tradicional, bomba tipo ignición, alimentación temporizada y métodos de apagado en motocicletas.
- [ ] Confirmar los videos repetidos en ambos contextos (Sleep Mode/alimentación temporizada y Yamaha WR155/métodos de apagado) sin alterar sus destinos.
- [ ] Verificar enlaces alternativos de YouTube cuando el reproductor no cargue.
- [ ] Revisar proporción 16:9, orden, márgenes y ausencia de desbordamiento en 360/390/768/1366 px.
- Nota: este requisito supersede el criterio anterior de conservar los QR como imágenes; los archivos originales permanecen en el repositorio, pero no se muestran en el manual.


## MAN-QA-VISUAL-FUNCIONAL-001 — auditoría integral de fidelidad visual y funcional (2026-12-07)
- [ ] Comparar las siete partes DOCX y el PDF consolidado con M1–M10; registrar por página/sección/figura.
- [ ] Mantener M11 (GPS Tracker ST) y M12 (Dashcam) identificados como manuales complementarios.
- [ ] Alinear la jerarquía M3: 12 subtemas del panel lateral frente a un único acordeón.
- [ ] Verificar subtemas y tema activo en el panel lateral de todos los módulos.
- [ ] Entrar a cada módulo sin fragmento y confirmar apertura contextual del primer tema; probar enlaces profundos y avance automático.
- [ ] Desplazarse manualmente y confirmar que el tema resaltado sigue al contenido visible.
- [ ] Comparar Check Engine, EPC, Lock y Unlock con Word/PDF: iconos individuales, escala y posición.
- [ ] Comparar triángulos amarillos de nota/importante y rojos de advertencia; confirmar tamaño y contexto.
- [ ] Verificar infografías y formularios/órdenes: tamaño editorial, proporción, legibilidad y posición fuente.
- [ ] Para cada imagen Word, revisar marco, recorte, relleno, orientación y posición; no aprobar solo el raster extraído.
- [ ] Revisar figuras compuestas y secuencias para que no se separen ni agrupen distinto a la fuente.
- [ ] Revisar Orden de Instalación y Orden de Trabajo como documentos distintos y completos.
- [ ] Verificar transiciones/animaciones y `prefers-reduced-motion` sin interrumpir lectura.
- [ ] Probar cuatro videos únicos M7 con audio/video reales y enlaces alternativos.
- [ ] Inspeccionar 360/390/768/1024/1366 px; sin desbordes, superposiciones ni imágenes deformadas.
- [ ] Clasificar las 34 incidencias del run 47846422017 y separar defectos propios de avisos externos de YouTube.
- Nota: el workflow responsive terminó FAILURE (149 ejecuciones, 34 incidencias); axe-core y navegación/teclado terminaron SUCCESS. La auditoría visual manual sigue ABIERTA.

- [ ] Comparar el orden de las figuras Ford Territory 2025 F29, RY02 y fotografía de fusilera entre PDF, DOCX y M7; no reordenar hasta confirmar la fuente primaria.

- [ ] Confirmar escala y posición en móvil/escritorio de la infografía Parte II image15 / M3 identificación del vehículo; conservar la composición completa.
- [ ] Confirmar escala y posición de las figuras Parte IV image34 y image36 en M7; image36 debe permanecer como una sola composición de tres vistas.

- [ ] Verificar que el triángulo amarillo de M7 se muestre como icono compacto junto a su texto, no como figura de ancho completo.
- [ ] Verificar Check Engine como icono de tablero (Parte V image14) y no como figura de 260 px.
- [ ] Confirmar que Lock/Unlock se mantengan como dos iconos independientes y no aparezca la cuadrícula extraída de image13.

- [ ] Confirmar que las imágenes fuente con marcas de agua de Parte V no se muestran en M7 y que no se reinsertan sin alternativa autorizada.
- [ ] Verificar que diagramas/pinouts retenidos de Parte VI sigan bloqueados hasta validación OEM; registrar por separado exclusiones intencionales y omisiones reales.

- [ ] Confirmar estado inicial de acordeones en M1–M12: 66 botones, ninguno activo en HTML; validar apertura contextual sin hash y con hash.
- [ ] Revisar `README.txt`: no debe presentar todas las tareas históricas como completadas mientras el registro maestro tenga pendientes.

- [ ] Cerrar la revisión visual de los 13 medios de Parte III sin coincidencia perceptual cercana; confirmar si son equivalentes, faltantes o exclusiones justificadas.
- [ ] Verificar los recursos gráficos de Parte VII y documentar el estado del único bloque retenido por privacidad.
- [ ] Confirmar las dos validaciones técnicas pendientes de Parte I sin inferir modelo o comportamiento.


## MAN-QA-VISUAL-FUNCIONAL-002 — estructura de portada y navegación
- [ ] Confirmar que la portada sea la página inicial independiente y que la tabla de contenido del PDF no aparezca como página duplicada en el manual web.
- [ ] Confirmar que el panel lateral de portada incluya la introducción breve y el enlace a la introducción completa.
- [ ] Confirmar que la introducción completa aparezca al inicio de M1, inmediatamente después de la portada.
- [ ] Confirmar que el panel lateral genere su propia navegación por módulos/subtemas y que el elemento activo siga la sección visible al desplazarse manualmente.
- [ ] Confirmar que el glosario permanezca al final de cada módulo; no tratar esta ubicación como defecto.
- [ ] Repetir comprobaciones de navegación, estado activo y apertura/cierre del panel en móvil y escritorio.
- [ ] M1: comprobar la legibilidad de la tabla del glosario y su desplazamiento horizontal a 360/390/768/1440 px.
- [ ] M1: verificar que los apartados de conocimientos y glosario mantienen su orden y contenido íntegro al abrir/cerrar los acordeones.
- [ ] M2: comparar visualmente las figuras de modelos, etiquetas GV300, arneses GV58LAU/GV75W y tablas de pines con las fuentes; revisar orden, recorte, proporción y legibilidad en 360/390/768/1440 px.
- [ ] M2: comprobar que las advertencias específicas de GV58LAU y GV75W sean visibles, legibles y estén junto al modelo correspondiente; no ejecutar conexiones eléctricas como parte de la prueba visual.


## MAN-QA-VISUAL-FUNCIONAL-002 — Módulo 3: recepción y preparación
- [ ] Comparar en navegador las figuras fuente de aproximación al cliente, formulario de OT, testigos, inspección interior/exterior, baterías, voltaje y relé; registrar recortes, proporción, orden y legibilidad.
- [ ] Confirmar que las figuras de identificación del vehículo, aseguramiento del área e inspección visual interior se muestran completas y legibles en 360/390/768/1440 px.
- [ ] Comprobar el orden de los apartados de recepción: aproximación, identidad, aseguramiento del área, inspección y encendido; registrar si existe repetición de saludo.
- [ ] Verificar que las advertencias sobre no desconectar la batería y el procedimiento Smart Key se lean correctamente; no ejecutar pruebas eléctricas como parte de la revisión visual.

- [ ] M3: decidir si la fotografía fuente de baterías reales en serie/paralelo (Parte III, imagen 14) debe acompañar a los esquemas web; registrar la aprobación de su omisión o incorporación.
- [ ] M3: cotejar las imágenes fuente 18 y 19 del probador de línea con la decisión técnica registrada en QA-VIS-012.


## MAN-QA-VISUAL-FUNCIONAL-002 — Módulo 4: arnés, empalmes y periféricos
- [ ] Comparar visualmente las figuras fuente de empalme Wester Short, empalmes tipo T, terminales remachables, relé para motocicleta, micrófono y parlante con sus recursos web.
- [ ] Verificar que la imagen de calibres conserve legibles las referencias cable café 16 y calibre 22, y que no se recorte ninguna flecha o rótulo.
- [ ] Verificar las figuras de puntos de conexión, recorrido del arnés y empalmes escalonados en móvil/escritorio.
- [ ] Confirmar legibilidad de la lista de verificación final, evidencia fotográfica y criterios de aceptación en 360/390/768/1440 px.


## MAN-QA-VISUAL-FUNCIONAL-002 — Módulo 5: herramientas y seguridad
- [ ] Comparar individualmente las imágenes fuente de desarmadores, multímetro, probador de línea, cúter, pelacables, remachadora y otros materiales con sus recursos web.
- [ ] Distinguir fotografías, ilustraciones didácticas e iconos de advertencia; verificar que ningún icono se presente como fotografía o figura técnica.
- [ ] Revisar legibilidad de las advertencias del multímetro y probador de línea, especialmente las restricciones para CAN/LIN, airbags y módulos electrónicos.
- [ ] Comprobar en móvil/escritorio la presentación de listas de herramientas, imágenes y advertencias en 360/390/768/1440 px.


## MAN-QA-VISUAL-FUNCIONAL-002 — Módulo 6: desmontaje y desinstalación
- [ ] Comparar las figuras de Trim Tools, localización del GPS por botón de pánico, reinstalación y almacenamiento con las fuentes; comprobar si falta la figura de localización de PDF p. 104.
- [ ] Verificar que el procedimiento de desinstalación muestre claramente identificación de unidad/accesorios, restauración de circuitos, pruebas, OT, fotos y notificación a monitoreo.
- [ ] Comprobar que la reactivación indique el umbral temporal, la condición de unidad REC y las autorizaciones correspondientes una vez validadas.
- [ ] Revisar legibilidad de advertencias y listas de verificación en 360/390/768/1440 px.


## MAN-QA-VISUAL-FUNCIONAL-002 — Módulo 7: señales, relés e inmovilización
- [ ] Cotejar texto, diagramas y configuraciones de relés con las páginas y apartados fuente correspondientes; distinguir esquema ilustrativo de aplicación validada por vehículo.
- [ ] Comparar las fotografías de relés/arneses GV58LAU y las configuraciones particulares con la secuencia, recorte, proporción y contexto de la fuente.
- [ ] Revisar el orden y la composición de los ejemplos Ford Territory 2025 (RY02, F29 y fotografía de fusilera); no reordenar hasta confirmar la fuente primaria.
- [ ] Verificar Push Start, bomba de combustible, ignición, BCM y bloqueo de arranque: cada imagen debe conservar su contexto y no sugerir conexiones universales.
- [ ] Revisar Lock/Unlock: mantener los iconos individuales donde corresponda y determinar si la figura compuesta `m7_bloqueo_seguros_iconos.png` repetida dos veces en 7.2.2 es intencional o duplicada.
- [ ] Confirmar que Check Engine se presente como icono compacto y que los triángulos/avisos sean iconos junto al texto, no figuras ampliadas.
- [ ] Revisar las figuras de motocicletas y Kill Switch, conservando secuencia, proporción, pie y contexto del modelo.
- [ ] Probar seis instancias de video y cuatro IDs únicos; confirmar reproducción real de audio/video, enlaces alternativos y proporción 16:9.
- [ ] Revisar acordeones, panel lateral y navegación activa en 360/390/768/1024/1366/1440 px.
- [ ] No modificar código ni recursos durante la auditoría; registrar evidencia y hallazgos únicamente en el informe único.

## Criterio estructural aclarado por el responsable (2026-12-07)
- [ ] Glosario al final de cada módulo: ubicación correcta, no es incidencia.
- [ ] Introducción breve en el panel lateral de portada y contenido completo al inicio de M1, después de la portada.
- [ ] La tabla de contenido del PDF no se reproduce como página web; la sustituye la navegación propia del panel lateral.
- [ ] El panel lateral mantiene navegación independiente y sincroniza el tema activo con el contenido visible.

- [ ] Confirmar en M7 las cuatro parejas de recursos gráficos repetidos (`moto_rele_pulso_negativo.webp`, `m7_rele_interfaz_senal_positiva.png`, `m7_bloqueo_seguros_iconos.png`, `m7_advertencia_circuito.png`) contra la secuencia y contexto fuente; conservar repeticiones intencionales.
- [ ] Verificar que las 53 referencias de imagen que actualmente resuelven localmente sigan cargando correctamente en navegador; la comprobación estática de rutas no valida descarga/renderizado real.


## MAN-QA-VISUAL-FUNCIONAL-002 — M1, verificación pendiente para Beta/navegador real
- [ ] M1: comprobar tabla 1.2.10 en 320/360/390/430/768/1024/1440 px; verificar scroll horizontal interno, encabezados, foco del contenedor y legibilidad sin overflow global.
- [ ] M1: comprobar glosario 1.4 en 320/360/390/430/768/1024/1440 px; verificar ancho de columnas, cortes de palabras, altura de filas y ausencia de recorte.
- [ ] M1: verificar apertura/cierre de los cuatro acordeones, enlaces profundos, retorno al inicio y sincronización del panel lateral al hacer scroll manual.
- [ ] M1: revisar en navegador real la posición, tamaño y alineación de los dos iconos de triángulo; cotejar su color con la consecuencia técnica de cada aviso.
- [ ] M1: confirmar que el aviso de fusibles no se interprete como obligación universal hasta que QA-VIS-024 tenga resolución técnica documentada.


## M1 — actualización de clasificación y evidencia fuente (2026-12-07)
- [ ] En fase autorizada, cambiar el triángulo del aviso «Importante: la ubicación no es universal» a warning_icon1.png (rojo), porque omitir la consulta del diagrama antes de intervenir puede causar daño eléctrico. No modificar durante auditoría.
- [ ] Validar técnicamente la instrucción «Use siempre Add-a-Fuse» antes de definir si corresponde nota amarilla, advertencia roja o reformulación del bloque.
- [ ] M3: localizar «Verificación del Sistema de Baterías» y comparar las cuatro figuras PDF p.33 / Word Parte III p.4 (dos diagramas serie/paralelo y dos fotografías), verificando orden, tamaño, proporción, recorte, pies y presentación en 360/390/768/1440 px.
- [ ] Módulo de diagnóstico: cotejar Word Parte VII p.56 y pp.57–58 «Diagnóstico del sistema de carga y del alternador» con el módulo web de destino; resolver la diferencia de versión respecto del PDF consolidado.


## M1 — resultado de navegación automatizada (2026-12-07)
- [x] Enlace profundo M1 conserva hash y expande el acordeón destino (run 47858867300, artifact 16076068382, report.md PASS).
- [x] Navegación M1: Enter abre acordeón, Espacio cierra, retorno al índice funciona y no se registran excepciones JS en los escenarios ensayados.
- [x] Autoavance: abre el siguiente panel al llegar al final, no por clic ni al desplazarse hacia arriba; no abre paneles en cascada y conserva foco/hash.
- [ ] Abrir/cerrar manualmente cada uno de los cuatro acordeones de M1 y revisar sus estados en todos los viewports.
- [ ] Verificar que el panel lateral siga la sección visible durante desplazamiento manual (QA-VIS-001); el informe automatizado no cubre esta condición.
- **Resultado automatizado general:** 230/230 PASS. No equivale a aprobación visual/responsive completa ni a cierre de M1.


## Resultados del QA responsive transversal — run 47858867300
- [x] M1: verificados HTTP 200 y ausencia de overflow global, imágenes rotas, alt ausente y errores JS en 320/360/390/430/768/850/1024/1440 px.
- [x] M1: confirmados iconos warning de 34×34 px en los ocho viewports.
- [ ] M1: corregir en fase autorizada la tabla 1.2.10; a 320 px mide 238 px y a 390 px 308 px, sin scroll interno, pero con palabras partidas y filas excesivamente altas. El aviso de desplazamiento se muestra sin overflow.
- [ ] M4/M7/M11: revisar las señales del reporte QA-VIS-046 contra PDF/Word antes de aceptar o descartar los 34 avisos del script.
- **Resultado del job responsive:** FAIL, 149 ejecuciones y 34 incidencias; no hay errores de consola. Las incidencias se concentran en M4, M7 y M11; M1 no genera fallos en el reporte general, aunque QA-VIS-033 sigue confirmado por legibilidad.


## M1 — accesibilidad automatizada
- [x] axe-core en Chromium a 390 y 1366 px: HTTP 200 y cero violaciones, cero incomplete (run 47858867300, job 146767195828, artifact 16077167032).
- [ ] Completar revisión manual de lector de pantalla, navegación real con teclado y contenido alternativo; el PASS de axe-core no cubre por sí solo estas comprobaciones.


## QA-VIS-048 — cotejo visual de M1 1.3 y 1.4
- [x] Comparación PDF p.7 / Word Parte I p.8 con web M1 390/1440: siete competencias en el mismo orden general; QA-VIS-002 conserva los detalles de contenido que deben restituirse.
- [x] Comparación PDF p.8 / Word Parte I p.9 con tabla web: doce definiciones fuente, estructura convertida a tabla de dos columnas y términos adicionales; QA-VIS-003 conserva las diferencias de definición/terminología.
- [ ] Restituir contenido fuente en fase autorizada y volver a validar legibilidad de glosario a 320/360/390/430/768/1024/1440 px.


## QA-VIS-049 — cotejo visual de presaberes M1
- [x] PDF p.6 / Word Parte I p.7 comparados con web 390/1440: estructura de cuatro apartados y orden general conservados.
- [ ] Resolver QA-VIS-004: validar la terminología «Triangulación» / «Trilateración» y conservar la referencia fuente a latitud, longitud y altitud.
- [ ] Revisar el alcance de los bloques adicionales «Constelaciones GNSS» sin sustituir el contenido fuente.


## QA-VIS-050 — M1 1.2.1–1.2.10, comprobación visual y seguimiento
- [x] Inspeccionar captura Chromium M1 390 px desde 1.2.1 hasta 1.2.10; consultar captura 1440 px para la presentación de escritorio.
- [x] Cotejar renders PDF pp.32–33 y Word Parte III/VI/VII: separar material conceptual de M1 de procedimientos de preinstalación, arnés, fusibles, relés y diagnóstico.
- [x] Confirmar que no corresponde declarar omitidas en M1 las figuras de baterías, fusibles, relés y arnés que pertenecen a etapas/procedimientos distintos.
- [ ] Cuando se auditen los módulos de destino, comprobar la presencia y paridad de las figuras fuente: orden, proporción, resolución, recorte, pie y contexto semántico.
- [ ] Resolver QA-VIS-024 con validación técnica independiente antes de aprobar o reformular «Use siempre Add-a-Fuse».
- [ ] Corregir en fase autorizada QA-VIS-033: tabla 1.2.10 debe ser legible a 320–430 px; no debe mostrar indicación de desplazamiento si no existe scroll horizontal funcional.
- **Resultado:** QA-VIS-050 completa la comparación observacional. No equivale a aprobación Beta de M1 ni cierra los hallazgos pendientes.


## QA-VIS-051 — introducción general M1
- [x] PDF p.5 y Word Parte I p.6 comparados con capturas web Chromium 390/1440 px.
- [x] Cuatro párrafos y secuencia conservados; no se observan figuras fuente en esa página.
- [ ] Revisar fragmentación de palabras con guiones al final de línea en otros viewports y evaluar legibilidad con revisión visual/manual.
- [ ] Mantener cualquier corrección tipográfica o responsive fuera de la fase de auditoría, hasta autorización de implementación.
- **Resultado:** hallazgo visual registrado; no equivale a corrección ni cierre de M1.


- [x] Ampliar la revisión visual de QA-VIS-051 a 320/360/390/430/768/1024/1440 px; el patrón de fragmentación con guion aparece en todos, más notorio en 320/360 px.


## QA-VIS-052 — fuente HTML de referencia visual del PDF
- [x] Identificada `documentos/fuentes/manual/manual.html` y sus 115 PNG de página.
- [x] Verificada la estructura combinada: imagen de página más texto HTML posicionado; algunas páginas tienen fondo PNG blanco y texto extraído en HTML.
- [x] Método de inspección alternativo documentado para fallos de render PDF/Word: extraer PNG por base64 y revisar la capa de texto del pageN-div.
- [ ] Utilizar esta referencia en el cotejo visual continuo de M1 y los módulos siguientes cuando corresponda, registrando discrepancias sin editar código.


## QA-VIS-053 — diferencia de jerarquía entre HTML fuente y web M1
- [x] Fuente HTML p.6: 1.1–1.4; web: 1.1.1–1.1.4 (mismos ejes temáticos, distinto nivel jerárquico).
- [x] Fuente HTML p.7: siete competencias bajo 2.1; web: competencias en 1.3.
- [x] Fuente HTML p.8: glosario «3. Términos y conceptos claves»; web: 1.4.
- [ ] Resolver prevalencia de numeración comparando PDF y Word vigentes; no realizar correcciones durante la auditoría.
- [x] Páginas 5–8 sin imágenes de contenido; p.9 con cuatro GPS de Parte II.


- [x] Control de fuente QA-VIS-053: confirmar que las dos rutas del PDF consolidado son el mismo archivo (SHA idéntico); no contarlas como dos versiones.
- [ ] No validar la numeración del HTML convertido frente a PDF/Word hasta que la evidencia visual de esos renders muestre explícitamente la numeración. Mantener como observación abierta, sin cambios productivos.


## QA-VIS-054 — seguimiento complementario M1 1.2.8–1.2.10
- [x] Revisar la capa de texto de la fuente HTML p.5–9 y confirmar que 1.2.8–1.2.10 no tienen equivalentes directos ni figuras dedicadas en páginas fuente 5–8; p.9 inicia Parte II.
- [x] Confirmar en el HTML web que 1.2.8/1.2.9 son texto/listas y 1.2.10 es tabla de tres columnas con aviso contextual.
- [ ] En navegador real, probar el scroll horizontal interno de 1.2.10 a 320/360/390/430/768/1024/1440 px y verificar foco/teclado; QA-VIS-033 sigue abierto.
- [ ] Resolver por validación técnica la clasificación del aviso Add-a-Fuse (QA-VIS-024) y aplicar en fase autorizada la clasificación roja ya registrada para el aviso de ubicación (QA-VIS-044).
- **Nota:** esta ampliación fue inspección estática dirigida; no equivale a una nueva captura ni a una prueba interactiva.


## Estado de auditoría visual por módulo — 2026-12-07
- [x] M1: auditoría visual comparativa cerrada y hallazgos consolidados en QA-VIS-055.
- [ ] M2: continuar comparación visual de secciones, recursos y posición renderizada; QA-VIS-056 es un avance parcial, no cierre.
- **Separación de estados:** las incidencias M1 y las verificaciones Beta pendientes permanecen en sus listas individuales. No bloquean el cierre de la auditoría visual M1 ni el inicio de M2. No se ejecutaron correcciones ni pruebas de procedimientos eléctricos.


## M2 — QA-VIS-057, figuras de periféricos
- [x] Inspeccionar visualmente las fuentes manual055–057 y manual084–090.
- [x] Comparar con el inventario de imágenes del HTML M2: los cuatro recursos de botón de pánico están presentes, con diferencia de orden en los tres primeros.
- [x] Registrar ausencia de referencias gráficas para antena externa, micrófono, parlante, buzzer y sensores de temperatura/nivel de combustible.
- [x] Obtener y revisar capturas renderizadas M2 en móvil y escritorio; verificar posición, escala, flujo de texto y responsive (QA-VIS-070).
- **Nota:** auditoría observacional; no insertar ni reordenar imágenes durante esta etapa.


## M2 — QA-VIS-058, refinamiento de recursos GV300/GV58
- [x] Confirmar que las vistas de etiquetas GV300W/GV300LAU están presentes en dos recursos web independientes; retirar la sospecha provisional de omisión.
- [x] Identificar que los recursos de arnés GV300/GV58 corresponden a figuras de la fuente de ensamble de arnés (p.40), aunque se ubican en el bloque de modelos de M2.
- [x] Registrar el recurso GV58 con portafusible 5A como diferencia de contexto/procedencia pendiente junto a la precaución fuente de ausencia de fusible aéreo.
- [ ] Obtener captura renderizada M2 para confirmar posición, escala y responsive.


## M2 — QA-VIS-059, jerarquía y tablas de pines
- [x] Comparar la estructura de la fuente p.9 con los acordeones 2.1/2.2 y las listas de capacidades web.
- [x] Verificar que los pines 1–16 GV300 están enumerados en el HTML web; registrar el cambio de tablas fuente a listas/diagramas.
- [x] Registrar la conversión de tablas fuente GV300/GV58/GV75W a listas y recursos gráficos web.
- [ ] Revisar en captura Chromium M2 la legibilidad, proporción, espaciado y adaptación responsive de listas/diagramas.


## M2 — QA-VIS-060, cotejo detallado de periféricos
- [x] Inspeccionar visualmente manual084–manual090: antena, micrófono, pinout MICP/AGND, ubicaciones, parlante, conexión, buzzer y sensores.
- [x] Comparar asignación fuente del micrófono (rojo→pin 1 MICP; dorado→pin 2 AGND) con texto M2 y registrar su ausencia.
- [x] Comparar detalles de antena, preparación/alimentación del parlante y requisito del módulo de temperatura.
- [x] Rastrear CAN/BCM añadido en sensor de combustible; la búsqueda no encontró esas expresiones en el pasaje fuente de sensores. Referencias separadas de CAN y BCM existen en otros contextos.
- [x] Registrar figuras y triángulos amarillos visibles en las páginas fuente que no están referenciados en los bloques 2.3.2–2.3.6.
- [x] Revisar presentación y responsive en capturas Chromium M2 a 390, 768 y 1366 px (QA-VIS-070).


## M2 — QA-VIS-061/062, botón de pánico y modelos/pines
- [x] Comparar sección de botón de pánico con fuente pp.55–57; registrar condensaciones y adición de referencia naranja no expresada en esa sección.
- [x] Verificar diferencia GV300 pin 10: fuente morado/línea blanca; web morado/línea negra.
- [x] Verificar omisión en GV300 pin 6 de chasis/borne negativo de batería.
- [x] Comparar precaución GV58: versiones sin conector, ausencia de fusible aéreo y secuencia de conexión negativa.
- [x] Comparar procedimiento de conector GV75W; documentar discrepancia entre empalme directo indicado por fuente y desaconsejado por web, pendiente de validación.
- [ ] Validar con responsable técnico/ficha OEM las discrepancias que afectan instrucciones de conexión; esta validación pertenece a la fase técnica posterior y no bloquea el registro de auditoría.


## M2 — QA-VIS-063, marcadores de precaución
- [x] Comparar triángulos amarillos de páginas fuente 12–13 con el recurso y la regla CSS de M2.
- [x] Registrar tamaño CSS fijo 34×34 y diferencia de composición del aviso.
- [x] Comprobar visualmente escala, alineación y adaptación móvil/escritorio en capturas Chromium (QA-VIS-070).


## M2 — QA-VIS-064, configuración de instalación estándar
- [x] Buscar las indicaciones del bloque en todo el HTML fuente convertido; no se localizaron coincidencias.
- [x] Contrastar el bloque con las extracciones DOCX de las siete partes; QA-VIS-069 delimita la coincidencia parcial de Parte IV, párrafo 155.


## M2 — QA-VIS-065, micrófono y parlante
- [x] Comparar asignación de micrófono (rojo→MICP pin 1; dorado→AGND pin 2) y registrar que M2 no la conserva como referencia específica.
- [x] Comparar preparación/aislamiento de uniones, ubicación discreta y condiciones de confidencialidad del micrófono.
- [x] Contrastar el texto de autorización del servicio con la norma editorial: titular del contrato/persona contratante indicada; no ampliar por iniciativa propia a terceros ni añadir requisitos legales.
- [x] Confirmar las cuatro asignaciones del parlante (rojo/positivo, negro/GND, blanco/pin 9, azul/pin 10) y los criterios de ubicación.
- [x] Revisar posición y presentación en Chromium; la ausencia de figuras fuente en M2 se confirma en QA-VIS-070 y permanece registrada en QA-VIS-057/060.


## M2 — QA-VIS-066, figuras de parlante, buzzer y sensores
- [x] Inspeccionar PNG fuente p.14–15 e identificar ilustración de ubicación del parlante y fotografías de buzzer, conjunto de temperatura y sensor de nivel.
- [x] Inspeccionar HTML de M2 2.3.4–2.3.6; no se encontraron referencias de imagen dentro de los bloques.
- [x] Restituir las figuras originales en su contexto y verificar proporción/ubicación responsive; 14 figuras en seis galerías y QA M2 PASS en ocho viewports (C05/C06).


## M2 — QA-VIS-067, buzzer y sensores
- [x] Comparar conductores y referencia de salida del buzzer con fuente p.15.
- [x] Confirmar módulo adicional/configuración del sensor de temperatura; fuente no define pinout en este apartado.
- [x] Confirmar compatibilidad descrita para sensores de combustible (GV300W/GV310LAU), baja frecuencia y variabilidad de instalación.
- [x] Validar visualmente bloques y figuras en 390, 768 y 1366 px; figuras fuente ausentes permanecen registradas (QA-VIS-070).


## M2 — QA-VIS-068, figuras de identificación de modelos
- [x] Comparar página fuente 9 con recursos web de modelos; registrar inversión del orden CalAmp/GMT100.
- [x] Confirmar correspondencia de GV300W, GV310LAU, GV58LAU y GV75W de fuente p.10 con recursos web.
- [x] Revisar tamaño, alineación y responsive de las figuras en capturas Chromium móvil/escritorio (QA-VIS-070).


## M2 — QA-VIS-069, verificación DOCX del bloque de configuración estándar
- [x] Revisar las extracciones textuales de las siete partes DOCX originales.
- [x] Confirmar ausencia de las instrucciones generales de medir antes de cortar, corte diagonal de conductores no utilizados y longitud de reserva.
- [x] Delimitar coincidencia parcial de Parte IV, párrafo 155, al cable del botón de pánico.
- [x] Comparación visual renderizada móvil/escritorio completada con fuente HTML/PDF y web M2; Word Parte I páginas 10–15 también renderizadas (QA-VIS-070).


## M2 — QA-VIS-070, inspección visual renderizada completa
- [x] Renderizar fuente HTML/PDF índices 9–13, 55–57 y 84–90; verificar 918×1188 px y carga de imágenes de fondo.
- [x] Renderizar Word Parte I páginas 10–15 correspondientes a párrafos 199–285; salida 1102×1426 px.
- [x] Capturar manual web M2 a 390×844, 768×1024 y 1366×900 con cuatro acordeones expandidos.
- [x] Verificar 21 imágenes cargadas, cero rotas, cero alt ausentes, cero overflow y cero errores JS/consola.
- [x] Comparar modelos, pines, botón de pánico y periféricos; actualizar trazabilidad sin duplicar QA-VIS-057/059/061/066/068.
- [x] Registrar solapamiento del botón sticky «Contenido» con encabezado 2.3.6 en móvil/tablet.
- [x] Corregir el solapamiento sticky del encabezado 2.3.6 mediante MAN-CORR-C08; Chromium PASS con gap 31–32 px en 320/360/390/430/768/850.
- [ ] Revisar diferencias visuales restantes registradas, fuera del alcance de C08.


## M3 — QA-VIS-071, evidencia visual renderizada
- [x] Renderizar fuente HTML/PDF pp.20–35 (16 páginas) y Word Parte II, párrafos 155–259 (páginas Word 6–15).
- [x] Capturar manual web M3 en 360, 390, 768 y 1366 px, con acordeón principal expandido.
- [x] Verificar 38 imágenes cargadas, cero rotas, cero alt ausentes, tres alt vacíos decorativos, cero overflow y cero errores JS/consola.
- [x] Revisar sección de baterías: las dos fotografías reales están en imagen compuesta; cerrar QA-VIS-013 y mantener diferencia de orden QA-VIS-042.
- [x] Registrar solapamiento sticky y tarjetas estrechas en móvil (QA-VIS-071).
- [ ] Resolver técnicamente secuencia Smart Key/voltaje con responsable/fabricante (QA-VIS-011/012).
- [ ] Verificar si las imágenes de ráchet, llaves métricas, palanca y relé pertenecen a M3 o a M4/M5.
- [ ] Corregir responsive y orden editorial en una fase autorizada posterior.


## M3 — cierre de evidencia visual QA-VIS-072
- [x] Fuente HTML/PDF pp.20–35 y Word Parte II párrs.155–259 renderizados.
- [x] Manual web M3 capturado a 360, 390, 768 y 1366 px; 38 imágenes cargadas, 0 rotas, 0 alt ausentes, 3 alt vacíos decorativos, 0 overflow y 0 errores.
- [x] Verificar que las fotos de baterías sí están presentes en la imagen compuesta; cerrar QA-VIS-013.
- [x] Verificar cobertura cruzada de herramientas y cable coaxial/fibra óptica en M5.
- [x] Registrar la posible ausencia del relé general 12/24 V y mantener QA-VIS-011/012/042 abiertos según corresponda.
- [ ] Resolver diferencias de secuencia, Smart Key, voltaje y orden de figuras en fase autorizada.

## M4 — preparación de auditoría visual
- [ ] Renderizar HTML/PDF páginas fuente 10–12, 35–50 y 84–90; confirmar páginas exactas y correspondencia.
- [ ] Renderizar Word Parte III párrs.194–236 y Parte IV párrs.21–138.
- [ ] Capturar manual web M4 a 360, 390, 768 y 1366 px.
- [ ] Comparar arnés, calibres, puntos de conexión, empalmes, encintado, terminales y periféricos.
- [ ] Revalidar QA-VIS-014–016; revisar imágenes, responsive y pruebas.


## M4 — cierre de evidencia visual QA-VIS-073
- [x] Renderizar HTML/PDF índices 10–12, 35–50 y 84–90 (26 páginas) y Word Parte III párrs.194–236 / Parte IV párrs.21–138 (14 páginas).
- [x] Capturar M4 web en 360, 390, 768 y 1366 px, con cinco acordeones expandidos.
- [x] Verificar 24 imágenes cargadas, cero rotas, cero alt ausentes, cuatro alt vacíos decorativos, cero overflow y cero errores JS/consola.
- [x] Revalidar QA-VIS-014–016: contradicción soldadura/micrófono, sección 4.5 sin imágenes ni pinouts/ubicaciones y «Norma Técnica» Western Union sin referencia.
- [x] Registrar solapamiento sticky y mantener relé general 12/24 V como posible brecha de medio.
- [ ] Corregir hallazgos en una fase autorizada y con validación técnica.

## M5 — preparación de auditoría visual
- [ ] Renderizar fuente HTML/PDF pp.14–20 y Word Parte II párrs.1–151.
- [ ] Capturar manual web M5 a 360, 390, 768 y 1366 px.
- [ ] Revalidar QA-VIS-016/017/018: medidas de herramientas, método de voltaje y duplicación coaxial/fibra óptica/desmontaje.
- [ ] Comparar todas las herramientas, imágenes y medidas con la fuente; revisar ubicación canónica de contenido compartido con M4/M6.


## M5 — cierre de evidencia visual QA-VIS-074
- [x] Renderizar HTML/PDF pp.14–20 y Word Parte II párrs.1–151.
- [x] Capturar M5 web en 360, 390, 768 y 1366 px, con cuatro acordeones expandidos.
- [x] Verificar 33 imágenes cargadas, cero rotas, cero alt ausentes, cinco alt vacíos decorativos, cero overflow y cero errores JS/consola.
- [x] Registrar medidas de herramientas y referencia Ford Escape no respaldadas por fuente (QA-VIS-016).
- [x] Confirmar que la guía de brillo del probador coincide con la fuente p.15 y contradice M3 (QA-VIS-017).
- [x] Revalidar QA-VIS-018: contenidos M4/M5/M6 complementarios, no duplicados sustantivos.
- [ ] Resolver medidas añadidas y discrepancia de voltaje en fase autorizada.

## M6 — preparación de auditoría visual
- [ ] Renderizar HTML/PDF pp.100–108 y Word Parte VII párrs.555–721.
- [ ] Capturar manual web M6 a 360, 390, 768 y 1366 px.
- [ ] Revalidar QA-VIS-019/020/021: método de localización por botón de pánico, figura, umbral de un mes, condiciones REC y contenido adicional.
- [ ] Comparar desmontaje, restauración de circuitos, pruebas, documentación y reactivación.


## M6 — cierre de evidencia visual QA-VIS-075
- [x] Renderizar HTML/PDF pp.100–108 y Word Parte VII párrs.555–721.
- [x] Capturar web a 360/390/768/1366 px con siete acordeones expandidos.
- [x] Verificar 2 imágenes, 0 rotas, 0 alt ausentes, 1 alt vacío decorativo, 0 overflow y 0 errores.
- [x] Confirmar omisión del método/figura del botón de pánico y del umbral de un mes/condición REC (QA-VIS-019/020).
- [x] Cerrar QA-VIS-021: el procedimiento de desmontaje/almacenamiento tiene respaldo en PDF pp.25–28.
- [ ] Corregir QA-VIS-019/020 en fase autorizada.

## M7 — preparación
- [ ] Renderizar páginas fuente de relés, señales, corte de ignición, bomba, BCM y motocicletas.
- [ ] Renderizar Word Parte III/IV/V/VI en rangos técnicos.
- [ ] Capturar web M7 a 360/390/768/1366 px y revisar imágenes/videos.


## M7 — cierre de evidencia visual QA-VIS-076
- [x] Renderizar 33 páginas HTML/PDF y 39 páginas Word de Partes III/IV/V/VI.
- [x] Capturar M7 web a 360/390/768/1366 px con cinco acordeones expandidos.
- [x] Verificar 53 imágenes, cero rotas, cero alt ausentes, un alt vacío decorativo, cero overflow y cero errores.
- [x] Registrar seis iframes (cuatro IDs únicos); capturas negras con enlaces alternativos, reproducción pendiente de verificación real.
- [x] Confirmar imágenes de relé general 12/24 V en M7 y cerrar la brecha heredada QA-VIS-072.
- [ ] Corregir solapamiento sticky y espacios verticales excesivos de galerías.

## M8 — preparación
- [ ] Renderizar páginas fuente 109–115 como contexto y capturar M8 web en cuatro viewports.
- [ ] Verificar trazabilidad de los procedimientos de diagnóstico, reclamos y revisión técnica.
- [ ] Contrastar referencias cruzadas con M4, M5, M6 y M7.


## M8 — cierre de evidencia visual QA-VIS-077
- [x] Renderizar PDF/HTML índices109–115 y capturar web a 360/390/768/1366 px.
- [x] Verificar cuatro acordeones, tres tablas, tres iconos decorativos, cero imágenes rotas, cero alt ausentes, cero overflow y cero errores.
- [x] Confirmar que la tabla principal tiene scroll horizontal con aviso visible en móvil.
- [x] Cotejar el capítulo X «Revisión por falla» y verificar límites de triage.
- [ ] Corregir el solapamiento sticky en móvil/tablet.

## M9 — QA-VIS-078 (cerrado)
- [x] Renderizar fuente PDF/HTML contextual y Word Parte VI/Parte VII.
- [x] Renderizar web M9 en cuatro viewports y expandir los cinco acordeones.
- [x] Confirmar 9.2 incompleto y sin desarrollo en Word consultado.
- [x] Verificar lista de modelos, desinstalación y reactivación.
- [x] Registrar omisión parcial del método del botón de pánico y solapamiento complementario M6/M9.

## M10 — QA-VIS-079 (cerrado)
- [x] Renderizar índices PDF/HTML contextuales 66–73 y 94–98.
- [x] Renderizar M10 web a 360/390/768/1366 px y expandir cinco acordeones.
- [x] Confirmar ausencia de imágenes y cero errores/overflow.
- [x] Registrar falta de fuente directa para fabricantes, glosario y control documental.

## M11 — QA-VIS-080 (cerrado)
- [x] Renderizar GPS Tracker ST.pdf y GPS Tracker ST.docx.
- [x] Renderizar M11 en 360/390/768/1366 px y expandir tres acordeones.
- [x] Verificar pinout, independencia, imágenes, orden de trabajo y pruebas con monitoreo.
- [x] Registrar diagrama incompleto en la etiqueta del pin 87a, secuencia literal \\n y superposición sticky.

## M12 — preparación
- [ ] Renderizar Dashcam_JC371_Manual_v2.pdf y .docx.
- [ ] Comparar 19 acordeones, 29 imágenes, diagramas, cableado, instalación y pruebas.
- [ ] Renderizar M12 en cuatro viewports con todos los acordeones expandidos.

## M12 — resultados de auditoría visual automatizada QA-VIS-088 (2026-12-07)
- [x] Renderizar Dashcam_JC371_Manual_v2.pdf (15 páginas) y .docx (16 páginas convertidas).
- [x] Comparar las 19 secciones/acordeones, las 29 referencias de imagen (28 archivos WebP únicos), tablas, diagramas, cableado, instalación y pruebas frente a las fuentes.
- [x] Renderizar M12 en 360/390/768/1366 px con los 19 acordeones expandidos.
- [x] Confirmar carga de las 29 referencias, cero imágenes rotas, cero alt ausentes/vacíos y cero overflow horizontal.
- [ ] Verificar ampliación manual de imágenes, navegación con teclado y axe; no se consideran ejecutadas por el render visual.
- [ ] Confirmar ubicación y montaje en entorno real autorizado; no se declara validada por esta auditoría.
- **Hallazgos:** QA-VIS-081–087 en la auditoría única. La aceptación Beta física sigue pendiente y no bloquea el cierre de la auditoría observacional.
- **Evidencia:** run 47946450268, artifact 16116716375 (SHA-256 8cf1462c565f5428f786b152caf6ab5869191cb1670870ce635a00a93c400f46).

## M12 — reejecución de QA tras corregir el nombre de capturas (2026-12-07)
- [x] Corregir el prefijo de archivos de evidencia para identificar M12 y no M11.
- [x] Reejecutar workflow: run 47948110709, job 147078795375, SUCCESS.
- [x] Confirmar cuatro capturas web M12 y cero fallos detectados.
- **Artefacto:** 16116703377, `qa-visual-render-m12-dashcam-2`, SHA-256 43b9ffb68e5672e690fac6a5cd4d4a3918e83d4f2b1931bae10734bcad12e2b1.
- La ampliación manual de imágenes, teclado/axe y aceptación en dispositivo físico continúan pendientes.

## M12 — ubicación de montaje pendiente de decisión técnica (2026-12-07)
- [ ] No validar ni marcar como aceptada una ubicación final mientras persista la contradicción fuente QA-VIS-090.
- [ ] Obtener decisión técnica/OEM sobre parte inferior central frente a parte superior central detrás del retrovisor.
- [ ] Después de resolverla, verificar instalación real, visibilidad de cámaras y ausencia de obstrucción del retrovisor/cámara 2 en el vehículo autorizado.


## M2 — MAN-CORR-C06, verificación focalizada posterior a la corrección textual
- [x] Cotejar el pie de la figura de temperatura con Parte VII DOCX ¶118–120: el requisito es «requiere un módulo adicional».
- [x] Corregir la leyenda para que no contradiga el párrafo de 2.3.6.
- [ ] Ejecutar job Chromium focalizado en 320/360/390/430/768/850/1024/1440 px; comprobar cuatro acordeones, seis galerías, 14 figuras, carga/alt, overflow, consistencia del pie y errores JS/consola.
- **Evidencia:** workflow QA visual del commit que incorpora `scripts/qa/m2-peripherals.cjs`; resultado pendiente al crear este registro.
- **Alcance:** el QA visual global previo terminó FAIL con 99 incidencias en 149 ejecuciones y no permite atribuirlas a M2 desde el log resumido. El job focalizado aporta aislamiento; no reemplaza la revisión visual ni declara PASS antes de su ejecución.

## M2 — MAN-CORR-C07, trazabilidad de configuración estándar
- [x] Revisar las siete partes DOCX y el HTML fuente convertido.
- [x] Delimitar coincidencias parciales: Parte IV ¶155 (solo botón de pánico), Parte I ¶318 (aislar conductores no utilizados), Parte III ¶213/220 (dimensionar longitud suficiente/adicional para el recorrido y conexiones definidas).
- [x] Registrar las tres instrucciones sin respaldo directo en `Auditoria_MAN-CORR-C07.md`.
- [x] Conservar el bloque sin cambios; no se recibió aprobación técnica.
- [ ] Obtener fuente técnica o aprobación escrita antes de modificar las instrucciones.


## M2 — cierre MAN-CORR-C06 (2026-12-08)
- [x] Corregir pie de figura de temperatura para coincidir con el requisito de módulo adicional (Parte VII ¶118–120).
- [x] QA Chromium focalizado 320/360/390/430/768/850/1024/1440: 8/8 PASS, 0 incidencias.
- [x] Cuatro acordeones expandidos; seis galerías; 14 figuras; 14 imágenes cargadas y con alt; cero overflow; cero errores JS/consola.
- [x] HTML5 run 47980716720 SUCCESS; navegación/teclado 230/230 PASS.
- [x] axe M2 0 violaciones en 390/1366; revisión manual de nodos incomplete color-contrast: 5.47:1 y 14.82:1.
- **Evidencia:** run 47980716636, artifact 16132575942.

## M2 — MAN-CORR-C08, offset del encabezado 2.3.6
- [x] Confirmar causa: el encabezado 2.3.6 no tenía ID y no recibía el scroll-margin-top móvil aplicado a objetivos identificados.
- [x] Añadir ID único y offset específico de 4.5rem dentro del breakpoint ≤850 px.
- [ ] Verificar con Chromium que el gap entre encabezado y botón sticky sea ≥8 px en seis anchos móviles/tablet.
- **Respaldo CSS previo:** blob 377129f57d2c64446cc270e485e0dae5cb69dfd4.
- **Respaldo HTML previo:** blob 6b6ba36df8fa01ee4ec57d58b8f8d9c665364c98.


## M2 — MAN-CORR-C08, verificación geométrica del encabezado 2.3.6
- [x] QA Chromium PASS en 8/8 viewports; cero incidencias.
- [x] Gap del encabezado frente al botón sticky: 31–32 px en 320/360/390/430/768/850 px.
- [x] Control móvil oculto en 1024/1440 px.
- **Evidencia:** run 47981590596, artifact 16132737052.

## M1–M12 — MAN-CORR-C09, auditoría del offset sticky común
- [x] Identificar encabezados sin ID en M3/M4/M7/M8/M9/M11 y contrastar con hallazgos Beta QA-VIS-071/073/076/077/078/080.
- [x] Confirmar causa CSS común: scroll-margin-top no alcanza h2/h3/h4 sin ID.
- [ ] Extender el offset responsive a todos los encabezados h2/h3/h4 dentro de main.
- [ ] Verificar geometría Chromium de todos los encabezados afectados en 390/768 px; conservar C08 M2 PASS.


## M1–M12 — MAN-CORR-C09, implementación del offset sticky común
- [x] Extender scroll-margin-top de 4.5rem a h2/h3/h4 dentro de main en el breakpoint móvil/tablet.
- [x] Conservar el ID de M2 y retirar la regla CSS específica redundante.
- [x] Añadir prueba Chromium que recorre encabezados de M3/M4/M7/M8/M9/M11 a 390/768 px.
- [ ] Obtener resultado Chromium; todos los encabezados deben mantener gap ≥8 px frente al botón sticky.


## MAN-CORR-C09 — resultado parcial y repetición de QA
- [x] Recorrer 284 encabezados de M3/M4/M7/M8/M9/M11 en 390/768 px; todos con gap mínimo 31 px.
- [x] Identificar dos avisos `compute-pressure` procedentes de reproductores YouTube en M7, ajenos a la página principal.
- [x] Ajustar el reporte para conservarlos como avisos externos documentados; los demás errores siguen siendo bloqueantes.
- [ ] Repetir Chromium y confirmar PASS sin incidencias de la página principal.


## M11 — MAN-CORR-C10, ST-907
- [x] Comparar pinout web con la capa de texto de GPS Tracker ST.pdf p.1 y extracción DOCX.
- [x] Complementar alt y pie de figura para identificar pin 87a como cable azul; la fuente no especifica su uso en ese punto.
- [x] Corregir la secuencia literal `\n` entre el párrafo y la figura.
- [ ] Confirmar con ficha OEM/responsable técnico si pin 87a debe permanecer sin uso; no modificar esa instrucción sin aprobación.
- [ ] Ejecutar QA Chromium M11 y HTML5 posterior al cambio.


## MAN-CORR-C09 — ampliación de prueba de títulos principales
- [x] Detectar h1 M11 superpuesto: botón sticky top 8/bottom 56 px, h1 top 16/bottom 72 px.
- [x] Incluir h1 de header y main en el offset responsive de 4.5rem.
- [x] Ampliar prueba a M1–M12 y encabezados h1/h2/h3/h4 en 390/768 px.
- [x] Hacer que QA visual M11 falle ante focus.overlap=true y activar workflow ante cambios CSS.
- [ ] Ejecutar QA ampliado; todos los títulos deben quedar ≥8 px debajo del botón.


## MAN-CORR-C09 — cierre de offset sticky h1–h4 (2026-12-08)
- [x] QA Chromium M1–M12 en 390/768 px: 24 páginas, 448 encabezados, 0 incidencias, 0 avisos externos.
- [x] Gap mínimo 31 px en todos los encabezados h1/h2/h3/h4 frente al botón sticky.
- [x] Render M11: focus.overlap=false en 360/390/768/1366; tres imágenes cargadas, cero rotas/alt ausentes, cero overflow y errores.
- [x] HTML5 PASS; CSS conformance PASS; navegación 230/230 PASS; QA M2 focalizado PASS.
- **Evidencia sticky:** artifact 16133677196. **Evidencia M11:** artifact 16134895107.

## MAN-CORR-C10 — cierre descriptivo/HTML ST-907
- [x] Alt y figcaption identifican pin 87a como cable azul conforme a GPS Tracker ST.pdf p.1.
- [x] Literal `\n` eliminado.
- [x] QA M11 4/4 viewports PASS; tres imágenes cargadas, cero rotas, cero alt ausentes, cero overflow, cero errores JS/consola.
- [x] QA sticky verifica fila 87a Azul y ausencia del literal.
- [ ] BLK-006: confirmar técnicamente si pin87a debe permanecer sin uso. No cambiar la advertencia hasta aprobación.


## M12 — MAN-CORR-C11, correcciones estructurales y visuales
- [x] Reubicar encabezados 01–06 junto a sus secciones y colocar tabla de parámetros bajo 03 / Información de operación.
- [x] Diferenciar patrones LED rojo, verde, azul y blanco según PDF p.3.
- [x] Retirar duplicación de marcadores en pasos 1–3; conservar numeración de fotografías.
- [x] Agrupar fotos de pasos 1 y 3 en pares horizontales en tablet/escritorio y verticales en móvil.
- [x] Eliminar captura celular duplicada y texto OCR; reagrupar equipo + captura con marco y alt/captions; limitar captura a 340 px.
- [x] Reubicar encabezado 4.7 después de 4.6.
- [ ] Ejecutar QA Chromium 390/768/1366 y revisar capturas.


## MAN-CORR-C11 — diagnóstico de primera ejecución
- [x] Orden de secciones/tabla, secuencia 4.6/4.7, duplicados, pares, figura celular, límite 340 px, imágenes/alt y overflow PASS en 390/768/1366.
- [x] Identificar error del selector QA: aria-label en el div contenedor, no en table; corregido el selector sin modificar contenido.
- [ ] Repetir Chromium y confirmar tabla LED Rojo/Verde/Azul/Blanco.
# Lista de pruebas Beta — Manual Técnico GPS

**Propósito:** validar el manual desplegado en su entorno real. Esta lista es seguimiento posterior al despliegue y no bloquea la implementación, Code Review ni QA automatizado en Chromium.

## Antes de iniciar
- [ ] Confirmar URL y versión/commit desplegado.
- [ ] Registrar navegador, sistema operativo y dispositivo.
- [ ] Guardar fecha, responsable y evidencia de cada incidencia.

## Presentación y responsive
- [ ] Portada y navegación en móvil (360 y 390 px).
- [ ] MAN-UX-011: confirmar que «Manual de capacitación» queda en una línea y «Técnica» en segunda, centradas, sin recorte ni overflow a 360/390 px.
- [ ] Portada y navegación en tablet (768 px).
- [ ] MAN-UX-010/011: confirmar las dos líneas centradas del título y la presentación compacta de la portada a 768/1366 px.
- [ ] M1–M12 en escritorio (1440 px).
- [ ] M1–M12: comprobar en 320, 360, 390, 430, 768, 850, 1024 y 1440 px; repetir orientación vertical/horizontal y zoom en dispositivos físicos.
- [ ] Comprobar que no exista desplazamiento horizontal inesperado.
- [ ] Revisar alineación de títulos, párrafos, tarjetas, tablas, avisos e imágenes.
- [ ] Confirmar que diagramas, formularios e infografías se puedan leer y ampliar cuando corresponda.
- [ ] Confirmar que no haya imágenes rotas, recortes ni superposiciones.
- [ ] M11: abrir el manual desplegado en un navegador real y confirmar que la figura local del arnés ST-907 cargan en móvil y escritorio; comprobar zoom, proporción y ausencia de overflow horizontal.

## Navegación y operación
- [ ] Abrir cada módulo desde la portada.
- [ ] Probar índice, enlaces internos, enlaces profundos y retorno al inicio.
- [ ] Abrir/cerrar acordeones en móvil y escritorio.
- [ ] Verificar botones, enlaces y estados activos.
- [ ] Recorrer controles con teclado y comprobar foco visible.
- [ ] Revisar que el contenido no quede oculto tras el panel móvil.

## Contenido y medios
- [ ] M7: confirmar que los cuatro videos externos (Sleep Mode, bomba de combustible — método tradicional y tipo ignición, y motocicletas) cargan y reproducen el contenido esperado; registrar pantallas negras, errores o restricciones de acceso.
- [ ] Confirmar que cada imagen corresponde al paso o explicación junto a la que aparece.
- [ ] M2 §Serie GV300: confirmar que las vistas «IMAGEN 1» y «IMAGEN 2» aparecen antes de «IMAGEN 3» y que las figuras se leen completas.
- [ ] M11: confirmar que no hay visor PDF, iframe, embed, object ni enlace al PDF fuente en la interfaz.
- [ ] Revisar que los avisos críticos e importantes estén presentes y sean legibles.
- [ ] Comprobar títulos, numeración, tablas y pies de figura.
- [ ] Registrar cualquier discrepancia con módulo, sección y captura.

## Registro de resultados
- [ ] Clasificar cada hallazgo como bloqueante, importante o menor.
- [ ] Adjuntar captura y pasos para reproducir.
- [ ] No ejecutar procedimientos eléctricos del manual como parte de la prueba visual.
- [ ] Registrar resultados y crear tareas correctivas independientes.

**Criterio:** la ausencia de ejecución Beta no detiene el desarrollo. Las correcciones de seguridad que requieran fuente OEM/aprobación técnica conservan su propio estado y no bloquean tareas independientes.


## Accesibilidad manual post-despliegue
- [ ] M3: comprobar con lector de pantalla el orden de lectura de los datos de recepción, la advertencia ante discrepancias y las indicaciones Neutral/P; verificar foco y lectura de encabezados.
- [ ] M8 y M10: recorrer las tablas con teclado y lector de pantalla; comprobar asociación de encabezados, lectura de celdas y desplazamiento horizontal sin pérdida de foco.
- [ ] M7: revisar manualmente los reproductores externos que axe marca como incomplete y confirmar carga/reproducción de los cuatro videos.


## M11 — referencia visual ST-907 sin visor PDF
- [x] Confirmar estáticamente que la figura local del arnés existe en el repositorio y que M11 la referencia con alt y figcaption descriptivos; la tabla de pines también está presente.
- [x] Confirmar estáticamente que M11 no contiene visor PDF, iframe ni enlace al PDF fuente (no sustituye la prueba visual desplegada).
- [ ] Confirmar en navegador real que la figura aparece en móvil y escritorio.
- [ ] Ampliar la figura y comprobar legibilidad de las referencias, proporción y ausencia de recorte.
- [ ] Revisar la tabla de pines y registrar navegador, dispositivo, resolución, fecha y evidencia..


## M12 — Dashcam JC371
- [ ] Revisar texto, tablas e imágenes frente al DOCX y PDF fuente.
- [ ] Verificar carga y ampliación de imágenes en 360/390/768/1366 px.
- [ ] Verificar navegación, teclado, axe y ausencia de visor PDF.
- [ ] Validar ubicación de montaje antes de presentarla como definitiva.


## M12 — Dashcam JC371
- [ ] Comparar las 18 secciones HTML con el DOCX y el PDF de 15 páginas.
- [ ] Revisar las 29 figuras y sus 28 imágenes WebP únicas en el contexto correcto.
- [ ] Verificar carga y ampliación de imágenes en 360/390/768/1366 px.
- [ ] Verificar navegación, teclado, axe y ausencia de visor/enlace PDF.
- [ ] Confirmar que la ubicación controvertida no se presenta como definitiva.


## MAN-SOURCE-EXTRACT-SEPARATION-001 — extracción PDF/Word
- [ ] Confirmar que ninguna página PDF completa se publique como imagen.
- [ ] Comprobar extracción textual de PDF nativo y PDF escaneado mediante OCR.
- [ ] Comprobar que diagramas, iconos y señalizaciones se extraen como figuras independientes y conservan su texto integrado.
- [ ] Verificar orden de párrafos, tablas e imágenes en DOCX frente al documento original.
- [ ] Confirmar que cada imagen aparece junto a su explicación y que no existen notas de procedencia/editoriales en el contenido visible.
- [ ] Revisar carga, proporción, nitidez y ampliación a 360/390/768/1366 px.


## Resultados automatizados — MAN-SOURCE-EXTRACT-SEPARATION-001 (2026-12-03)

| Verificación | Resultado |
|---|---|
| Extracción PDF/Word y self-test | PASS |
| Cero páginas completas en artefactos | PASS |
| Orden DOCX párrafo/tabla/imagen | PASS |
| Responsive, 71 ejecuciones | PASS, 0 fallos |
| Overflow horizontal | 0 |
| Imágenes rotas | 0 |
| Imágenes sin alt | 0 |
| Navegación y teclado | PASS |
| Axe-core WCAG | Job SUCCESS; 1 violación moderada landmark-unique en M12, corrección en curso |
| Revisión manual en dispositivos físicos | Pendiente; no simulada |

M11 ST-907: dos imágenes WebP canónicas, sin duplicados; capturas revisadas a 390 y 1366 px. M12 JC371: 29 referencias y 28 WebP únicos; diagramas con rótulos conservados y capturas revisadas a 390 y 1366 px.


## M5 — herramientas, lote 2D
- [ ] Confirmar que la indicación del cúter orienta la hoja en dirección opuesta al cuerpo y al cableado interno.
- [ ] Verificar lectura y presentación de la sección en móvil y escritorio.

- [ ] M5: verificar que las precauciones de la remachadora describen las fallas por crimpeado incorrecto y la protección frente a humedad, vibración y corrosión.

- [ ] M2: comprobar en la versión física del GV300 la numeración, colores y funciones de los pines 4, 5, 7, 12, 15 y 16 contra la etiqueta/ficha de la revisión instalada.
- [ ] M2: confirmar que la nota aclara que las entradas/salidas programables no se conectan sin validar su configuración y que los cables no utilizados quedan aislados.

- [ ] M12: comprobar con lector de pantalla que las regiones de identificación, estados LED, accesorios y especificaciones se distinguen por sus nombres accesibles.


## Resultados automatizados — extracción y QA (2026-12-04, commit b92c3dd)
| Verificación | Resultado |
|---|---|
| Extracción PDF/DOCX, mapa e integradores M3/M5/M7/M11/M12/M4 | PASS — run 47254852055 |
| Auditoría de paridad Word→HTML | PASS — run 47254852055 |
| Navegación y teclado M1–M12 | PASS — run 47254852071 |
| Responsive Chromium | PASS — run 47254852071 |
| Axe-core WCAG M1–M12 | Job SUCCESS — run 47254852071; revisar informe y resultados incomplete, no equivale a cero hallazgos |
| Beta en dispositivos físicos y lector de pantalla | Pendiente; no simulada |

Artefactos publicados: fuentes-extraidas, fuentes-texto-trazabilidad, qa-visual-manual-137, qa-navigation-manual-137 y qa-accessibility-manual-137.


## M5 — coherencia de herramientas de desmontaje
- [ ] Confirmar en móvil y escritorio que la indicación de desarmadores reserva la herramienta plana a tapas/puntos de fijación compatibles y recomienda herramientas plásticas para clips de presión.


## QA automatizada — autoavance de acordeones (2026-12-05)
- Commit validado: 4c8484958c338dd66a895e7657965647e4232a17.
- HTML5 run 47485788240: SUCCESS; 154 mensajes informativos, 0 errores; node --check de JS PASS; CSS tinycss2 0 errores.
- Chromium run 47485788227: navegación/teclado 213/213 PASS; responsive 136/136 PASS, 0 incidencias; axe 26 escaneos, 0 violaciones y 0 críticas/serias, REVIEW por incomplete.
- Casos añadidos: no apertura al clic, autoavance al final, no cascada, scroll ascendente, cierre manual, hash directo, conservación de foco/hash y PageDown.
- Las pruebas físicas en vehículos, lectores de pantalla reales y validación en dispositivos GPS quedan como pruebas Beta manuales; no se marcan como realizadas por CI.


## M4 — verificación final y evidencias por servicio
- [ ] §4.4.2: comprobar que la indicación de verificar los LED remite a la documentación del modelo y la configuración del servicio; no presenta colores ni secuencias universales.
- [ ] §4.4.6: confirmar que la solicitud de pruebas y el envío de evidencias se describen mediante canales internos autorizados y destinatarios correspondientes.
- [ ] §4.4.7: comprobar que la lista Tracklink se distingue de la lista ControlCar y que ambas remiten al formulario vigente.
- [ ] Confirmar que el manual no publica IMEI/SIM reales, formularios completados, fotos de vehículos ni ubicaciones precisas del GPS o del botón de pánico.
- [ ] Verificar que las evidencias operativas reales se conservan únicamente en el sistema interno aprobado con acceso restringido. No usar datos reales ni fotografías sensibles en la prueba pública.


## QA automatizada — portada y secuencias visuales (2026-12-05, commit `3db59fae5f5de79bc38a9d251189adcbfa6272da`)
| Verificación | Resultado |
|---|---|
| HTML5 | SUCCESS — run 47526513685 |
| CSS | SUCCESS — run 47526513718 |
| Navegación/teclado | PASS — 230/230, run 47526513791 |
| Responsive Chromium | PASS — 136/136, 0 incidencias, run 47526513791 |
| axe-core | 28 escaneos, 0 violaciones y 0 hallazgos críticos/serios; REVIEW por comprobaciones incomplete |
| GitHub Pages build/deploy | SUCCESS — run 47526513015 |

Capturas finales: artifact `qa-navigation-manual-207.zip`, ID `15935029682` (`index-360.png`, `index-768.png`, `index-1366.png`). La inspección física en dispositivos reales y lector de pantalla sigue pendiente; CI no se considera sustituto de Beta.


## QA automatizada — matriz responsive de ocho anchos (2026-12-05, commit `da77eec631fd5f0bf815149af7db545bbef58a6f`)
| Verificación | Resultado |
|---|---|
| Responsive Chromium M1–M12 y M5 | PASS — 149 ejecuciones, 0 incidencias; run 47527518399 |
| Navegación/teclado | PASS — 230/230; run 47527518399 |
| axe-core | 28 escaneos, 0 violaciones/0 críticas-serias; REVIEW por incomplete |

La prueba física, orientación horizontal/vertical, zoom y lector de pantalla siguen pendientes; CI no sustituye Beta.


## Accesibilidad automatizada — transferencia de pendientes (2026-12-05)
- axe-core run `47541808858`: 28 escaneos, 0 violaciones, 0 críticas/serias; estado REVIEW.
- Revisión pendiente `color-contrast`: M10, M12, M2, M8 y prototipo editorial; 36 nodos agregados en anchos 390/1366. Las celdas/leyendas productivas de M2/M8/M10/M12 ya cuentan con medición runtime independiente (mínimo 13.57:1 en tablas y 14.82:1 en leyendas; sin centros cubiertos). El prototipo editorial queda pendiente de revisión visual manual.
- Revisión pendiente `frame-tested`: M7, 8 nodos en 390/1366; revisar reproductor externo cross-origin, nombre accesible, controles y carga. axe no puede inspeccionar su DOM interno.
- Mantener pendientes las pruebas con lector de pantalla real (M3, M7, M8 y M10) y dispositivos físicos. No marcar ejecutadas por resultados de CI.


## Seguimiento de accesibilidad — cierre de ejecución CI (2026-12-05)
| Verificación | Resultado |
|---|---|
| axe-core | SUCCESS — 28 escaneos, 0 violaciones, 0 críticas/serias; REVIEW por incomplete, run 47541808858 |
| Navegación y teclado | SUCCESS, job 145741521361 |
| Responsive Chromium | SUCCESS, job 145741521405 |
| GitHub Pages build/deploy | SUCCESS, run 47542200843 |
| Lector de pantalla real M3/M7/M8/M10 | Pendiente; no ejecutado por CI |
| Reproductor externo M7 (nombre accesible, controles y carga) | Pendiente de revisión manual; iframe cross-origin |
| Prototipo editorial: revisión visual de contraste | Pendiente de revisión manual |
| Pruebas físicas, orientación, zoom y uso real | Pendiente; no simuladas |

El resultado automatizado no equivale a conformidad WCAG global ni sustituye la aceptación Beta manual.


## M11 — reconciliación de prueba Beta ST-907 (2026-12-05)
- [ ] Verificar en navegador real que la figura local del arnés ST-907 carga correctamente, conserva proporción y permite leer las referencias en móvil y escritorio.
- [ ] Comprobar la continuidad visual del contenido M11, la tabla de pines y el pie/alternativo de la figura.
- [x] Auditoría estática: confirmar que M11 ya no contiene visor PDF/iframe; commit histórico de retirada `4063dceb7fcea7e2af7fe5077b604acb8c37a153`.
- Nota: se elimina de esta lista la comprobación de renderizado de dos PDF embebidos porque esos visores ya no existen en el HTML vigente. La comprobación real de figura/dispositivo sigue pendiente y no se marca como ejecutada por CI.


## Parte VII — reconciliación Beta posterior a lotes 21–24
- [ ] M4 §4.4.1: verificar comunicación, GNSS y cada periférico instalado, registrando correcto/con incidencia/no aplicable.
- [ ] M4 §§4.4.2–4.4.4: comprobar tendido del arnés, fijación, ausencia de tensión/rozamiento, conectores y reinstalación de paneles/mecanismos.
- [ ] M9 §§9.4–9.5: revisar navegación y lectura de desinstalación/reactivación; no utilizar datos reales IMEI/SIM ni fotografías sensibles en evidencia pública.
- [ ] M8 §8.4.5: confirmar que la advertencia de autodescarga no se interpreta como autorización para desconectar una batería instalada sin procedimiento OEM.


## M4 — criterio de aceptación de instalación en norma
- [ ] Confirmar que M4 §4.4.8 reúne seguridad, electricidad, arnés, componentes, integridad física, pruebas, documentación y limpieza.
- [ ] Verificar que una prueba obligatoria pendiente, falla sin corregir o documentación incompleta impide declarar la instalación aprobada.
- [ ] Comprobar en navegador real que el nuevo apartado 4.4.8 aparece en el acordeón correcto y mantiene lectura en móvil/escritorio.


## M8 — diagnóstico de no-arranque posterior a bloqueo
- [ ] Confirmar que el flujo indica detener nuevas pruebas y mantener el vehículo detenido en lugar seguro.
- [ ] Verificar que la identificación de fusible/relé remite al manual y diagrama OEM, sin asignaciones universales.
- [ ] Confirmar que solo se permite fusible del mismo tipo/amperaje y que no se sugieren puentes ni inversión de terminales.
- [ ] Comprobar que el caso se escala cuando la falla persiste o no se identifica el circuito.


## PDF — revisión de cobertura 63–115
- [ ] M7 §7.5: revisar en navegador la sección de localización de bomba/ignición y sus ejemplos específicos.
- [ ] M9 §9.1/9.3: verificar restricciones de vehículos y motocross 2T; confirmar que GPS Móvil aparece como alternativa cuando corresponde.
- [ ] M4 §§4.4.1–4.4.8: ejecutar checklist de pruebas, Monitoreo, tendido, paneles y aceptación en un vehículo de prueba autorizado.
- [ ] M8 §§8.2–8.4: revisar los flujos de no ubicación, no-arranque, movimiento falso, botón de pánico y batería.
- [ ] Medios: confirmar procedencia y variante de image15–17/image31; no incorporar imágenes con marca de agua ni diagramas genéricos de pinout.


## M1 — precisión GNSS y glosario (2026-12-05)
- [x] Revisión estática: M1 distingue GNSS/constelaciones, trilateración y comunicación móvil GSM/LTE.
- [x] Revisión estática: A-GPS se presenta como asistencia y no como sustituto de las señales satelitales.
- [ ] Revisar la legibilidad y el desplazamiento de las siete nuevas entradas del glosario en móvil y escritorio.
- [x] Revisión estática: IMEI e ICCID se definen como identificadores y su uso/registro se limita a canales o sistemas corporativos autorizados.
- Nota: los checks marcados corresponden al contenido HTML; la presentación y el desplazamiento siguen pendientes de Beta real.

## M2 — capacidades y conectores GV58LAU/GV75W (2026-12-05)
- [x] Revisión estática: las cuatro áreas funcionales se describen como capacidades posibles dependientes del modelo, accesorios, configuración y servicio.
- [x] Revisión estática: ante holgura, daño o falso contacto del GV75W, se indica suspender la instalación y solicitar un conector/arnés compatible; se prohíben empalmes directos como solución general.
- [x] Revisión estática: GV58LAU remite a la etiqueta/ficha técnica de la revisión instalada y descarta una secuencia universal basada solo en color.
- [ ] Verificar presentación responsive de los nuevos párrafos y listas en M2.


## M5 — multímetro digital y medición de corriente (2026-12-05)
- [x] Revisión estática: resistencia/continuidad se realizan solo con circuito desenergizado y aislado según el procedimiento del fabricante.
- [x] Revisión estática: la corriente se mide en serie; se prohíbe conectar el amperímetro en paralelo con la batería.
- [x] Revisión estática: se explican borne de corriente, límite del instrumento, fusible interno, rango inicial y exclusión de corrientes elevadas de arranque.
- [x] Revisión estática: al terminar, se indica desenergizar, retirar el instrumento y devolver la punta roja al borne de voltaje/resistencia.
- [ ] Verificar el procedimiento en práctica supervisada con un multímetro real; no se simula la prueba.


## M7 — medios originales de bomba e ignición
- [x] Integrar image15 (Ford Territory 2025, RY02), image16 (Ford Territory 2025, F29 10 A) e image31 (Honda Africa Twin 2022, FUEL PUMP 10 A) desde los medios originales, sin recreación.
- [x] Revisión estática de HTML: las tres figuras tienen texto alternativo, pie descriptivo y carga diferida; los pies conservan modelo/año y los valores fuente.
- [x] Confirmar estáticamente que image17 no se publica como figura y que su correspondencia exacta sigue pendiente.
- [x] Confirmar que el texto limita números, amperajes y ubicación a los modelos/años documentados y remite a verificación OEM.
- [ ] En navegador real, comprobar carga, proporción, legibilidad, recorte, pies y responsive en móvil/escritorio.


## M7 — lectura guiada de las referencias OEM (2026-12-05)
- [ ] En navegador, comprobar que las dos figuras Ford aparecen inmediatamente después del ejemplo Ford y que los cuatro pasos de lectura se entienden en móvil/escritorio.
- [ ] Confirmar que la figura Honda aparece junto a la referencia EFI y que el texto limita FUEL PUMP 10 A a Africa Twin 2022.
- [ ] Verificar carga, proporción, legibilidad y texto alternativo de las tres imágenes WebP.
- [x] Revisión estática: image17 no se presenta como figura y no se sugieren pruebas de corte, puentes ni pinouts universales.


## Reconciliación estática M7 — 2026-12-05
- Se marcan como verificadas únicamente las condiciones observables en el repositorio: rutas y figuras, alt, pies, carga diferida, límites de modelo/año y ausencia de publicación de image17.
- Las comprobaciones de carga real, proporción renderizada, legibilidad, recorte y responsive en navegador/dispositivos siguen sin marcar y requieren aceptación Beta real.


## Reconciliación estática M11 — 2026-12-05
- La figura `imagen st907_referencia_arnes2.png` está presente (blob `e8e377577aaefe415655c080b823f43d1dadead9`) y su HTML contiene alt y pie. La sección conserva la tabla de pines; no hay referencias PDF ni iframe.
- La verificación de carga en navegador, zoom, legibilidad, proporción y responsive continúa pendiente de Beta manual.


## Reconciliación estática M1/M2/M5 — 2026-12-05
- Se comprobaron los criterios textuales de GNSS/glosario, conectores GV58LAU/GV75W y uso seguro del multímetro directamente en los HTML vigentes.
- Las comprobaciones de lectura, desplazamiento, responsive y práctica con multímetro real permanecen abiertas. No se declara aceptación Beta visual ni práctica.


## M3 — aseguramiento del área de trabajo (revisión estática 2026-12-05)
- [x] Confirmar en HTML que M3 §3.1.3 contiene preparación/delimitación del área y condiciones de acceso despejado.
- [x] Confirmar que aparecen cinco verificaciones previas y la figura local `m3_aseguramiento_area_trabajo.webp` con texto alternativo.
- [ ] Cotejar los cinco criterios y la secuencia contra el documento DOCX fuente; la presencia en HTML no demuestra paridad completa.
- [ ] Validar la comprensión y aplicación de los criterios en un área de trabajo real, además de la presentación visual en móvil/escritorio.
- Nota: las marcas [x] corresponden exclusivamente a inspección estática del HTML, no a aceptación Beta práctica.


## M2 — unidades descontinuadas (2026-12-05)
- [x] Revisión estática: la definición contempla tanto el retiro de suministro para nuevas instalaciones como la obsolescencia de tecnología de comunicación, con 2G/apagón tecnológico como ejemplo contextual.
- [x] Revisión estática: se conserva el flujo de reemplazo por modelo vigente y reporte a Central de Monitoreo y a un superior ante fallas de comunicación, reinicios o daño físico.
- [ ] Confirmar en revisión editorial que el ejemplo de redes 2G se interpreta como caso contextual y no como regla universal de compatibilidad.
- Nota: las marcas [x] reflejan el texto del HTML y su comparación con la fuente; no constituyen prueba de operación de equipos ni aceptación Beta visual.


## M2 — guía de conexión rápida GV300 (2026-12-05)
- [x] Revisión estática: el texto indica comparar el arnés con la infografía lateral de la unidad antes de energizar.
- [x] Revisión estática: la comprobación queda condicionada a etiqueta y ficha técnica de la variante/revisión exactas; los conductores no utilizados deben aislarse individualmente.
- [ ] En una instalación de prueba autorizada, confirmar que el técnico identifica el arnés y consulta la documentación OEM de la unidad real antes de energizar; no usar pinouts genéricos.
- Nota: las marcas [x] reflejan presencia y alcance del texto HTML, no validación eléctrica de conexiones.


## M3 — aproximación inicial con el cliente (2026-12-05)
- [x] Revisión estática: M3 §3.1.4 contempla atención en taller y domicilio, saludo cordial, presentación del técnico y solicitud de llaves/control.
- [x] Revisión estática: se solicita documentación vehicular para confirmar los datos antes de continuar con la inspección.
- [ ] Comparar la infografía fuente de Parte II con la figura web y confirmar que no se omite ningún paso visual.
- [ ] Validar la secuencia en una recepción real supervisada y revisar su lectura en móvil/escritorio.
- Nota: las marcas [x] confirman solo presencia del texto HTML, no ejecución de recepción real.


## M3 — procedimiento de encendido y registro de testigos (2026-12-05)
- [x] Revisión estática: el procedimiento diferencia llave mecánica y Smart Key.
- [x] Revisión estática: para Smart Key, la activación de ignición/arranque remite a instrucciones OEM y evita fijar una secuencia universal de pulsaciones.
- [x] Revisión estática: se indica registrar en la hoja de trabajo los testigos que permanezcan encendidos después del arranque.
- [ ] Validar la secuencia con modelos de vehículo de prueba autorizados y confirmar que el procedimiento OEM se sigue correctamente.
- Nota: las marcas [x] verifican texto HTML; no representan arranque real ni aceptación Beta de vehículo.


## M3 — voltaje y verificación del sistema de baterías (2026-12-05)
- [x] Revisión estática: el contenido distingue sistemas de 12/24 V y explica configuraciones de baterías en serie/paralelo.
- [x] Revisión estática: la tensión se confirma con instrumento/documentación; no se recomienda inferirla por el brillo de un probador de línea.
- [x] Revisión estática: se incorpora la regla de no desconectar la batería durante la instalación y se limita el ejemplo Honda; no se indica conducir el vehículo para apagar testigos.
- [ ] Validar el flujo con un vehículo de prueba y responsable autorizado, sin desconectar batería ni ejecutar procedimientos no autorizados.
- Nota: las marcas [x] confirman contenido HTML; la práctica de campo permanece pendiente.


## M4 — higiene y limpieza durante/después de instalación (2026-12-05)
- [x] Revisión estática: el apartado 4.4.5 incluye protección de superficies, guantes cuando corresponda, orden de herramientas y retiro inmediato de residuos.
- [x] Revisión estática: incluye limpieza final, revisión de tablero/puertas/asientos/alfombras/consola, retiro de adhesivos ajenos a la instalación y checklist de entrega.
- [ ] Verificar en una instalación supervisada que el vehículo se entrega limpio, sin herramientas/residuos y con superficies en condición equivalente a la inicial.
- Nota: las marcas [x] confirman presencia del contenido en HTML, no una inspección física de vehículo.


## M5 — identificación de coaxial, fibra óptica y conductores comunes (2026-12-05)
- [x] Revisión estática: el contenido diferencia estructura y características de cables coaxiales, fibra óptica y conductores eléctricos comunes.
- [x] Revisión estática: se advierte sobre cables de sensores trenzados, circuitos SRS/airbag y líneas sensibles; no se recomienda cortar ni probar conductores desconocidos.
- [ ] Verificar la legibilidad de la figura comparativa en móvil/escritorio y validar el reconocimiento de conductores con práctica supervisada, sin intervenir líneas sensibles.
- Nota: las marcas [x] confirman presencia de contenido y advertencias en HTML, no una prueba práctica.


## M6 — desmontaje de paneles y almacenamiento de piezas (2026-12-05)
- [x] Revisión estática: se indican herramientas plásticas, localización de tornillos/retenciones ocultas y aplicación gradual de fuerza.
- [x] Revisión estática: se indica apagar el vehículo antes de desconectar periféricos, revisar seguros/orientación y no tirar de cables.
- [x] Revisión estática: se contempla proteger superficies, fotografiar conectores cuando sea necesario, ordenar piezas y reportar daños accidentales al superior.
- [ ] Validar el procedimiento en vehículo de prueba autorizado, incluyendo clips/fijaciones específicos del modelo y almacenamiento de piezas.
- Nota: no se recomienda aplicar lubricantes en clips sin validación de compatibilidad; las marcas [x] son verificaciones del HTML, no práctica de desmontaje.


## M3 — aseguramiento del área de trabajo / figura fuente image16 (2026-12-05)
- [ ] Confirmar que el workflow publica el artifact selectivo `parte-ii-image16-selectiva`.
- [ ] Verificar SHA-256 `61bbbe5d18d6e31b8d20f9fed98c3b05b566862716d0fbc34e9e651282433cad` y tamaño 1,751,641 bytes del PNG extraído.
- [ ] Comparar visualmente la figura fuente con `m3_aseguramiento_area_trabajo.webp`; registrar diferencias de contenido, no solo de formato/compresión.
- [ ] Confirmar que los cinco criterios textuales de M3 reflejan la figura sin omisiones ni añadidos.
- Nota: no se declara equivalencia visual hasta inspeccionar ambos recursos reales.


### M3 — aseguramiento del área de trabajo / figura fuente image16 (2026-12-05)
- [x] Extraer selectivamente el PNG fuente mediante workflow CI y verificar SHA-256/tamaño.
- [x] Comparar visualmente el PNG original con el WebP publicado: cinco bloques, textos, iconos, fotografías, marca y orden coincidentes; sin omisiones/añadidos detectados.
- [ ] Validar la comprensión y aplicación de los criterios en un área de trabajo real.
- [ ] Revisar presentación responsive en navegador/dispositivos móvil y escritorio.
- Nota: la comparación de archivos no equivale a aceptación práctica ni Beta responsive.


### M7 — fotografía de fusilera image17 Parte V
- [ ] Ejecutar extracción selectiva y verificar SHA-256/tamaño de image17.png.
- [ ] Revisar visualmente caja, etiquetas y elementos identificables frente al contexto fuente Ford Territory 2025.
- [ ] Confirmar si la variante fotografiada coincide con tabla image15 y esquema image16; si no es demostrable, mantener excluida.
- [ ] Si se aprueba su integración en una tarea separada, revisar presentación responsive en móvil/escritorio.
- Nota: no inferir compatibilidad ni publicar una correspondencia OEM que la imagen no demuestre.


### M7 — fotografía de fusilera image17 Parte V
- [x] Extraer selectivamente image17 y verificar SHA-256/tamaño.
- [x] Revisar la fotografía: caja de fusibles/relés y flecha naranja visibles.
- [x] Evaluar correspondencia con image15/image16: no se identifica de forma legible modelo, variante o referencia de caja; no queda demostrada la correspondencia exacta.
- [x] Decisión Beta/documental: mantener la imagen excluida; no publicar por inferencia.
- [ ] Reconsiderar únicamente si se obtiene evidencia OEM que identifique la variante y confirme la correspondencia.


### M3 §3.1.5 — cotejo de figura fuente Parte II V.4
- [x] Extraer image17 de Parte II y verificar SHA-256/tamaño (run `47562891291`, artifact `15951076975`).
- [x] Comparar PNG original con WebP M3: título, objetivo, ilustración, ocho componentes, pertenencias y registro fotográfico coincidentes.
- [x] Separar la lectura OCR adyacente de los pasos de encendido; no pertenecen a la imagen V.4.
- [x] Decisión: conservar el recurso actual; sin cambios productivos.
- [ ] Revisar presentación responsive y comprensión en Beta real.
- Nota: cotejo de archivo completado; no equivale a aceptación práctica/dispositivo.


### M3 §3.1.6.1 — figura de confirmación de identidad del vehículo
- [ ] Extraer image15.png de Parte II y verificar SHA-256/tamaño.
- [ ] Comparar visualmente con m3_identificacion_vehiculo.webp: campos, textos, iconos, orden y datos de ejemplo.
- [ ] Confirmar que la figura no incorpora ni omite requisitos de identificación frente a la fuente.
- [ ] Registrar decisión y mantener datos de ejemplo sin tratarlos como datos reales.


### M3 §3.1.6.1 — identidad del vehículo (revisión fuente)
- [x] Ejecutar extracción selectiva y verificar tamaño/SHA-256 (run `47563230602`, artifact `15950883092`).
- [x] Confirmar los seis campos de la fuente: marca, modelo, color, año, placa y VIN.
- [x] Confirmar que M3 documenta comparación con orden/documentos y detención/registro/reporte de discrepancias antes de intervenir.
- [ ] Recuperar WebP destino y comparar visualmente textos, iconos, orden y datos de ejemplo.
- [ ] Revisar presentación responsive en Beta real.
- Nota: la cobertura semántica no sustituye cotejo visual ni aceptación práctica.


## Reconciliación pendiente — Parte II V.5 / M3 §3.1.6 (2026-12-05)
- Fuente: Parte II DOCX §§V.5, párrafos 239–245; siete figuras image18–image24 (WMF/PNG/JPEG/EMF).
- Destino: M3 §3.1.6, procedimiento de encendido.
- Extracción selectiva instrumentada con validación individual de tamaño/SHA-256; CI y cotejo pendientes.
- Criterio: respetar diferencias de sistemas de arranque, mantener Smart Key sujeto al fabricante y revisar procedencia/atribución antes de publicar medios.


### M3 §3.1.6 — procedimiento de encendido (Parte II V.5)
- [ ] Ejecutar extracción selectiva de image18–image24 y verificar tamaño/SHA-256 de cada original.
- [ ] Inspeccionar las cinco figuras del párrafo 239 y las dos del párrafo 245; convertir copias WMF/EMF solo para visualización.
- [ ] Comparar secuencia de llave mecánica, Smart Key, pedales y registro de testigos con M3.
- [ ] Revisar procedencia, marcas de agua y atribución de recursos.
- [ ] Confirmar que M3 no fija pulsaciones Smart Key ni aplica embrague a todos los vehículos.
- [ ] Revisar responsive y legibilidad en Beta real.


### M2 — GV58LAU / rango de alimentación (MAN-WORD-MIGRATION-002-GV58LAU-VOLTAGE-001)
- [x] Confirmar tabla fuente de Parte I y lista existente en M2.
- [x] Incorporar rango 8–32 V en el conductor rojo, con alcance limitado al bloque GV58LAU y verificación de etiqueta/ficha técnica.
- [x] Revisar diff: una frase añadida, sin cambios adyacentes.
- [ ] Revisar presentación visual en escritorio/móvil.
- [ ] Confirmar el rango contra la ficha técnica/etiqueta de la revisión exacta de la unidad; no declarar validación OEM hasta disponer de esa evidencia.


### M3 — Parte II V.6–V.8 / testigos y funciones eléctricas
- [x] Confirmar cobertura textual de testigos del tablero y registro de los que persisten tras el arranque.
- [x] Confirmar instrucción de revisar, comunicar y registrar anomalías eléctricas.
- [x] Confirmar revisión de funciones disponibles y figuras relacionadas en M3.
- [x] Identificar duplicados de medios por SHA-256 para evitar repetición.
- [ ] Comparar visualmente image25/image26/image27–image30 con los recursos publicados en M3.
- [ ] Revisar legibilidad y composición responsive en móvil/escritorio.



### M3 §3.1.6 — V.5 / revisión estática del procedimiento de encendido
- [x] Inspeccionar el bloque M3 de preparación, freno de estacionamiento, transmisión, llave mecánica, Smart Key y registro de testigos persistentes.
- [x] Confirmar que M3 no fija pulsaciones Smart Key universales ni exige embrague en todos los vehículos.
- [x] Registrar la discrepancia de la presentación derivada sin trasladarla al procedimiento normativo.
- [ ] Extraer y verificar image18–image24 desde el DOCX original.
- [ ] Comparar los siete medios originales con los recursos publicados en M3 y revisar procedencia/atribución.
- [ ] Revisar responsive en móvil y escritorio.
- Nota: la revisión estática no equivale a cotejo visual primario ni a prueba práctica.


### M3 — Parte II V.6–V.8 / inspección visual secundaria
- [x] Inspeccionar las diapositivas 9–10 de la presentación derivada como referencia secundaria.
- [x] Confirmar cobertura temática general de testigos y grupos de funciones con texto/alt de M3.
- [ ] Cotejar image25/image26/image27–image30 del DOCX original contra assets M3.
- [ ] Resolver cualquier diferencia de agrupación solo con la fuente DOCX primaria.
- [ ] Revisar legibilidad y composición responsive en móvil/escritorio.
- Nota: no declarar equivalencia exacta por comparación con la presentación derivada.



### M3 §3.1.6.1 — identidad del vehículo / revisión secundaria
- [x] Inspeccionar la diapositiva 4 de la presentación derivada y confirmar los seis campos de identificación.
- [x] Confirmar cobertura textual en M3: marca, modelo, color, año, placa y VIN.
- [x] Confirmar regla de detener, registrar y reportar discrepancias antes de intervenir.
- [ ] Recuperar image15.png del DOCX original y validar tamaño/SHA-256.
- [ ] Comparar el PNG original con `m3_identificacion_vehiculo.webp`: textos, iconos, orden, composición y datos ilustrativos.
- [ ] Revisar responsive móvil/escritorio.
- Nota: la presentación derivada solo aporta referencia secundaria; no prueba paridad del original.



### M3 §3.1.6.1 — identidad del vehículo / cotejo primario
- [x] Recuperar artifact selectivo `15950883092` y verificar PNG original.
- [x] Confirmar tamaño, dimensiones y SHA-256.
- [x] Comparar visualmente image15 con `m3_identificacion_vehiculo.webp`: seis campos, textos, iconos, ilustración, marca, regla y distribución coincidentes.
- [x] Confirmar que los datos de ejemplo permanecen ilustrativos.
- [x] Decisión: conservar recurso M3; sin cambios productivos.
- [ ] Revisar responsive en móvil/escritorio y comprensión en Beta real.
- Nota: el cotejo de archivo no sustituye la aceptación práctica ni responsive.



### M3 — Parte II V.6–V.8 / contraste de assets secundarios
- [x] Visualizar `m1_inspeccion_de_vehiculo_12.png` y contrastar con lámina de tablero/mandos de presentación derivada.
- [x] Visualizar `m1_inspeccion_de_vehiculo_14.png` y `m1_inspeccion_de_vehiculo_15.png`; coinciden con los grupos de funciones de la diapositiva 10.
- [ ] Inspeccionar `m3_testigos_tablero_compacto.webp`; la descarga base64 recibida quedó truncada.
- [ ] Cotejar los originales DOCX image25–image30 con los recursos M3.
- [ ] Revisar responsive móvil/escritorio.
- Nota: revisión secundaria no sustituye cotejo primario.



### M3 §3.1.6 — V.5 / contraste visual secundario de assets
- [x] Visualizar los siete recursos actuales usados en el procedimiento de encendido.
- [x] Confirmar correspondencia temática con freno de estacionamiento, P/neutral, llave, testigos, pedal y Start/Stop.
- [x] Mantener Smart Key conforme al fabricante, sin adoptar pulsaciones fijas de la presentación derivada.
- [ ] Extraer image18–image24 del DOCX primario y verificar tamaño/SHA-256.
- [ ] Comparar cada original con su asset M3 y revisar procedencia/marcas de agua.
- [ ] Revisar responsive móvil/escritorio.
- Nota: la inspección secundaria no demuestra paridad primaria.



### M3 — recurso de testigos del tablero / incidencia de imagen
- [x] Comprobar referencia HTML a `m3_testigos_tablero_compacto.webp`.
- [x] Verificar tamaño reportado por GitHub (5,817 bytes) y cabecera RIFF/WebP (9,044 bytes declarados).
- [x] Confirmar que el decodificador no puede abrir el archivo.
- [ ] Recuperar image25.png original y verificar SHA-256/tamaño.
- [ ] Reconstruir WebP desde la fuente primaria y verificar que se decodifique.
- [ ] Comparar contenido y revisar presentación responsive.
- Nota: no usar imágenes de la presentación derivada como sustituto de la fuente original.



### M2 — GV58LAU / revisión visual de etiqueta
- [x] Inspeccionar la imagen M2 del equipo y registrar que el rótulo visible identifica rojo como VIN.
- [x] Confirmar que la etiqueta visual no contiene un rango numérico 8–32 V.
- [x] Mantener el rango únicamente en el bloque textual GV58LAU y sujeto a la revisión exacta.
- [ ] Confirmar 8–32 V con ficha técnica oficial/etiqueta de la unidad física correspondiente.
- [ ] Resolver la discrepancia documental «GV50Lau»/«GV58LAU» con evidencia OEM/editorial.
- [ ] Revisar el bloque en móvil/escritorio.
- Nota: la imagen respalda identificación de conductores, no la especificación de voltaje.


### M3 — MAN-IMG-ASSET-TESTIGOS-001 / recuperación secundaria local
- [x] Extraer xref125 de `Modulo 1.pdf`, página física 8 / impresa 28.
- [x] Verificar visualmente los siete símbolos y rótulos.
- [x] Generar WebP 889×377 (20,056 B); SHA-256 `ab7603ac32f8837ac490716fc2358f88b9e1599c8d410ceae2dcca35eb2b4fc2`.
- [x] Comprobar decodificación y coincidencia del tamaño RIFF con bytes reales.
- [x] Confirmar que M3 HTML mantiene referencia y texto alternativo correctos.
- [ ] Publicar el nuevo WebP en la rama de trabajo; el binario productivo sigue dañado.
- [ ] Recuperar DOCX image25 y cotejar; prevalece la fuente primaria.
- [ ] Revisar responsive móvil/escritorio y lectura en Beta.
- Nota: recuperación local secundaria; no equivale a paridad primaria ni a aceptación Beta.


### M3 — MAN-IMG-ASSET-TESTIGOS-001 / fuente primaria DOCX
- [x] Recuperar artifact de medios `15933803623`.
- [x] Extraer image25 y verificar tamaño/hash/dimensiones contra inventario.
- [x] Revisar visualmente siete testigos y precaución integrada.
- [x] Generar candidato WebP desde image25; decodificación e integridad RIFF PASS.
- [x] Extraer image26–image30 y verificar hash/tamaño/dimensiones; confirmar duplicados image27=image29 e image28=image30.
- [ ] Publicar WebP primario; el asset productivo sigue truncado.
- [ ] Cotejar image26–image30 con recursos M3 y verificar que no se dupliquen figuras.
- [ ] Ejecutar Beta responsive móvil/escritorio y revisar legibilidad.


### M3 — V.5 encendido y preparación del arranque / cotejo primario DOCX
- [x] Extraer image18–image24 y validar tamaño/SHA-256 contra inventario.
- [x] Comparar visualmente las siete figuras originales con los recursos vigentes M3; correspondencia de cada paso confirmada.
- [x] Verificar que WMF/EMF se inspeccionaron mediante copias y que los originales permanecen intactos.
- [x] Confirmar que no se adopta una secuencia fija de pulsaciones Smart Key; seguir instrucciones OEM del vehículo.
- [ ] Revisar legibilidad y distribución de las figuras en navegador móvil y escritorio.
- [ ] Validar el procedimiento en vehículo de prueba autorizado y bajo supervisión.
- Nota: el cotejo visual de fuente no equivale a prueba práctica ni a aceptación Beta.


### M3 — V.6–V.8 / cotejo visual primario DOCX
- [x] Recuperar image25–image30 directamente del artifact de medios del DOCX y validar los hashes/tamaños registrados.
- [x] Comparar image25 con el candidato WebP generado desde la fuente primaria; siete indicadores y precaución preservados, decodificación/RIFF PASS.
- [x] Comparar image26 con el recurso de inspección interior ya existente en M3/M1.
- [x] Confirmar duplicados image27=image29 e image28=image30 y su correspondencia con los dos grupos ya publicados; no duplicar medios.
- [x] Cerrar cotejo visual primario de fuente; no se requieren cambios HTML por contenido faltante.
- [ ] Publicar el WebP de image25 y verificar la recuperación del recurso en GitHub.
- [ ] Ejecutar Beta responsive móvil/escritorio en navegador y dispositivo.
- Nota: cotejo visual estático completado no equivale a reparación productiva ni aceptación Beta.


### M3 — Parte III §§9–12 / inspección y comunicación
- [x] Comparar inspección interior: paneles, parabrisas/polarizado, asientos/tapizados, herramientas y llanta de repuesto.
- [x] Comparar inspección exterior: carrocería, daños, faros, retrovisores, insignias y neumáticos.
- [x] Confirmar registro de anomalías en orden de trabajo.
- [x] Confirmar comunicación de observaciones, teléfono de contacto y firma del cliente.
- [x] Confirmar condición de completar inspección e informar al cliente antes de instalar.
- [ ] Ejecutar Beta visual responsive móvil/escritorio y prueba práctica supervisada.
- Nota: paridad documental/HTML estática completada; no equivale a aceptación Beta.


### Parte III — sección VI / consideraciones pre-instalación
- [x] Confirmar cobertura de 12/24 V, serie/paralelo y capacidad Ah.
- [x] Confirmar medición de tensión con multímetro; no usar brillo de probador como estimación de voltaje.
- [x] Confirmar selección de relé por tensión operativa.
- [x] Unificar criterio de desconexión de batería bajo procedimiento OEM, sin regla automática.
- [x] Añadir precaución para identificación/manipulación de CAN, coaxial y fibra óptica.
- [x] Revisar diffs y Code Review focalizado.
- [x] Validar sintaxis HTML de fragmentos modificados con HTMLParser.
- [ ] Validación práctica OEM y Beta visual móvil/escritorio.
- Nota: PASS estático no equivale a prueba en vehículo.


### Parte III — sección VII / desmontaje y ensamble de arnés
- [x] Confirmar herramientas plásticas, liberación de clips, tornillos ocultos y fuerza gradual en M5.
- [x] Confirmar fotos de orientación de conectores, almacenamiento ordenado y reporte de daños.
- [x] Confirmar ensamble, selección de calibre por especificación, tendido y protección del arnés en M4.
- [x] Retirar consejo genérico de lubricante; exigir compatibilidad OEM para plásticos/acabados.
- [x] Revisar diff y Code Review focalizado.
- [x] HTMLParser del fragmento modificado: PASS.
- [ ] Beta de desmontaje/reensamble en vehículo y validación de producto compatible.


### M7 — MAN-ELECTRICAL-CONTENT-102-LOTE31 / coherencia de relés (2026-12-06)
- [x] Confirmar que M7 §7.1 ya no publica el puente genérico 30–85 ni la activación negativa por pin 86 como procedimiento universal.
- [x] Confirmar que el caso Mitsubishi L200 2025 y sus figuras de cableado no permanecen en el contenido visible de §7.1.
- [x] Confirmar que se conserva la descripción general de terminales y la sección independiente de motocicletas.
- [x] Confirmar que el enlace de remisión a criterios OEM en §7.5 funciona y que no hay enlaces internos rotos.
- [ ] Revisión visual móvil/escritorio en navegador desplegado.
- [ ] Validación OEM para cualquier futuro procedimiento específico y prueba práctica solo bajo autorización técnica.
- Nota: verificación estática de contenido/HTML; no se realizó conexión ni prueba eléctrica.


### M7 — MAN-SRC-007A / bloqueo de arranque y medición IGN (2026-12-06)
- [x] Confirmar que el bloqueo de arranque se describe como impedimento de un nuevo arranque, no como método para detener un vehículo en marcha.
- [x] Confirmar que la medición IGN exige punto de prueba autorizado y método no invasivo, sin perforar aislamiento.
- [ ] Validar valores ON/START y secuencia de medición contra el diagrama OEM de cada variante aplicable.
- [ ] Revisión visual móvil/escritorio del módulo desplegado.
- Nota: corrección y revisión estática del texto; no se realizó medición eléctrica ni prueba en vehículo.


## M7 — rectificación de contenido fuente e imágenes (2026-12-06)

- [x] Restituir en M7 §7.1 la configuración general del relé y el caso particular Mitsubishi L200 GL 2025 desde la fuente Parte III.
- [x] Restituir las referencias a las figuras m2_configuracion_del_relee_3.png, _4.png y _5.png; los assets existen en assets/images/.
- [ ] Cotejar y migrar las imágenes originales faltantes de identificación de relés/fusibles de bomba de combustible e ignición.
- [ ] Incorporar las figuras fuente para señales de botones, Kill Switch/señal de ahogador, bloqueo de arranque, BCM y demás tipos de corte.
- [ ] Verificar que cada imagen conserve el contexto exacto de marca, modelo, año y variante, con pie explicativo.
- [ ] Ejecutar revisión visual real de M7 en móvil y escritorio tras completar la migración.
- [ ] Validación técnica/OEM y prueba práctica supervisada: pendientes; no marcar como aprobadas por la revisión estática.


## MAN-M7-IMG-SOURCE-001 — cobertura visual pendiente
- [ ] Push Start: figuras fuente para identificación de señal y configuración positiva.
- [ ] Bomba de combustible: leyenda de fusilera, fusible/relé, acceso posterior y conductor asociado.
- [ ] Alimentación de bomba: figuras de estados y comportamiento de las variantes documentadas.
- [ ] Ignición: identificación de relé/fusible, bobina y circuito IG1.
- [ ] BCM: figuras fuente y contexto del caso.
- [ ] Bloqueo de arranque: cable mecánico, circuito START y alimentación del switch.
- [ ] Motocicletas: fusible de ignición, Kill Switch, conductores de entrada/salida y recorrido.
- [ ] Señal de ahogador/CDI y relé de interfaz.
- [ ] Bomba EFI de motocicleta y ejemplo de fusible.
- [ ] Revisar cada imagen en móvil/escritorio, con texto alternativo y pie contextual.
- [ ] Prueba Beta visual real y revisión técnica/OEM cuando aplique.

### Integración parcial verificada
- [x] Imagen de referencia del botón Start/Stop añadida a la sección Push Start.
- [x] Imagen de referencia del mando Kill Switch añadida al apartado de motocicletas.
- [x] Diagrama de relé de pulso negativo para motocicleta añadido con advertencia de no extrapolar.
- [x] Comprobación estática: 17 referencias únicas, 0 recursos faltantes, div 35/35, p 65/65, figure 6/6.
- [ ] Completar el resto de imágenes fuente y ejecutar revisión visual móvil/escritorio.


## Norma de conservación y Ford Territory 2025 — seguimiento
- [x] Añadir norma: no retirar contenido ni imágenes salvo duplicado u obsoleto demostrado; documentos originales como fuente de verdad.
- [x] Retirar del contenido visible de M7 las referencias editoriales a archivos Word/PDF y notas internas de cotejo.
- [ ] Incorporar el archivo binario original de la fotografía de fusilera Ford Territory 2025 (image17.png) en assets/images, sin recreación.
- [ ] Mostrar la fotografía junto a la tabla RY02 y el esquema F29, con pie y texto alternativo.
- [ ] Revisar la visualización de la fotografía en móvil y escritorio y corregir la imagen que se ve negra.
- [ ] Completar figuras faltantes de bomba, ignición, BCM, START, Kill Switch y CDI/ahogador.


### Ford Territory 2025 — revisión de imágenes
- [x] Detectar que el bloque negro estaba en el margen de la tabla RY02, no en la fotografía física de la fusilera.
- [x] Aplicar recorte de presentación a la tabla RY02 sin reemplazar el archivo original.
- [x] Confirmar que la fotografía física original de la fusilera se ve correctamente al inspeccionar el recurso original.
- [ ] Incorporar la fotografía física original como asset independiente.
- [ ] Comprobar RY02, F29 y fotografía física en navegador móvil y escritorio.


### M7 — cobertura textual adicional
- [x] Comparación relé frente a fusible y consideraciones de bobina 85/86 añadidas.
- [x] Variantes Push Start señal única, doble y positiva añadidas.
- [x] Ejemplo ZNA Rich 6/Rich 7 incorporado como caso específico.
- [x] Ejemplos de cable de salida GPS GV310LAU azul y GV58LAU verde aclarados como referencias del equipo, no del cableado del vehículo.
- [ ] Comprobar las figuras originales que acompañan estos procedimientos y migrarlas sin omitirlas.
- [ ] Mantener en la migración image5/image6 con marcas de agua; revisar atribución sin eliminarlas.


### M7 — BCM y bloqueo de arranque
- [x] Diferenciar intervención sobre señal de ignición BCM y alimentación positiva del módulo.
- [x] Incorporar las dos configuraciones documentadas de relé para START y positivo del switch, con advertencias de aplicación específica.
- [ ] Incorporar y revisar las figuras originales asociadas.


### M7 — procedimientos de motocicletas
- [x] Ampliar identificación de entrada y salida del Kill Switch y recorrido hacia CDI/ECU.
- [x] Añadir criterios de calibre, ruta y detención ante pruebas que puedan apagar el motor.
- [x] Ampliar señal de ahogador/CDI y uso de relé de interfaz.
- [ ] Integrar fotografías originales de mando, cableado, CDI/ahogador y recorrido del arnés.
- [ ] Revisar visualmente el procedimiento completo en móvil y escritorio.


## Requisito visual transversal — MAN-M7-IMG-LAYOUT-002 (2026-12-06)
- [ ] Comparar cada grupo de figuras del módulo con su disposición original: dimensiones relativas, proporción, orientación, alineación, orden y posición respecto al texto.
- [ ] Confirmar que imágenes originalmente separadas no estén agrupadas en galería/carrusel/fila horizontal.
- [ ] En móvil, comprobar que las imágenes se adapten proporcionalmente, permanezcan completas y no generen scroll horizontal.
- [ ] Revisar escritorio y móvil; registrar las diferencias y no marcar el bloque como aprobado sin inspección visual.


### M7 — continuidad de ejemplos BCM e ignición (2026-12-06)
- [x] Confirmar que M7 incorpora Toyota Tacoma y Buick Envision como ejemplos de casos BCM, y Ford Territory híbrido como ejemplo de terminal negativo de bobina del relé de ignición.
- [x] Confirmar que los ejemplos se presentan como casos particulares y no como asignaciones universales.
- [ ] Cotejar e integrar las figuras originales asociadas a BCM/ignición.
- [ ] Verificar dimensiones, proporciones, alineación, orden y ubicación contextual de cada figura en móvil y escritorio.
- Nota: revisión documental/estática; no equivale a validación OEM ni prueba eléctrica.


### M7 — MAN-M7-IMG-LAYOUT-002 / tabla RY02 (2026-12-06)
- [x] Confirmar que la tabla RY02 se presenta completa, sin ampliación ni recorte CSS/inline.
- [x] Confirmar que el elemento conserva un contenedor de figura independiente y texto alternativo/pie.
- [ ] Verificar visualmente dimensiones relativas, alineación y proporción en navegador móvil/escritorio.
- [ ] Confirmar incorporación de la fotografía física original image17 junto a RY02/F29; permanece pendiente mientras no esté publicado el binario.
- Nota: revisión estática de HTML; no equivale a Beta visual real.


## MAN-MIGRACION-INTEGRAL-PDF-DOCX-001 — control de cierre de migración (2026-12-06)
- [ ] Inventario y hashes de las 14 fuentes verificados contra HEAD vigente.
- [ ] Extracción de texto, tablas, listas, notas, pies y figuras verificada por fuente.
- [ ] Partes Word I–VII cotejadas íntegramente con M1–M12.
- [ ] PDF consolidado cotejado íntegramente con las partes Word y el manual.
- [ ] Dos PDF históricos comparados y clasificados con evidencia, sin exclusión por su nombre.
- [ ] GPS Tracker ST DOCX/PDF migrado a M11 con texto y recursos pertinentes sin visor PDF.
- [ ] Dashcam JC371 DOCX/PDF migrado a M12 con contenido y medios pertinentes; discrepancias preservadas.
- [ ] Matriz final de cobertura sin omisiones confirmadas sin resolver.
- **Regla de secuencia:** no iniciar la auditoría/editoría visual global hasta que los puntos de migración e integridad anteriores estén completos.
- Las verificaciones de esta lista son puertas de control; no se marcan PASS sin evidencia trazable.


### MAN-M7-IMG-SOURCE-001 — Ford Territory image17
- [ ] Confirmar publicación binaria de `ford-territory-2025-fusilera-fisica.webp` y su referencia en M7 tras el workflow.
- [x] Preparar inserción contextual después de F29, con texto alternativo y pie, sin recreación.
- [ ] Continuar la migración de figuras originales restantes de Parte V.


### MAN-M7-IMG-SOURCE-001 — publicación binaria Ford Territory image17
- [ ] Confirmar que el workflow publique `assets/images/ford-territory-2025-fusilera-fisica.webp` (no basta con que el script la genere localmente).
- [ ] Confirmar que la ruta referenciada en M7 exista en el árbol Git.


### MAN-M7-IMG-SOURCE-001 — medios selectivos Parte V
- [ ] Confirmar publicación del artefacto `parte-v-m7-media-selective`.
- [ ] Inspeccionar todos los medios fuente incluidos y reconciliar cada uno con el contexto del DOCX y M7.


### MAN-MIGRACION-INTEGRAL-PDF-DOCX-001 — publicación M12
- [ ] Confirmar que el integrador Dashcam publique M12 sin rechazo non-fast-forward.
- [ ] Revisar el contenido de M12 frente al DOCX y PDF; la generación desde DOCX por sí sola no demuestra paridad PDF.


### MAN-M7-IMG-SOURCE-001 — lote Parte V image1–13 y image18–30
- [ ] Confirmar commit de los 26 medios originales y sus hashes.
- [ ] Confirmar que M7 referencia todos los recursos y que no hay rutas inexistentes.
- [x] Preservar QR originales y sus enlaces de video; no sustituir los QR por el reproductor embebido.
- [x] Mantener image13 compuesta como recurso original junto a los iconos lock/unlock individuales.
- [ ] Tras la migración de todas las fuentes, realizar cotejo editorial y visual global contra Word/PDF.


### MAN-M7-IMG-SOURCE-001 — medios Parte V publicados
- [x] 31/31 imágenes fuente de Parte V representadas en M7 (26 nuevos recursos y cinco recursos previamente migrados).
- [x] 48 referencias de imagen y 44 nombres únicos; cero referencias faltantes en el inventario requerido.
- [x] Hashes fuente validados para los 26 archivos originales copiados; se conservan los cinco recursos previos con trazabilidad.
- [x] QR de los cuatro videos conservados como imágenes y enlaces.
- [ ] Paridad textual Parte V con DOCX/PDF.
- [ ] Auditoría visual comparativa manual móvil/escritorio, que se realizará después de la migración integral.


## MAN-MIGRACION-EXTRACT-ALL-001 — cobertura real de fuentes
- [ ] Confirmar extracción de los siete DOCX de partes I–VII.
- [ ] Confirmar extracción del PDF consolidado y los dos PDF históricos.
- [ ] Confirmar extracción DOCX/PDF de GPS Tracker ST y Dashcam JC371.
- [ ] Confirmar que el comparador registra bloques de las siete partes (sin descartar `[PARRAFO N]`) y todos los PDF/DOCX disponibles.
- [ ] Revisar páginas OCR_NO_TEXT, páginas escaneadas y medios PDF pendientes.
- [ ] Crear matriz final de cobertura antes de modo auditor/editor.


### MAN-BATTERY-CONSISTENCY-M3-M5-001
- [ ] Confirmar que M3 y M5 no recomiendan desconexión general ni la presentan como alternativa para identificar líneas.
- [ ] Confirmar que la excepción queda limitada a aislamiento requerido por procedimiento OEM específico.
- [ ] Confirmar que se conserva la advertencia Honda: el técnico no conduce el vehículo para apagar testigos.
- [ ] Revisar consistencia con M4 y `Normas_repositorio.md`.


### M2 — cierre de cobertura textual Parte I
- [x] Confirmar definición de unidades descontinuadas con obsolescencia de red (ejemplo 2G) y flujo de reemplazo/reporte.
- [x] Confirmar cotejo del arnés GV300 con infografía lateral de la unidad exacta antes de energizar.
- [ ] Comparación visual manual de estos recursos con el Word/PDF, reservada para la fase auditor/editor posterior a la migración integral.


### MAN-DASHCAM-STRUCTURE-001 / MAN-DASHCAM-PDF-P15-001
- [ ] Confirmar publicación de los encabezados 01–06 y subsecciones 1.2, 4.1 Avisos y 4.7 Pruebas de funcionamiento.
- [ ] Inspeccionar el medio único del PDF Dashcam página 15 y decidir si contiene información que deba migrarse.
- [ ] Revisar los 14 medios PDF únicos de GPS Tracker ST y Dashcam frente a sus módulos.
- [ ] No marcar la migración PDF Dashcam completa hasta documentar el recurso de página 15.


### MAN-ELECTRICAL-CONTENT-102-LOTE30 — PDF pp.109–115
- [ ] Confirmar publicación del lote de texto M8 y que M9 §9.5 mantiene la reactivación.
- [ ] Revisar referencias a terminales 30/87a y cable blanco/café-pin85: siempre condicionadas al diagrama exacto.
- [ ] Confirmar que no se recomienda desconectar batería ni puentear conductores.
- [ ] Revisar recursos gráficos PDF únicos de las páginas cuando el artefacto selectivo se publique.

### MAN-PDF-DEVICE-MEDIA-SELECTIVE-001
- [ ] Confirmar que el workflow publique el artefacto `device-pdf-unique-media` tras corregir el delimitador TSV.


### M11/M12 — medios PDF únicos de manuales de dispositivo
- [ ] Confirmar que M11 incluye la fotografía interna del ST-907 con hash fuente verificado.
- [ ] Confirmar que el diagrama de arnés y el formulario de trabajo del ST-907 están representados; no duplicar el formulario manuscrito.
- [ ] Cotejar los 38 medios PDF únicos de Dashcam con las imágenes DOCX y M12.
- [ ] Confirmar que las figuras relevantes de componentes, cableado, fusilera, instalación y cámaras adicionales están representadas.
- [ ] Confirmar que M12 genera encabezados 01–06 y subsecciones 1.2/4.1/4.7 en cada ejecución del integrador.


### M11 — imagen interna ST-907 desde PDF
- [ ] Confirmar que la imagen interna del equipo corresponde al recurso PDF original y se muestra correctamente.
- [ ] Verificar que el diagrama de arnés y el formulario siguen presentes sin visor PDF.


### M11/M12 — cierre de migración de manuales de dispositivo
- [x] Cotejar 38 medios PDF únicos Dashcam con 33 imágenes raster Word y 29 referencias HTML; 28 recursos técnicos únicos están representados en M12.
- [x] Documentar exclusión de dos logotipos y ocho recursos negros/transparentes sin información visual útil.
- [x] Confirmar texto de Consideraciones finales PDF p.15 en M12.
- [x] Incorporar fotografía interna del ST-907 desde PDF p.1 image1 con SHA-256 verificado.
- [x] Confirmar diagrama de arnés, registro R2, tabla de pines y prueba de monitoreo limitada a ubicación en M11.
- [x] Confirmar candidatos automáticos 1.2 LED en M12.
- [x] Verificar integradores y Pages build/deploy exitosos.


### MAN-PDF-MEDIA-M4-M7-001
- [ ] Confirmar artefacto selectivo PDF páginas 41–42, 67–68 y 72–73.
- [ ] Cotejar recursos con M4/M7 y las fuentes Word; registrar los que ya estén representados.
- [ ] Verificar contexto Ford Territory 2025 y Yamaha WR155 sin extrapolar configuraciones.
- [ ] Confirmar QR/video y procedencia antes de enlazar o publicar.
- [ ] Revisar estructura y referencias de imagen tras integración.


### MAN-PDF-MEDIA-M4-M7-001
- [x] Extraer y revisar 14 medios PDF únicos de páginas 41–42 y 67–73.
- [x] Identificar duplicados visuales Ford Territory y motocicleta contra assets actuales.
- [ ] Revisar renders de páginas completas para resolver cuatro imágenes extraídas en negro.
- [ ] Integrar el diagrama de localización p.41 y la fotografía de ruta p.42 si el cotejo final confirma que no están representados.
- [ ] Añadir contexto Yamaha WR155 al recurso ya integrado si corresponde al mismo ejemplo.
- [ ] Ejecutar revisión estática de referencias y registrar cierre.


### M8 — PDF consolidado p.115: diagnóstico externo
- [x] Incorporar explicación de batería descargada y medición inicial de voltaje en reposo sin desconectar batería.
- [x] Incorporar terminales flojas, corroídas, sucias o con mal contacto.
- [x] Incorporar batería dañada con pérdida de capacidad de almacenamiento/descarga rápida.
- [x] Incorporar causas mecánicas relacionadas con compresión y sincronización.
- [ ] Confirmar HTML5/Pages tras publicar el cambio.
- [ ] Validar en Beta lectura y jerarquía de los nuevos subtítulos.

### M4/M7 — cotejo de medios PDF páginas 41–73
- [ ] Revisar en móvil y escritorio las dos nuevas figuras de M4: proporción, nitidez, contexto y pies.
- [ ] Revisar la figura Yamaha WR155 y la figura Italika DM150 en M7.
- [ ] Escanear el QR Yamaha WR155 desde el manual desplegado y confirmar que abre el video esperado.
- [ ] Confirmar que las imágenes no generan desbordamiento horizontal.


### Estado de QA automatizada de base — run 47680583399
- Navegación/teclado: PASS.
- axe-core: FAIL, 4 violaciones (estructura de listas/figuras en M7 y contraste en M10/M12/M2/M8); revisar en etapa de auditor/editor.
- Responsive: FAIL, 24 incidencias en 149 ejecuciones; revisar artefacto y repetir después de la integración final M4/M7.
- [ ] Confirmar QR Yamaha corregido y escaneable desde la versión desplegada.
- [ ] Repetir QA HTML5, accesibilidad y responsive después del recorte corregido.


### Repetición del integrador M4/M7
- [ ] Confirmar que el recorte QR corregido se genera y se registra sin error.
- [ ] Confirmar publicación del artefacto historical-pdf-media con 37 recursos.
- [ ] Repetir HTML5/Pages y QA visual después del commit final.


### M7 — Ford Territory 2025: procedencia y orden de figuras
- [ ] Confirmar que el rótulo de procedencia del manual de usuario Ford Territory 2025 aparece junto a F29.
- [ ] Comparar el orden de figuras con PDF y Word; no modificarlo sin cerrar el cotejo de ambas fuentes.


### MAN-PDF-MEDIA-M4-M7-001 — inspección del artefacto selectivo
- [x] Artefacto del run `47678069602` completado y 14 recursos inspeccionados.
- [x] Figuras M4 p.41/p.42 representadas en el módulo.
- [x] Figuras M7 de advertencia, Ford Territory, Yamaha WR155 e Italika DM150 cotejadas con recursos actuales.
- [x] QR Yamaha decodificado y destino coincidente con el enlace M7.
- [ ] Resolver p.73 img003: comparar la variante de relé con los diagramas existentes y migrar si es exclusiva.
- [ ] Revisar los cuatro recursos oscuros en el render de página completa para descartar pérdida de visualización.
- [ ] Revisar orden de figuras Ford y responsive M4/M7 en la fase auditor/editor.


### MAN-HISTORICAL-PDF-MIGRATION-001 — comparación visual
- [x] Confirmar artefacto corregido con 37 imágenes únicas y revisar hoja de contacto.
- [x] Asignar mapeo preliminar por página a M2–M7.
- [ ] Cotejar uno a uno con los 221 medios Word y los assets M1–M12.
- [ ] Revisar los 10 medios no estándar WDP/WMF/EMF.
- [ ] Integrar las imágenes exclusivas vigentes o justificar cada exclusión.


### MAN-HISTORICAL-PDF-CROSSCHECK-002
- [ ] Run de extracción actualizado termina SUCCESS.
- [ ] Confirmar artefactos `docx-media-verified` (221), `docx-media-nonstandard` (10) y `manual-assets-current`.
- [ ] Comparar los 37 medios PDF históricos con DOCX y HTML actuales; documentar coincidencias exactas, equivalencias visuales y recursos exclusivos.


### MAN-PDF-MEDIA-M4-M7-003
- [ ] Integrar diagrama original PDF p.73 img003 en M7 junto a señal Shock.
- [ ] Confirmar hash SHA-256 y tamaño del PNG copiado.
- [ ] Confirmar pie conserva «No es necesario cortar ningún cable» y limita el ejemplo al circuito representado.
- [ ] Verificar que el integrador es idempotente y que no duplica la figura.


### MAN-EXTRACTION-URL-DECODE-001
- [x] Diagnosticar fallo de extracción: ruta `src` percent-encoded no se resolvió.
- [ ] Repetir extracción y confirmar publicación de `manual-assets-current`.
- [ ] Confirmar éxito completo del job y conservar artefactos de comparación.


### MAN-PDF-HISTORICAL-UNIQUE-IMAGE-001
- [ ] Integrar fotografía original del interruptor de encendido PDF histórico II p.25 img001 en M7.
- [ ] Validar tamaño (577,445 bytes) y SHA-256 `8587ad985594b45e8f40885b4b8c9841fa5fc0f2817a2e72b757683c8d031a39`.
- [ ] Añadir pie contextual: la foto no identifica por sí sola 12V+, ACC, IGN ni START; validar con diagrama y método no invasivo.
- [ ] Verificar inserción idempotente del integrador y presentación responsive.

### MAN-PDF-MEDIA-M4-M7-003
- [ ] Integrar diagrama original PDF consolidado p.73 img003 (69,768 bytes; SHA-256 `136db1811ae1fa26c4f9bd5e94303a331ed1355e7d4910b91987d35d02687681`).
- [ ] Conservar la leyenda «No es necesario cortar ningún cable» y limitarla al circuito representado.


### MAN-PDF-MEDIA-M4-M7-004
- [ ] Ejecutar integrador M4/M7 y validar tamaño/SHA de ambos recursos.
- [ ] Confirmar las dos nuevas referencias de imagen en M7 sin duplicados.
- [ ] Confirmar HTML5/Pages y ausencia de enlaces rotos.
- [ ] Revisar ambas figuras y pies en móvil/escritorio.


### MAN-PDF-MEDIA-M4-M7-004 — corrección de publicación
- [x] Diagnosticar fallo: PNG generados no estaban incluidos en `git add`.
- [ ] Repetir workflow y confirmar que M7 y los dos assets se publican en el mismo commit.
- [ ] Confirmar Pages build/deploy SUCCESS.


### MAN-PDF-MEDIA-M4-M7-004 — publicación directa
- [x] Confirmar staging correcto: commit local incluyó ambos PNG y cambios HTML.
- [ ] Repetir workflow con push directo fast-forward, sin pull/rebase sobre artefactos no rastreados.
- [ ] Confirmar commit remoto y Pages deploy.


### MAN-PDF-MEDIA-M4-M7-004 — validación de push
- [x] Identificar y retirar las dos llamadas a `git pull --rebase` que impedían publicar commits de integración.
- [ ] Repetir extracción/integración y confirmar push remoto fast-forward.

### MAN-PDF-HISTORICAL-UNIQUE-IMAGE-001 — integración
- [x] Integrador copia el PNG histórico II p.25 con tamaño/SHA validados.
- [x] Figura incluida en M7 junto al bloque 12V+/ACC/IGN/START.
- [x] Pie evita inferir señales por la imagen y exige diagrama/método no invasivo.
- [ ] Revisar presentación móvil/escritorio y lectura del pie.

### MAN-PDF-MEDIA-M4-M7-003 — integración
- [x] Integrador copia el PNG PDF p.73 con tamaño/SHA validados.
- [x] Figura incluida en el bloque de señal Shock y conserva la leyenda «No es necesario cortar ningún cable».
- [ ] Revisar legibilidad del diagrama en móvil/escritorio.


### MAN-DOCX-NONSTANDARD-MEDIA-001
- [x] Convertir y revisar visualmente los 10 medios no estándar sin alterar originales.
- [x] Registrar nueve decisiones de duplicación/no publicación.
- [ ] Confirmar si `Manual_Borrador_parte_II__hdphoto1.wdp` está referenciado en OOXML y determinar su destino.
- [ ] Ejecutar prueba final de referencias una vez resuelto el WDP pendiente.


### MAN-DOCX-NONSTANDARD-MEDIA-001 — relaciones OOXML
- [ ] Run actualizado termina SUCCESS y publica `docx-nonstandard-reference-audit`.
- [ ] Revisar estado REFERENCED/ORPHAN_NO_RELATION de `Manual Borrador_parte II.docx` hdphoto1.wdp.


### Migración de medios DOCX no estándar
- [ ] Verificar que el artefacto incluya los 11 medios que reporta la auditoría OOXML, sin omisiones.
- [ ] Confirmar conversión visual de WDP/WMF/EMF y correspondencia con el contexto original.
- [ ] Comprobar que cada recurso útil esté representado en el módulo correcto o tenga una exclusión documentada.


### MAN-HISTORICAL-PDF-CROSSCHECK-002 — verificación documental
- [x] Artefacto histórico corregido contiene 37 medios únicos.
- [x] Contrastar los 37 medios con 166 assets actuales; 36 coincidencias SHA-256 y un recurso único ya integrado en M7.
- [x] Confirmar referencias de imagen de M1–M12 y registrar las decisiones en auditoría.
- [x] Run de extracción 47693991502 SUCCESS.
- [ ] Resolver contexto OOXML de las cuatro relaciones WDP pendientes antes de cerrar el lote DOCX.
- [ ] En fase posterior, revisar visualmente orden, pies, escala y responsive de las figuras; esta prueba no reemplaza la migración.

### MAN-DOCX-NONSTANDARD-OOXML-002 — verificación de medios
- [x] Confirmar 11/11 relaciones WDP/WMF/EMF con estado REFERENCED.
- [x] Confirmar 11/11 archivos presentes en el artefacto corregido.
- [x] Confirmar duplicado binario Parte II hdphoto2 / Parte I hdphoto1 mediante SHA-256.
- [ ] Recuperar contexto y destino de rId13, rId23, rId25 y rId27.
- [ ] Verificar si el relé gris y las imágenes de relés/prueba eléctrica requieren integración adicional.


### MAN-OOXML-CONTEXT-001 — prueba de trazabilidad
- [ ] Workflow SUCCESS con TSV OOXML ampliado.
- [ ] El TSV registra usos y párrafo de contexto para las 11 relaciones.
- [ ] Confirmar que rId13/rId23/rId25/rId27 quedan asociados a párrafos y texto legible.
- [ ] Validar que el informe no clasifique como huérfano un recurso con relación presente y uso en el XML.


### MAN-DASHCAM-PUSH-002 — concurrencia de publicación
- [x] Confirmar que el run 47695257183 falló por rebase automático en CHANGESLOG.md.
- [x] Verificar que el integrador ya no ejecuta pull/rebase.
- [ ] Repetir el workflow desde el HEAD actualizado y confirmar push fast-forward de M12.
- [ ] Confirmar que no se alteró main.


### MAN-DOCX-WDP-M7-003 — ejecución de integrador
- [ ] Confirmar conversión de los tres WDP a PNG y hash de origen.
- [ ] Confirmar referencias y pies en M7, sin duplicados.
- [ ] Verificar lectura en móvil/escritorio y Pages build.
- [ ] Revisar técnicamente en fase editorial el uso de brillo del probador como referencia de voltaje.


### MAN-WDP-WORKFLOW-YAML-001 — sintaxis y compilación
- [x] Corregir trigger YAML con salto de línea real.
- [x] Añadir el integrador WDP a py_compile.
- [ ] Confirmar run SUCCESS y conversión de medios.


### MAN-WDP-M7-004 — verificación de publicación
- [ ] Confirmar que el HEAD remoto contiene las tres referencias WDP en M7.
- [ ] Confirmar que los tres PNG existen y no están vacíos.
- [ ] Confirmar que los pies y textos alternativos están presentes.


### MAN-WDP-M7-005 — staging y publicación
- [ ] Confirmar staging de M7 y los tres PNG en el commit del integrador.
- [ ] Confirmar referencias y tamaños remotos después del push.


### MAN-DOCX-WDP-M7-006 — validación de publicación
- [x] Confirmar tres PNG publicados en assets/images.
- [x] Confirmar las tres referencias en modulo7.html.
- [x] Confirmar workflow de extracción SUCCESS.
- [ ] Confirmar Pages build 47697588816.
- [ ] Revisar legibilidad de marcados de relé y comportamiento responsive.


### MAN-PARIDAD-PARTE-I-001 — término de glosario M10
- [ ] Confirmar visualización del término 19 en el glosario M10.
- [ ] Revisar que no duplique «Datos de Orden de Trabajo».
- [ ] Confirmar el ajuste de la lista numerada y navegación responsive.
- [ ] Mantener sin publicar una tabla GV50Lau separada hasta validación del modelo.


### MAN-PARTE-III-CABLES-001 — ejecución del integrador M4
- [ ] Confirmar workflow SUCCESS y publicación de image41/image42.
- [ ] Confirmar que M4 muestra calibre 16, calibre 22 y la advertencia de sustitución.
- [ ] Revisar imágenes y pies en móvil y escritorio.


### MAN-PARTE-III-CABLES-002 — reintento de publicación
- [ ] Confirmar push fast-forward del commit con M4 y dos PNG.
- [ ] Confirmar registro actualizado de checkpoint y tareas.


### MAN-MIGRACION-WDP-M4-M12-007 — validación del lote integrado
- [x] Workflow de extracción 47698792160 SUCCESS.
- [x] Verificar artefacto con las 11 relaciones OOXML y 11 archivos fuente no estándar.
- [x] Verificar referencias y assets WDP en M7.
- [x] Verificar texto, advertencia y dos imágenes de calibre/empalmes en M4.
- [x] Confirmar commit de integración Dashcam M12.
- [ ] Confirmar Pages build/deploy posterior a los commits M12/WDP/M4.
- [ ] Revisar legibilidad y responsive de las figuras nuevas en Beta móvil y escritorio.
- [ ] Continuar paridad semántica de las fuentes restantes antes de auditoría visual global.


### MAN-PARIDAD-PARTE-VI-001 — viabilidad del bloqueo remoto en M4
- [ ] Confirmar que la sección distingue ubicación GPS y bloqueo remoto.
- [ ] Revisar que vehículos eléctricos/alta tensión no reciben instrucciones de intervención.
- [ ] Verificar que los criterios se leen correctamente en 360/390/768/1366 px.
- [ ] Confirmar navegación, encabezados y ausencia de desbordamiento.


### MAN-PARIDAD-PARTE-VII-001 — periféricos y uniones
- [ ] Revisar en Beta la ubicación y figuras de micrófono/parlante en M2.
- [ ] Confirmar que las referencias de pines de audio y buzzer mantienen advertencia de verificación por modelo/revisión.
- [ ] Resolver técnicamente la discrepancia de empalme tipo «cola de rata».
- [ ] Continuar triage de los candidatos restantes de Parte VII.


### MAN-A11Y-M7-M12-001 — listas y encabezados
- [ ] Confirmar axe-core sin violaciones de lista en M7.
- [ ] Confirmar axe-core sin salto de encabezado en M12.
- [ ] Revisar visualmente las figuras dentro de listas en M7 para asegurar que no alteran el diseño.
- [ ] Revisar resultados incomplete de iframes y contraste.



### MAN-PARTE-VII-PARKING-AREA-CLEANUP-001 — limpieza del área de estacionamiento
- [ ] Confirmar que M4 §4.4.5 indica revisar el área donde estuvo estacionado el vehículo y retirar restos de cable de la instalación.
- [ ] Comprobar que el punto no duplica la lista de residuos dentro del vehículo ni altera el resto del apartado.
- [ ] Revisar legibilidad en móvil y escritorio durante la Beta del módulo M4.


### MAN-PARTE-VII-GPS-STARTUP-001 — puesta en marcha del dispositivo
- [ ] Confirmar que M4 indique asegurar el conector y esperar el inicio/comunicación antes de continuar con las pruebas.
- [ ] Verificar que los indicadores LED se remitan a la documentación del modelo y servicio, sin secuencia universal.
- [ ] Confirmar que no se recomiende desconectar la batería.
- [ ] Revisar legibilidad en móvil y escritorio.


### MAN-PDF-BLOCK-ACTIVE-LOCK-001 — confirmación de bloqueo activo
- [ ] Confirmar que M8 indique consultar con Monitoreo si existe una solicitud vigente de bloqueo emitida por un usuario autorizado o tercero autorizado según el servicio.
- [ ] Verificar que la referencia a una entidad financiera sea condicional al contrato.
- [ ] Confirmar que no se instruya a desactivar/puentear el bloqueo ni a modificar relés/fusibles durante el triage.
- [ ] Revisar legibilidad de la tabla en móvil y escritorio.


### MAN-PARTE-VII-FUSE-FORMATS-001 — formatos físicos de fusibles
- [ ] Confirmar que M7 enumere Micro2, Micro3, Low Profile Mini, Mini Blade/ATM, ATO/ATC, Maxi Blade y PAL.
- [ ] Verificar que se indique confirmar formato, amperaje y especificación en la documentación OEM.
- [ ] Confirmar que no se utilice el color para inferir el circuito ni se sugiera intercambiar formatos.
- [ ] Revisar legibilidad en móvil y escritorio.


### MAN-PARTE-VII-FUSE-TEST-001 — comprobación de fusibles
- [ ] Confirmar que la inspección visual no se presenta como única prueba concluyente.
- [ ] Verificar que el probador/multímetro se use según instrucciones del instrumento y OEM.
- [ ] Confirmar que la continuidad solo se pruebe con el circuito desenergizado.
- [ ] Confirmar que se sustituya por el mismo formato y capacidad; sin puentes ni mayor amperaje.
- [ ] Revisar legibilidad en móvil y escritorio.


### MAN-PARTE-III-M6-DISASSEMBLY-001 — desmontaje y reensamble
- [ ] Confirmar que M6 indique revisar tapas y tornillos alrededor de manijas, portavasos y accesorios.
- [ ] Confirmar que la orientación y posición original de piezas, clips y tornillos pueda documentarse mediante fotografías cuando sea necesario.
- [ ] Verificar que la advertencia sobre lubricantes genéricos se mantenga y no recomiende aerosoles de forma universal.
- [ ] Revisar legibilidad de M6 §6.2 y §6.5 en móvil y escritorio.


- [ ] MAN-PARTE-III-M6-DISASSEMBLY-001: revisar M6 §§6.2 y 6.5 en móvil/escritorio; comprobar lectura de instrucciones de fijaciones, orientación y fotografías de referencia.


### MAN-PARTE-III-M3-TACHOMETER-001 — indicador de voltaje
- [ ] Confirmar que la mención al tacómetro está condicionada a que el vehículo disponga de indicador de voltaje.
- [ ] Confirmar que la lectura se presenta como referencia y se mantiene la comprobación con multímetro.
- [ ] Revisar legibilidad de la sección M3 en móvil y escritorio.


- [ ] MAN-PARTE-III-M3-TACHOMETER-001: comprobar en móvil/escritorio la lectura del apartado de voltaje y verificar que el tacómetro se presenta como opción dependiente del vehículo.


### MAN-PARIDAD-PARTE-III-001 — cierre textual y seguimiento visual
- [ ] Revisar en navegador móvil y escritorio M3 (indicador de voltaje), M6 (desmontaje) y M4/M7 (cobertura de arnés y relé).
- [ ] Confirmar que la lectura del tacómetro siga condicionada a que el vehículo disponga de indicador y se confirme con multímetro.
- [ ] Confirmar que no se use el brillo del probador como medición de voltaje.
- [ ] Confirmar que no se recomiende lubricante genérico para clips.
- [ ] Revisar las 13 figuras fuente de Parte III pendientes de coincidencia perceptual y su ubicación contextual.


### MAN-PARTE-III-MEDIA-001 — cotejo de imágenes fuente
- [ ] Confirmar integridad SHA-256 de cada medio extraído de Parte III.
- [ ] Comparar las 13 figuras sin coincidencia perceptual cercana con los recursos existentes de M1–M12.
- [ ] Confirmar que las imágenes originales no se recorten, recreen ni sustituyan.
- [ ] Revisar orden, proporción, alineación y ubicación contextual en escritorio y móvil.


### MAN-PARTE-III-MEDIA-001 — revisión de imágenes originales
- [ ] Verificar las 5 figuras nuevas de M3 (baterías, voltímetro y toma 12/24 V).
- [ ] Verificar las 3 figuras de M2 (arnés GV300 y GV58LAU) y sus advertencias de variante.
- [ ] Verificar las 3 fotografías de relé/arnés GV58LAU en M7.
- [ ] Confirmar que imagen 22 e imagen 26 no se dupliquen porque ya existe cobertura visual equivalente.
- [ ] Revisar en móvil y escritorio proporciones, orden, pies y legibilidad.


### MAN-PARTE-III-MEDIA-001 — figuras integradas
- [ ] Confirmar las dos figuras de baterías serie/paralelo en M3 y sus pies.
- [ ] Confirmar indicador de voltaje y toma de corriente 12/24 V en M3.
- [ ] Confirmar arnés GV300 y vistas de arnés GV58LAU en M2.
- [ ] Confirmar las tres vistas de relé/arnés GV58LAU en M7 y su advertencia de especificidad.
- [ ] Revisar que las figuras equivalentes de coaxial/fibra y guantes no se dupliquen.
- [ ] Revisar proporción, orden, carga y legibilidad en móvil y escritorio.


### MAN-DOCX-NONSTANDARD-OOXML-003 — verificación de cierre técnico
- [x] Confirmar la relación `rId13` con el contexto «Relay 12v o 24V».
- [x] Confirmar que `m7_rele_carcasa_sellada.png` existe y está referenciada en M7.
- [x] Confirmar que `hdphoto2.wdp` (`rId16`) es duplicado del icono de advertencia.
- [x] Confirmar presencia y referencias de los tres WDP únicos aprobados en M7.
- [ ] Revisar visualmente proporción, legibilidad y ubicación de las figuras en móvil y escritorio.


### MAN-PARTE-IV-IGNITION-CUT-001 — ubicación y figuras del corte de ignición
- [x] Confirmar que M7 conserve la distancia mínima de 20 cm desde el conector más cercano.
- [x] Confirmar que las ubicaciones alternativas de la fusilera, clúster, radio y módulo de clima estén contextualizadas.
- [x] Verificar la figura original de separación del corte y su relación con el procedimiento.
- [x] Verificar la figura original del ejemplo Ford Escape 2013–2019 y su pie contextual.
- [ ] Comprobar proporción, orden, legibilidad y ausencia de recorte en móvil y escritorio.


### MAN-PARTE-IV-MOTO-RELAY-001 — configuración de pulso negativo
- [ ] Confirmar que la mención de 87a sin uso esté limitada al diagrama específico.
- [ ] Confirmar que no se indique cortar el conductor original en la configuración ilustrada.
- [ ] Verificar que la referencia negativa desde batería esté condicionada al esquema exacto.
- [ ] Revisar legibilidad, orden y pie de figura en móvil y escritorio.


### MAN-PARIDAD-PARTE-IV-001 — triage de contenido
- [x] Revisar 20 candidatos POSIBLE_OMISION de Parte IV.
- [x] Verificar que los bloques excluidos/bloqueados no se conviertan en instrucciones universales.
- [ ] Revisar la paridad textual de los candidatos REVISAR_PARAFRASIS y PROBABLEMENTE_PRESENTE.


### MAN-PARTE-IV-CUT-SAFETY-001 — aislamiento de extremos
- [ ] Confirmar que la precaución esté condicionada a un procedimiento autorizado.
- [ ] Verificar que los extremos se mantengan separados y aislados.
- [ ] Confirmar la indicación de restaurar continuidad con un conector/terminal aprobado si el conductor no corresponde.
- [ ] Revisar presentación en móvil y escritorio.


### MAN-PARTE-IV-CUT-ENDS-001 — identificación de extremos
- [ ] Inspeccionar image35.png y confirmar su contexto visual.
- [ ] Confirmar integridad SHA-256 y dimensiones del original.
- [ ] Verificar que M7 identifique ambos extremos solo con instrumento y diagrama del vehículo.
- [ ] Confirmar que no se publique el pinout 30/87a sin validación específica.
- [ ] Revisar proporción y legibilidad móvil/escritorio.


- [ ] MAN-PARTE-IV-CUT-ENDS-001: confirmar en navegador real la carga de image35 en M7, proporción 1280:572, legibilidad del pie y adaptación en 360/390/768/1440 px.


### MAN-PARIDAD-PARTE-V-001 — imagen image28
- [x] Confirmar que image28 corresponde al arnés Yamaha WR155.
- [x] Confirmar equivalencia visual con `m7_moto_kill_switch_arnes.png`; no duplicar.
- [ ] Revisar en navegador móvil/escritorio el recurso existente y su pie contextual.




## MAN-PARTE-VI-MEDIA-001 — figuras y recursos de Parte VI
- [ ] Verificar figuras nuevas de M2/M4/M7 frente al contexto de origen.
- [ ] Confirmar proporción, orden, posición junto al texto y ausencia de recortes en 360/390/768/1366 px.
- [ ] Confirmar que recursos reutilizados entre partes no se publiquen duplicados.
- [ ] Verificar que diagramas de relé/CDI, señales de apertura, antenas y micrófono no sugieran pinouts o conexiones universales.


## M7 — Parte V, medios originales
- [ ] Confirmar en navegador que las figuras Push Start, bomba, ignición, BCM, bloqueo de arranque y motocicletas conservan orden, proporción y pies.
- [ ] Resolver image5 (marca de agua ManualsLib) y documentar la decisión de publicación.
- [ ] Verificar que image17 no se presente como asignación de fusibles de un modelo no identificado.
- [ ] Escanear image29 desde un dispositivo móvil y confirmar apertura del video de motocicletas; la decodificación estática ya coincide con el enlace M7.



## MAN-PARTE-V-MEDIA-RECONCILE-001 — retiro de imágenes con marca de agua
- [ ] Confirmar que M7 ya no carga image5/ManualsLib ni image6/RustyAutos.
- [ ] Confirmar que las dos URLs de assets devuelven 404 tras publicación.
- [ ] Verificar que image7 se mantiene con alt/pie de ejemplo Kia y advertencia de variante desconocida.
- [ ] Revisar la sección de bomba en 360/390/768/1366 px para confirmar que no queda espacio vacío ni salto de composición.


### MAN-M7-QR-VIDEO-EMBED-001 — reproductores en lugar de QR (2026-12-07)
- [ ] Confirmar que M7 no referencia ni muestra imágenes `*_video_qr.png`.
- [ ] Confirmar seis reproductores en las cinco posiciones fuente más el reproductor Sleep Mode existente, con cuatro IDs únicos.
- [ ] Pulsar Play y verificar reproducción real de bomba tradicional, bomba tipo ignición, alimentación temporizada y métodos de apagado en motocicletas.
- [ ] Confirmar los videos repetidos en ambos contextos (Sleep Mode/alimentación temporizada y Yamaha WR155/métodos de apagado) sin alterar sus destinos.
- [ ] Verificar enlaces alternativos de YouTube cuando el reproductor no cargue.
- [ ] Revisar proporción 16:9, orden, márgenes y ausencia de desbordamiento en 360/390/768/1366 px.
- Nota: este requisito supersede el criterio anterior de conservar los QR como imágenes; los archivos originales permanecen en el repositorio, pero no se muestran en el manual.


## MAN-QA-VISUAL-FUNCIONAL-001 — auditoría integral de fidelidad visual y funcional (2026-12-07)
- [ ] Comparar las siete partes DOCX y el PDF consolidado con M1–M10; registrar por página/sección/figura.
- [ ] Mantener M11 (GPS Tracker ST) y M12 (Dashcam) identificados como manuales complementarios.
- [ ] Alinear la jerarquía M3: 12 subtemas del panel lateral frente a un único acordeón.
- [ ] Verificar subtemas y tema activo en el panel lateral de todos los módulos.
- [ ] Entrar a cada módulo sin fragmento y confirmar apertura contextual del primer tema; probar enlaces profundos y avance automático.
- [ ] Desplazarse manualmente y confirmar que el tema resaltado sigue al contenido visible.
- [ ] Comparar Check Engine, EPC, Lock y Unlock con Word/PDF: iconos individuales, escala y posición.
- [ ] Comparar triángulos amarillos de nota/importante y rojos de advertencia; confirmar tamaño y contexto.
- [ ] Verificar infografías y formularios/órdenes: tamaño editorial, proporción, legibilidad y posición fuente.
- [ ] Para cada imagen Word, revisar marco, recorte, relleno, orientación y posición; no aprobar solo el raster extraído.
- [ ] Revisar figuras compuestas y secuencias para que no se separen ni agrupen distinto a la fuente.
- [ ] Revisar Orden de Instalación y Orden de Trabajo como documentos distintos y completos.
- [ ] Verificar transiciones/animaciones y `prefers-reduced-motion` sin interrumpir lectura.
- [ ] Probar cuatro videos únicos M7 con audio/video reales y enlaces alternativos.
- [ ] Inspeccionar 360/390/768/1024/1366 px; sin desbordes, superposiciones ni imágenes deformadas.
- [ ] Clasificar las 34 incidencias del run 47846422017 y separar defectos propios de avisos externos de YouTube.
- Nota: el workflow responsive terminó FAILURE (149 ejecuciones, 34 incidencias); axe-core y navegación/teclado terminaron SUCCESS. La auditoría visual manual sigue ABIERTA.

- [ ] Comparar el orden de las figuras Ford Territory 2025 F29, RY02 y fotografía de fusilera entre PDF, DOCX y M7; no reordenar hasta confirmar la fuente primaria.

- [ ] Confirmar escala y posición en móvil/escritorio de la infografía Parte II image15 / M3 identificación del vehículo; conservar la composición completa.
- [ ] Confirmar escala y posición de las figuras Parte IV image34 y image36 en M7; image36 debe permanecer como una sola composición de tres vistas.

- [ ] Verificar que el triángulo amarillo de M7 se muestre como icono compacto junto a su texto, no como figura de ancho completo.
- [ ] Verificar Check Engine como icono de tablero (Parte V image14) y no como figura de 260 px.
- [ ] Confirmar que Lock/Unlock se mantengan como dos iconos independientes y no aparezca la cuadrícula extraída de image13.

- [ ] Confirmar que las imágenes fuente con marcas de agua de Parte V no se muestran en M7 y que no se reinsertan sin alternativa autorizada.
- [ ] Verificar que diagramas/pinouts retenidos de Parte VI sigan bloqueados hasta validación OEM; registrar por separado exclusiones intencionales y omisiones reales.

- [ ] Confirmar estado inicial de acordeones en M1–M12: 66 botones, ninguno activo en HTML; validar apertura contextual sin hash y con hash.
- [ ] Revisar `README.txt`: no debe presentar todas las tareas históricas como completadas mientras el registro maestro tenga pendientes.

- [ ] Cerrar la revisión visual de los 13 medios de Parte III sin coincidencia perceptual cercana; confirmar si son equivalentes, faltantes o exclusiones justificadas.
- [ ] Verificar los recursos gráficos de Parte VII y documentar el estado del único bloque retenido por privacidad.
- [ ] Confirmar las dos validaciones técnicas pendientes de Parte I sin inferir modelo o comportamiento.


## MAN-QA-VISUAL-FUNCIONAL-002 — estructura de portada y navegación
- [ ] Confirmar que la portada sea la página inicial independiente y que la tabla de contenido del PDF no aparezca como página duplicada en el manual web.
- [ ] Confirmar que el panel lateral de portada incluya la introducción breve y el enlace a la introducción completa.
- [ ] Confirmar que la introducción completa aparezca al inicio de M1, inmediatamente después de la portada.
- [ ] Confirmar que el panel lateral genere su propia navegación por módulos/subtemas y que el elemento activo siga la sección visible al desplazarse manualmente.
- [ ] Confirmar que el glosario permanezca al final de cada módulo; no tratar esta ubicación como defecto.
- [ ] Repetir comprobaciones de navegación, estado activo y apertura/cierre del panel en móvil y escritorio.
- [ ] M1: comprobar la legibilidad de la tabla del glosario y su desplazamiento horizontal a 360/390/768/1440 px.
- [ ] M1: verificar que los apartados de conocimientos y glosario mantienen su orden y contenido íntegro al abrir/cerrar los acordeones.
- [ ] M2: comparar visualmente las figuras de modelos, etiquetas GV300, arneses GV58LAU/GV75W y tablas de pines con las fuentes; revisar orden, recorte, proporción y legibilidad en 360/390/768/1440 px.
- [ ] M2: comprobar que las advertencias específicas de GV58LAU y GV75W sean visibles, legibles y estén junto al modelo correspondiente; no ejecutar conexiones eléctricas como parte de la prueba visual.


## MAN-QA-VISUAL-FUNCIONAL-002 — Módulo 3: recepción y preparación
- [ ] Comparar en navegador las figuras fuente de aproximación al cliente, formulario de OT, testigos, inspección interior/exterior, baterías, voltaje y relé; registrar recortes, proporción, orden y legibilidad.
- [ ] Confirmar que las figuras de identificación del vehículo, aseguramiento del área e inspección visual interior se muestran completas y legibles en 360/390/768/1440 px.
- [ ] Comprobar el orden de los apartados de recepción: aproximación, identidad, aseguramiento del área, inspección y encendido; registrar si existe repetición de saludo.
- [ ] Verificar que las advertencias sobre no desconectar la batería y el procedimiento Smart Key se lean correctamente; no ejecutar pruebas eléctricas como parte de la revisión visual.

- [ ] M3: decidir si la fotografía fuente de baterías reales en serie/paralelo (Parte III, imagen 14) debe acompañar a los esquemas web; registrar la aprobación de su omisión o incorporación.
- [ ] M3: cotejar las imágenes fuente 18 y 19 del probador de línea con la decisión técnica registrada en QA-VIS-012.


## MAN-QA-VISUAL-FUNCIONAL-002 — Módulo 4: arnés, empalmes y periféricos
- [ ] Comparar visualmente las figuras fuente de empalme Wester Short, empalmes tipo T, terminales remachables, relé para motocicleta, micrófono y parlante con sus recursos web.
- [ ] Verificar que la imagen de calibres conserve legibles las referencias cable café 16 y calibre 22, y que no se recorte ninguna flecha o rótulo.
- [ ] Verificar las figuras de puntos de conexión, recorrido del arnés y empalmes escalonados en móvil/escritorio.
- [ ] Confirmar legibilidad de la lista de verificación final, evidencia fotográfica y criterios de aceptación en 360/390/768/1440 px.


## MAN-QA-VISUAL-FUNCIONAL-002 — Módulo 5: herramientas y seguridad
- [ ] Comparar individualmente las imágenes fuente de desarmadores, multímetro, probador de línea, cúter, pelacables, remachadora y otros materiales con sus recursos web.
- [ ] Distinguir fotografías, ilustraciones didácticas e iconos de advertencia; verificar que ningún icono se presente como fotografía o figura técnica.
- [ ] Revisar legibilidad de las advertencias del multímetro y probador de línea, especialmente las restricciones para CAN/LIN, airbags y módulos electrónicos.
- [ ] Comprobar en móvil/escritorio la presentación de listas de herramientas, imágenes y advertencias en 360/390/768/1440 px.


## MAN-QA-VISUAL-FUNCIONAL-002 — Módulo 6: desmontaje y desinstalación
- [ ] Comparar las figuras de Trim Tools, localización del GPS por botón de pánico, reinstalación y almacenamiento con las fuentes; comprobar si falta la figura de localización de PDF p. 104.
- [ ] Verificar que el procedimiento de desinstalación muestre claramente identificación de unidad/accesorios, restauración de circuitos, pruebas, OT, fotos y notificación a monitoreo.
- [ ] Comprobar que la reactivación indique el umbral temporal, la condición de unidad REC y las autorizaciones correspondientes una vez validadas.
- [ ] Revisar legibilidad de advertencias y listas de verificación en 360/390/768/1440 px.


## MAN-QA-VISUAL-FUNCIONAL-002 — Módulo 7: señales, relés e inmovilización
- [ ] Cotejar texto, diagramas y configuraciones de relés con las páginas y apartados fuente correspondientes; distinguir esquema ilustrativo de aplicación validada por vehículo.
- [ ] Comparar las fotografías de relés/arneses GV58LAU y las configuraciones particulares con la secuencia, recorte, proporción y contexto de la fuente.
- [ ] Revisar el orden y la composición de los ejemplos Ford Territory 2025 (RY02, F29 y fotografía de fusilera); no reordenar hasta confirmar la fuente primaria.
- [ ] Verificar Push Start, bomba de combustible, ignición, BCM y bloqueo de arranque: cada imagen debe conservar su contexto y no sugerir conexiones universales.
- [ ] Revisar Lock/Unlock: mantener los iconos individuales donde corresponda y determinar si la figura compuesta `m7_bloqueo_seguros_iconos.png` repetida dos veces en 7.2.2 es intencional o duplicada.
- [ ] Confirmar que Check Engine se presente como icono compacto y que los triángulos/avisos sean iconos junto al texto, no figuras ampliadas.
- [ ] Revisar las figuras de motocicletas y Kill Switch, conservando secuencia, proporción, pie y contexto del modelo.
- [ ] Probar seis instancias de video y cuatro IDs únicos; confirmar reproducción real de audio/video, enlaces alternativos y proporción 16:9.
- [ ] Revisar acordeones, panel lateral y navegación activa en 360/390/768/1024/1366/1440 px.
- [ ] No modificar código ni recursos durante la auditoría; registrar evidencia y hallazgos únicamente en el informe único.

## Criterio estructural aclarado por el responsable (2026-12-07)
- [ ] Glosario al final de cada módulo: ubicación correcta, no es incidencia.
- [ ] Introducción breve en el panel lateral de portada y contenido completo al inicio de M1, después de la portada.
- [ ] La tabla de contenido del PDF no se reproduce como página web; la sustituye la navegación propia del panel lateral.
- [ ] El panel lateral mantiene navegación independiente y sincroniza el tema activo con el contenido visible.

- [ ] Confirmar en M7 las cuatro parejas de recursos gráficos repetidos (`moto_rele_pulso_negativo.webp`, `m7_rele_interfaz_senal_positiva.png`, `m7_bloqueo_seguros_iconos.png`, `m7_advertencia_circuito.png`) contra la secuencia y contexto fuente; conservar repeticiones intencionales.
- [ ] Verificar que las 53 referencias de imagen que actualmente resuelven localmente sigan cargando correctamente en navegador; la comprobación estática de rutas no valida descarga/renderizado real.


## MAN-QA-VISUAL-FUNCIONAL-002 — M1, verificación pendiente para Beta/navegador real
- [ ] M1: comprobar tabla 1.2.10 en 320/360/390/430/768/1024/1440 px; verificar scroll horizontal interno, encabezados, foco del contenedor y legibilidad sin overflow global.
- [ ] M1: comprobar glosario 1.4 en 320/360/390/430/768/1024/1440 px; verificar ancho de columnas, cortes de palabras, altura de filas y ausencia de recorte.
- [ ] M1: verificar apertura/cierre de los cuatro acordeones, enlaces profundos, retorno al inicio y sincronización del panel lateral al hacer scroll manual.
- [ ] M1: revisar en navegador real la posición, tamaño y alineación de los dos iconos de triángulo; cotejar su color con la consecuencia técnica de cada aviso.
- [ ] M1: confirmar que el aviso de fusibles no se interprete como obligación universal hasta que QA-VIS-024 tenga resolución técnica documentada.


## M1 — actualización de clasificación y evidencia fuente (2026-12-07)
- [ ] En fase autorizada, cambiar el triángulo del aviso «Importante: la ubicación no es universal» a warning_icon1.png (rojo), porque omitir la consulta del diagrama antes de intervenir puede causar daño eléctrico. No modificar durante auditoría.
- [ ] Validar técnicamente la instrucción «Use siempre Add-a-Fuse» antes de definir si corresponde nota amarilla, advertencia roja o reformulación del bloque.
- [ ] M3: localizar «Verificación del Sistema de Baterías» y comparar las cuatro figuras PDF p.33 / Word Parte III p.4 (dos diagramas serie/paralelo y dos fotografías), verificando orden, tamaño, proporción, recorte, pies y presentación en 360/390/768/1440 px.
- [ ] Módulo de diagnóstico: cotejar Word Parte VII p.56 y pp.57–58 «Diagnóstico del sistema de carga y del alternador» con el módulo web de destino; resolver la diferencia de versión respecto del PDF consolidado.


## M1 — resultado de navegación automatizada (2026-12-07)
- [x] Enlace profundo M1 conserva hash y expande el acordeón destino (run 47858867300, artifact 16076068382, report.md PASS).
- [x] Navegación M1: Enter abre acordeón, Espacio cierra, retorno al índice funciona y no se registran excepciones JS en los escenarios ensayados.
- [x] Autoavance: abre el siguiente panel al llegar al final, no por clic ni al desplazarse hacia arriba; no abre paneles en cascada y conserva foco/hash.
- [ ] Abrir/cerrar manualmente cada uno de los cuatro acordeones de M1 y revisar sus estados en todos los viewports.
- [ ] Verificar que el panel lateral siga la sección visible durante desplazamiento manual (QA-VIS-001); el informe automatizado no cubre esta condición.
- **Resultado automatizado general:** 230/230 PASS. No equivale a aprobación visual/responsive completa ni a cierre de M1.


## Resultados del QA responsive transversal — run 47858867300
- [x] M1: verificados HTTP 200 y ausencia de overflow global, imágenes rotas, alt ausente y errores JS en 320/360/390/430/768/850/1024/1440 px.
- [x] M1: confirmados iconos warning de 34×34 px en los ocho viewports.
- [ ] M1: corregir en fase autorizada la tabla 1.2.10; a 320 px mide 238 px y a 390 px 308 px, sin scroll interno, pero con palabras partidas y filas excesivamente altas. El aviso de desplazamiento se muestra sin overflow.
- [ ] M4/M7/M11: revisar las señales del reporte QA-VIS-046 contra PDF/Word antes de aceptar o descartar los 34 avisos del script.
- **Resultado del job responsive:** FAIL, 149 ejecuciones y 34 incidencias; no hay errores de consola. Las incidencias se concentran en M4, M7 y M11; M1 no genera fallos en el reporte general, aunque QA-VIS-033 sigue confirmado por legibilidad.


## M1 — accesibilidad automatizada
- [x] axe-core en Chromium a 390 y 1366 px: HTTP 200 y cero violaciones, cero incomplete (run 47858867300, job 146767195828, artifact 16077167032).
- [ ] Completar revisión manual de lector de pantalla, navegación real con teclado y contenido alternativo; el PASS de axe-core no cubre por sí solo estas comprobaciones.


## QA-VIS-048 — cotejo visual de M1 1.3 y 1.4
- [x] Comparación PDF p.7 / Word Parte I p.8 con web M1 390/1440: siete competencias en el mismo orden general; QA-VIS-002 conserva los detalles de contenido que deben restituirse.
- [x] Comparación PDF p.8 / Word Parte I p.9 con tabla web: doce definiciones fuente, estructura convertida a tabla de dos columnas y términos adicionales; QA-VIS-003 conserva las diferencias de definición/terminología.
- [ ] Restituir contenido fuente en fase autorizada y volver a validar legibilidad de glosario a 320/360/390/430/768/1024/1440 px.


## QA-VIS-049 — cotejo visual de presaberes M1
- [x] PDF p.6 / Word Parte I p.7 comparados con web 390/1440: estructura de cuatro apartados y orden general conservados.
- [ ] Resolver QA-VIS-004: validar la terminología «Triangulación» / «Trilateración» y conservar la referencia fuente a latitud, longitud y altitud.
- [ ] Revisar el alcance de los bloques adicionales «Constelaciones GNSS» sin sustituir el contenido fuente.


## QA-VIS-050 — M1 1.2.1–1.2.10, comprobación visual y seguimiento
- [x] Inspeccionar captura Chromium M1 390 px desde 1.2.1 hasta 1.2.10; consultar captura 1440 px para la presentación de escritorio.
- [x] Cotejar renders PDF pp.32–33 y Word Parte III/VI/VII: separar material conceptual de M1 de procedimientos de preinstalación, arnés, fusibles, relés y diagnóstico.
- [x] Confirmar que no corresponde declarar omitidas en M1 las figuras de baterías, fusibles, relés y arnés que pertenecen a etapas/procedimientos distintos.
- [ ] Cuando se auditen los módulos de destino, comprobar la presencia y paridad de las figuras fuente: orden, proporción, resolución, recorte, pie y contexto semántico.
- [ ] Resolver QA-VIS-024 con validación técnica independiente antes de aprobar o reformular «Use siempre Add-a-Fuse».
- [ ] Corregir en fase autorizada QA-VIS-033: tabla 1.2.10 debe ser legible a 320–430 px; no debe mostrar indicación de desplazamiento si no existe scroll horizontal funcional.
- **Resultado:** QA-VIS-050 completa la comparación observacional. No equivale a aprobación Beta de M1 ni cierra los hallazgos pendientes.


## QA-VIS-051 — introducción general M1
- [x] PDF p.5 y Word Parte I p.6 comparados con capturas web Chromium 390/1440 px.
- [x] Cuatro párrafos y secuencia conservados; no se observan figuras fuente en esa página.
- [ ] Revisar fragmentación de palabras con guiones al final de línea en otros viewports y evaluar legibilidad con revisión visual/manual.
- [ ] Mantener cualquier corrección tipográfica o responsive fuera de la fase de auditoría, hasta autorización de implementación.
- **Resultado:** hallazgo visual registrado; no equivale a corrección ni cierre de M1.


- [x] Ampliar la revisión visual de QA-VIS-051 a 320/360/390/430/768/1024/1440 px; el patrón de fragmentación con guion aparece en todos, más notorio en 320/360 px.


## QA-VIS-052 — fuente HTML de referencia visual del PDF
- [x] Identificada `documentos/fuentes/manual/manual.html` y sus 115 PNG de página.
- [x] Verificada la estructura combinada: imagen de página más texto HTML posicionado; algunas páginas tienen fondo PNG blanco y texto extraído en HTML.
- [x] Método de inspección alternativo documentado para fallos de render PDF/Word: extraer PNG por base64 y revisar la capa de texto del pageN-div.
- [ ] Utilizar esta referencia en el cotejo visual continuo de M1 y los módulos siguientes cuando corresponda, registrando discrepancias sin editar código.


## QA-VIS-053 — diferencia de jerarquía entre HTML fuente y web M1
- [x] Fuente HTML p.6: 1.1–1.4; web: 1.1.1–1.1.4 (mismos ejes temáticos, distinto nivel jerárquico).
- [x] Fuente HTML p.7: siete competencias bajo 2.1; web: competencias en 1.3.
- [x] Fuente HTML p.8: glosario «3. Términos y conceptos claves»; web: 1.4.
- [ ] Resolver prevalencia de numeración comparando PDF y Word vigentes; no realizar correcciones durante la auditoría.
- [x] Páginas 5–8 sin imágenes de contenido; p.9 con cuatro GPS de Parte II.


- [x] Control de fuente QA-VIS-053: confirmar que las dos rutas del PDF consolidado son el mismo archivo (SHA idéntico); no contarlas como dos versiones.
- [ ] No validar la numeración del HTML convertido frente a PDF/Word hasta que la evidencia visual de esos renders muestre explícitamente la numeración. Mantener como observación abierta, sin cambios productivos.


## QA-VIS-054 — seguimiento complementario M1 1.2.8–1.2.10
- [x] Revisar la capa de texto de la fuente HTML p.5–9 y confirmar que 1.2.8–1.2.10 no tienen equivalentes directos ni figuras dedicadas en páginas fuente 5–8; p.9 inicia Parte II.
- [x] Confirmar en el HTML web que 1.2.8/1.2.9 son texto/listas y 1.2.10 es tabla de tres columnas con aviso contextual.
- [ ] En navegador real, probar el scroll horizontal interno de 1.2.10 a 320/360/390/430/768/1024/1440 px y verificar foco/teclado; QA-VIS-033 sigue abierto.
- [ ] Resolver por validación técnica la clasificación del aviso Add-a-Fuse (QA-VIS-024) y aplicar en fase autorizada la clasificación roja ya registrada para el aviso de ubicación (QA-VIS-044).
- **Nota:** esta ampliación fue inspección estática dirigida; no equivale a una nueva captura ni a una prueba interactiva.


## Estado de auditoría visual por módulo — 2026-12-07
- [x] M1: auditoría visual comparativa cerrada y hallazgos consolidados en QA-VIS-055.
- [ ] M2: continuar comparación visual de secciones, recursos y posición renderizada; QA-VIS-056 es un avance parcial, no cierre.
- **Separación de estados:** las incidencias M1 y las verificaciones Beta pendientes permanecen en sus listas individuales. No bloquean el cierre de la auditoría visual M1 ni el inicio de M2. No se ejecutaron correcciones ni pruebas de procedimientos eléctricos.


## M2 — QA-VIS-057, figuras de periféricos
- [x] Inspeccionar visualmente las fuentes manual055–057 y manual084–090.
- [x] Comparar con el inventario de imágenes del HTML M2: los cuatro recursos de botón de pánico están presentes, con diferencia de orden en los tres primeros.
- [x] Registrar ausencia de referencias gráficas para antena externa, micrófono, parlante, buzzer y sensores de temperatura/nivel de combustible.
- [x] Obtener y revisar capturas renderizadas M2 en móvil y escritorio; verificar posición, escala, flujo de texto y responsive (QA-VIS-070).
- **Nota:** auditoría observacional; no insertar ni reordenar imágenes durante esta etapa.


## M2 — QA-VIS-058, refinamiento de recursos GV300/GV58
- [x] Confirmar que las vistas de etiquetas GV300W/GV300LAU están presentes en dos recursos web independientes; retirar la sospecha provisional de omisión.
- [x] Identificar que los recursos de arnés GV300/GV58 corresponden a figuras de la fuente de ensamble de arnés (p.40), aunque se ubican en el bloque de modelos de M2.
- [x] Registrar el recurso GV58 con portafusible 5A como diferencia de contexto/procedencia pendiente junto a la precaución fuente de ausencia de fusible aéreo.
- [ ] Obtener captura renderizada M2 para confirmar posición, escala y responsive.


## M2 — QA-VIS-059, jerarquía y tablas de pines
- [x] Comparar la estructura de la fuente p.9 con los acordeones 2.1/2.2 y las listas de capacidades web.
- [x] Verificar que los pines 1–16 GV300 están enumerados en el HTML web; registrar el cambio de tablas fuente a listas/diagramas.
- [x] Registrar la conversión de tablas fuente GV300/GV58/GV75W a listas y recursos gráficos web.
- [ ] Revisar en captura Chromium M2 la legibilidad, proporción, espaciado y adaptación responsive de listas/diagramas.


## M2 — QA-VIS-060, cotejo detallado de periféricos
- [x] Inspeccionar visualmente manual084–manual090: antena, micrófono, pinout MICP/AGND, ubicaciones, parlante, conexión, buzzer y sensores.
- [x] Comparar asignación fuente del micrófono (rojo→pin 1 MICP; dorado→pin 2 AGND) con texto M2 y registrar su ausencia.
- [x] Comparar detalles de antena, preparación/alimentación del parlante y requisito del módulo de temperatura.
- [x] Rastrear CAN/BCM añadido en sensor de combustible; la búsqueda no encontró esas expresiones en el pasaje fuente de sensores. Referencias separadas de CAN y BCM existen en otros contextos.
- [x] Registrar figuras y triángulos amarillos visibles en las páginas fuente que no están referenciados en los bloques 2.3.2–2.3.6.
- [x] Revisar presentación y responsive en capturas Chromium M2 a 390, 768 y 1366 px (QA-VIS-070).


## M2 — QA-VIS-061/062, botón de pánico y modelos/pines
- [x] Comparar sección de botón de pánico con fuente pp.55–57; registrar condensaciones y adición de referencia naranja no expresada en esa sección.
- [x] Verificar diferencia GV300 pin 10: fuente morado/línea blanca; web morado/línea negra.
- [x] Verificar omisión en GV300 pin 6 de chasis/borne negativo de batería.
- [x] Comparar precaución GV58: versiones sin conector, ausencia de fusible aéreo y secuencia de conexión negativa.
- [x] Comparar procedimiento de conector GV75W; documentar discrepancia entre empalme directo indicado por fuente y desaconsejado por web, pendiente de validación.
- [ ] Validar con responsable técnico/ficha OEM las discrepancias que afectan instrucciones de conexión; esta validación pertenece a la fase técnica posterior y no bloquea el registro de auditoría.


## M2 — QA-VIS-063, marcadores de precaución
- [x] Comparar triángulos amarillos de páginas fuente 12–13 con el recurso y la regla CSS de M2.
- [x] Registrar tamaño CSS fijo 34×34 y diferencia de composición del aviso.
- [x] Comprobar visualmente escala, alineación y adaptación móvil/escritorio en capturas Chromium (QA-VIS-070).


## M2 — QA-VIS-064, configuración de instalación estándar
- [x] Buscar las indicaciones del bloque en todo el HTML fuente convertido; no se localizaron coincidencias.
- [x] Contrastar el bloque con las extracciones DOCX de las siete partes; QA-VIS-069 delimita la coincidencia parcial de Parte IV, párrafo 155.


## M2 — QA-VIS-065, micrófono y parlante
- [x] Comparar asignación de micrófono (rojo→MICP pin 1; dorado→AGND pin 2) y registrar que M2 no la conserva como referencia específica.
- [x] Comparar preparación/aislamiento de uniones, ubicación discreta y condiciones de confidencialidad del micrófono.
- [x] Contrastar el texto de autorización del servicio con la norma editorial: titular del contrato/persona contratante indicada; no ampliar por iniciativa propia a terceros ni añadir requisitos legales.
- [x] Confirmar las cuatro asignaciones del parlante (rojo/positivo, negro/GND, blanco/pin 9, azul/pin 10) y los criterios de ubicación.
- [x] Revisar posición y presentación en Chromium; la ausencia de figuras fuente en M2 se confirma en QA-VIS-070 y permanece registrada en QA-VIS-057/060.


## M2 — QA-VIS-066, figuras de parlante, buzzer y sensores
- [x] Inspeccionar PNG fuente p.14–15 e identificar ilustración de ubicación del parlante y fotografías de buzzer, conjunto de temperatura y sensor de nivel.
- [x] Inspeccionar HTML de M2 2.3.4–2.3.6; no se encontraron referencias de imagen dentro de los bloques.
- [x] Restituir las figuras originales en su contexto y verificar proporción/ubicación responsive; 14 figuras en seis galerías y QA M2 PASS en ocho viewports (C05/C06).


## M2 — QA-VIS-067, buzzer y sensores
- [x] Comparar conductores y referencia de salida del buzzer con fuente p.15.
- [x] Confirmar módulo adicional/configuración del sensor de temperatura; fuente no define pinout en este apartado.
- [x] Confirmar compatibilidad descrita para sensores de combustible (GV300W/GV310LAU), baja frecuencia y variabilidad de instalación.
- [x] Validar visualmente bloques y figuras en 390, 768 y 1366 px; figuras fuente ausentes permanecen registradas (QA-VIS-070).


## M2 — QA-VIS-068, figuras de identificación de modelos
- [x] Comparar página fuente 9 con recursos web de modelos; registrar inversión del orden CalAmp/GMT100.
- [x] Confirmar correspondencia de GV300W, GV310LAU, GV58LAU y GV75W de fuente p.10 con recursos web.
- [x] Revisar tamaño, alineación y responsive de las figuras en capturas Chromium móvil/escritorio (QA-VIS-070).


## M2 — QA-VIS-069, verificación DOCX del bloque de configuración estándar
- [x] Revisar las extracciones textuales de las siete partes DOCX originales.
- [x] Confirmar ausencia de las instrucciones generales de medir antes de cortar, corte diagonal de conductores no utilizados y longitud de reserva.
- [x] Delimitar coincidencia parcial de Parte IV, párrafo 155, al cable del botón de pánico.
- [x] Comparación visual renderizada móvil/escritorio completada con fuente HTML/PDF y web M2; Word Parte I páginas 10–15 también renderizadas (QA-VIS-070).


## M2 — QA-VIS-070, inspección visual renderizada completa
- [x] Renderizar fuente HTML/PDF índices 9–13, 55–57 y 84–90; verificar 918×1188 px y carga de imágenes de fondo.
- [x] Renderizar Word Parte I páginas 10–15 correspondientes a párrafos 199–285; salida 1102×1426 px.
- [x] Capturar manual web M2 a 390×844, 768×1024 y 1366×900 con cuatro acordeones expandidos.
- [x] Verificar 21 imágenes cargadas, cero rotas, cero alt ausentes, cero overflow y cero errores JS/consola.
- [x] Comparar modelos, pines, botón de pánico y periféricos; actualizar trazabilidad sin duplicar QA-VIS-057/059/061/066/068.
- [x] Registrar solapamiento del botón sticky «Contenido» con encabezado 2.3.6 en móvil/tablet.
- [x] Corregir el solapamiento sticky del encabezado 2.3.6 mediante MAN-CORR-C08; Chromium PASS con gap 31–32 px en 320/360/390/430/768/850.
- [ ] Revisar diferencias visuales restantes registradas, fuera del alcance de C08.


## M3 — QA-VIS-071, evidencia visual renderizada
- [x] Renderizar fuente HTML/PDF pp.20–35 (16 páginas) y Word Parte II, párrafos 155–259 (páginas Word 6–15).
- [x] Capturar manual web M3 en 360, 390, 768 y 1366 px, con acordeón principal expandido.
- [x] Verificar 38 imágenes cargadas, cero rotas, cero alt ausentes, tres alt vacíos decorativos, cero overflow y cero errores JS/consola.
- [x] Revisar sección de baterías: las dos fotografías reales están en imagen compuesta; cerrar QA-VIS-013 y mantener diferencia de orden QA-VIS-042.
- [x] Registrar solapamiento sticky y tarjetas estrechas en móvil (QA-VIS-071).
- [ ] Resolver técnicamente secuencia Smart Key/voltaje con responsable/fabricante (QA-VIS-011/012).
- [ ] Verificar si las imágenes de ráchet, llaves métricas, palanca y relé pertenecen a M3 o a M4/M5.
- [ ] Corregir responsive y orden editorial en una fase autorizada posterior.


## M3 — cierre de evidencia visual QA-VIS-072
- [x] Fuente HTML/PDF pp.20–35 y Word Parte II párrs.155–259 renderizados.
- [x] Manual web M3 capturado a 360, 390, 768 y 1366 px; 38 imágenes cargadas, 0 rotas, 0 alt ausentes, 3 alt vacíos decorativos, 0 overflow y 0 errores.
- [x] Verificar que las fotos de baterías sí están presentes en la imagen compuesta; cerrar QA-VIS-013.
- [x] Verificar cobertura cruzada de herramientas y cable coaxial/fibra óptica en M5.
- [x] Registrar la posible ausencia del relé general 12/24 V y mantener QA-VIS-011/012/042 abiertos según corresponda.
- [ ] Resolver diferencias de secuencia, Smart Key, voltaje y orden de figuras en fase autorizada.

## M4 — preparación de auditoría visual
- [ ] Renderizar HTML/PDF páginas fuente 10–12, 35–50 y 84–90; confirmar páginas exactas y correspondencia.
- [ ] Renderizar Word Parte III párrs.194–236 y Parte IV párrs.21–138.
- [ ] Capturar manual web M4 a 360, 390, 768 y 1366 px.
- [ ] Comparar arnés, calibres, puntos de conexión, empalmes, encintado, terminales y periféricos.
- [ ] Revalidar QA-VIS-014–016; revisar imágenes, responsive y pruebas.


## M4 — cierre de evidencia visual QA-VIS-073
- [x] Renderizar HTML/PDF índices 10–12, 35–50 y 84–90 (26 páginas) y Word Parte III párrs.194–236 / Parte IV párrs.21–138 (14 páginas).
- [x] Capturar M4 web en 360, 390, 768 y 1366 px, con cinco acordeones expandidos.
- [x] Verificar 24 imágenes cargadas, cero rotas, cero alt ausentes, cuatro alt vacíos decorativos, cero overflow y cero errores JS/consola.
- [x] Revalidar QA-VIS-014–016: contradicción soldadura/micrófono, sección 4.5 sin imágenes ni pinouts/ubicaciones y «Norma Técnica» Western Union sin referencia.
- [x] Registrar solapamiento sticky y mantener relé general 12/24 V como posible brecha de medio.
- [ ] Corregir hallazgos en una fase autorizada y con validación técnica.

## M5 — preparación de auditoría visual
- [ ] Renderizar fuente HTML/PDF pp.14–20 y Word Parte II párrs.1–151.
- [ ] Capturar manual web M5 a 360, 390, 768 y 1366 px.
- [ ] Revalidar QA-VIS-016/017/018: medidas de herramientas, método de voltaje y duplicación coaxial/fibra óptica/desmontaje.
- [ ] Comparar todas las herramientas, imágenes y medidas con la fuente; revisar ubicación canónica de contenido compartido con M4/M6.


## M5 — cierre de evidencia visual QA-VIS-074
- [x] Renderizar HTML/PDF pp.14–20 y Word Parte II párrs.1–151.
- [x] Capturar M5 web en 360, 390, 768 y 1366 px, con cuatro acordeones expandidos.
- [x] Verificar 33 imágenes cargadas, cero rotas, cero alt ausentes, cinco alt vacíos decorativos, cero overflow y cero errores JS/consola.
- [x] Registrar medidas de herramientas y referencia Ford Escape no respaldadas por fuente (QA-VIS-016).
- [x] Confirmar que la guía de brillo del probador coincide con la fuente p.15 y contradice M3 (QA-VIS-017).
- [x] Revalidar QA-VIS-018: contenidos M4/M5/M6 complementarios, no duplicados sustantivos.
- [ ] Resolver medidas añadidas y discrepancia de voltaje en fase autorizada.

## M6 — preparación de auditoría visual
- [ ] Renderizar HTML/PDF pp.100–108 y Word Parte VII párrs.555–721.
- [ ] Capturar manual web M6 a 360, 390, 768 y 1366 px.
- [ ] Revalidar QA-VIS-019/020/021: método de localización por botón de pánico, figura, umbral de un mes, condiciones REC y contenido adicional.
- [ ] Comparar desmontaje, restauración de circuitos, pruebas, documentación y reactivación.


## M6 — cierre de evidencia visual QA-VIS-075
- [x] Renderizar HTML/PDF pp.100–108 y Word Parte VII párrs.555–721.
- [x] Capturar web a 360/390/768/1366 px con siete acordeones expandidos.
- [x] Verificar 2 imágenes, 0 rotas, 0 alt ausentes, 1 alt vacío decorativo, 0 overflow y 0 errores.
- [x] Confirmar omisión del método/figura del botón de pánico y del umbral de un mes/condición REC (QA-VIS-019/020).
- [x] Cerrar QA-VIS-021: el procedimiento de desmontaje/almacenamiento tiene respaldo en PDF pp.25–28.
- [ ] Corregir QA-VIS-019/020 en fase autorizada.

## M7 — preparación
- [ ] Renderizar páginas fuente de relés, señales, corte de ignición, bomba, BCM y motocicletas.
- [ ] Renderizar Word Parte III/IV/V/VI en rangos técnicos.
- [ ] Capturar web M7 a 360/390/768/1366 px y revisar imágenes/videos.


## M7 — cierre de evidencia visual QA-VIS-076
- [x] Renderizar 33 páginas HTML/PDF y 39 páginas Word de Partes III/IV/V/VI.
- [x] Capturar M7 web a 360/390/768/1366 px con cinco acordeones expandidos.
- [x] Verificar 53 imágenes, cero rotas, cero alt ausentes, un alt vacío decorativo, cero overflow y cero errores.
- [x] Registrar seis iframes (cuatro IDs únicos); capturas negras con enlaces alternativos, reproducción pendiente de verificación real.
- [x] Confirmar imágenes de relé general 12/24 V en M7 y cerrar la brecha heredada QA-VIS-072.
- [ ] Corregir solapamiento sticky y espacios verticales excesivos de galerías.

## M8 — preparación
- [ ] Renderizar páginas fuente 109–115 como contexto y capturar M8 web en cuatro viewports.
- [ ] Verificar trazabilidad de los procedimientos de diagnóstico, reclamos y revisión técnica.
- [ ] Contrastar referencias cruzadas con M4, M5, M6 y M7.


## M8 — cierre de evidencia visual QA-VIS-077
- [x] Renderizar PDF/HTML índices109–115 y capturar web a 360/390/768/1366 px.
- [x] Verificar cuatro acordeones, tres tablas, tres iconos decorativos, cero imágenes rotas, cero alt ausentes, cero overflow y cero errores.
- [x] Confirmar que la tabla principal tiene scroll horizontal con aviso visible en móvil.
- [x] Cotejar el capítulo X «Revisión por falla» y verificar límites de triage.
- [ ] Corregir el solapamiento sticky en móvil/tablet.

## M9 — QA-VIS-078 (cerrado)
- [x] Renderizar fuente PDF/HTML contextual y Word Parte VI/Parte VII.
- [x] Renderizar web M9 en cuatro viewports y expandir los cinco acordeones.
- [x] Confirmar 9.2 incompleto y sin desarrollo en Word consultado.
- [x] Verificar lista de modelos, desinstalación y reactivación.
- [x] Registrar omisión parcial del método del botón de pánico y solapamiento complementario M6/M9.

## M10 — QA-VIS-079 (cerrado)
- [x] Renderizar índices PDF/HTML contextuales 66–73 y 94–98.
- [x] Renderizar M10 web a 360/390/768/1366 px y expandir cinco acordeones.
- [x] Confirmar ausencia de imágenes y cero errores/overflow.
- [x] Registrar falta de fuente directa para fabricantes, glosario y control documental.

## M11 — QA-VIS-080 (cerrado)
- [x] Renderizar GPS Tracker ST.pdf y GPS Tracker ST.docx.
- [x] Renderizar M11 en 360/390/768/1366 px y expandir tres acordeones.
- [x] Verificar pinout, independencia, imágenes, orden de trabajo y pruebas con monitoreo.
- [x] Registrar diagrama incompleto en la etiqueta del pin 87a, secuencia literal \\n y superposición sticky.

## M12 — preparación
- [ ] Renderizar Dashcam_JC371_Manual_v2.pdf y .docx.
- [ ] Comparar 19 acordeones, 29 imágenes, diagramas, cableado, instalación y pruebas.
- [ ] Renderizar M12 en cuatro viewports con todos los acordeones expandidos.

## M12 — resultados de auditoría visual automatizada QA-VIS-088 (2026-12-07)
- [x] Renderizar Dashcam_JC371_Manual_v2.pdf (15 páginas) y .docx (16 páginas convertidas).
- [x] Comparar las 19 secciones/acordeones, las 29 referencias de imagen (28 archivos WebP únicos), tablas, diagramas, cableado, instalación y pruebas frente a las fuentes.
- [x] Renderizar M12 en 360/390/768/1366 px con los 19 acordeones expandidos.
- [x] Confirmar carga de las 29 referencias, cero imágenes rotas, cero alt ausentes/vacíos y cero overflow horizontal.
- [ ] Verificar ampliación manual de imágenes, navegación con teclado y axe; no se consideran ejecutadas por el render visual.
- [ ] Confirmar ubicación y montaje en entorno real autorizado; no se declara validada por esta auditoría.
- **Hallazgos:** QA-VIS-081–087 en la auditoría única. La aceptación Beta física sigue pendiente y no bloquea el cierre de la auditoría observacional.
- **Evidencia:** run 47946450268, artifact 16116716375 (SHA-256 8cf1462c565f5428f786b152caf6ab5869191cb1670870ce635a00a93c400f46).

## M12 — reejecución de QA tras corregir el nombre de capturas (2026-12-07)
- [x] Corregir el prefijo de archivos de evidencia para identificar M12 y no M11.
- [x] Reejecutar workflow: run 47948110709, job 147078795375, SUCCESS.
- [x] Confirmar cuatro capturas web M12 y cero fallos detectados.
- **Artefacto:** 16116703377, `qa-visual-render-m12-dashcam-2`, SHA-256 43b9ffb68e5672e690fac6a5cd4d4a3918e83d4f2b1931bae10734bcad12e2b1.
- La ampliación manual de imágenes, teclado/axe y aceptación en dispositivo físico continúan pendientes.

## M12 — ubicación de montaje pendiente de decisión técnica (2026-12-07)
- [ ] No validar ni marcar como aceptada una ubicación final mientras persista la contradicción fuente QA-VIS-090.
- [ ] Obtener decisión técnica/OEM sobre parte inferior central frente a parte superior central detrás del retrovisor.
- [ ] Después de resolverla, verificar instalación real, visibilidad de cámaras y ausencia de obstrucción del retrovisor/cámara 2 en el vehículo autorizado.


## M2 — MAN-CORR-C06, verificación focalizada posterior a la corrección textual
- [x] Cotejar el pie de la figura de temperatura con Parte VII DOCX ¶118–120: el requisito es «requiere un módulo adicional».
- [x] Corregir la leyenda para que no contradiga el párrafo de 2.3.6.
- [ ] Ejecutar job Chromium focalizado en 320/360/390/430/768/850/1024/1440 px; comprobar cuatro acordeones, seis galerías, 14 figuras, carga/alt, overflow, consistencia del pie y errores JS/consola.
- **Evidencia:** workflow QA visual del commit que incorpora `scripts/qa/m2-peripherals.cjs`; resultado pendiente al crear este registro.
- **Alcance:** el QA visual global previo terminó FAIL con 99 incidencias en 149 ejecuciones y no permite atribuirlas a M2 desde el log resumido. El job focalizado aporta aislamiento; no reemplaza la revisión visual ni declara PASS antes de su ejecución.

## M2 — MAN-CORR-C07, trazabilidad de configuración estándar
- [x] Revisar las siete partes DOCX y el HTML fuente convertido.
- [x] Delimitar coincidencias parciales: Parte IV ¶155 (solo botón de pánico), Parte I ¶318 (aislar conductores no utilizados), Parte III ¶213/220 (dimensionar longitud suficiente/adicional para el recorrido y conexiones definidas).
- [x] Registrar las tres instrucciones sin respaldo directo en `Auditoria_MAN-CORR-C07.md`.
- [x] Conservar el bloque sin cambios; no se recibió aprobación técnica.
- [ ] Obtener fuente técnica o aprobación escrita antes de modificar las instrucciones.


## M2 — cierre MAN-CORR-C06 (2026-12-08)
- [x] Corregir pie de figura de temperatura para coincidir con el requisito de módulo adicional (Parte VII ¶118–120).
- [x] QA Chromium focalizado 320/360/390/430/768/850/1024/1440: 8/8 PASS, 0 incidencias.
- [x] Cuatro acordeones expandidos; seis galerías; 14 figuras; 14 imágenes cargadas y con alt; cero overflow; cero errores JS/consola.
- [x] HTML5 run 47980716720 SUCCESS; navegación/teclado 230/230 PASS.
- [x] axe M2 0 violaciones en 390/1366; revisión manual de nodos incomplete color-contrast: 5.47:1 y 14.82:1.
- **Evidencia:** run 47980716636, artifact 16132575942.

## M2 — MAN-CORR-C08, offset del encabezado 2.3.6
- [x] Confirmar causa: el encabezado 2.3.6 no tenía ID y no recibía el scroll-margin-top móvil aplicado a objetivos identificados.
- [x] Añadir ID único y offset específico de 4.5rem dentro del breakpoint ≤850 px.
- [ ] Verificar con Chromium que el gap entre encabezado y botón sticky sea ≥8 px en seis anchos móviles/tablet.
- **Respaldo CSS previo:** blob 377129f57d2c64446cc270e485e0dae5cb69dfd4.
- **Respaldo HTML previo:** blob 6b6ba36df8fa01ee4ec57d58b8f8d9c665364c98.


## M2 — MAN-CORR-C08, verificación geométrica del encabezado 2.3.6
- [x] QA Chromium PASS en 8/8 viewports; cero incidencias.
- [x] Gap del encabezado frente al botón sticky: 31–32 px en 320/360/390/430/768/850 px.
- [x] Control móvil oculto en 1024/1440 px.
- **Evidencia:** run 47981590596, artifact 16132737052.

## M1–M12 — MAN-CORR-C09, auditoría del offset sticky común
- [x] Identificar encabezados sin ID en M3/M4/M7/M8/M9/M11 y contrastar con hallazgos Beta QA-VIS-071/073/076/077/078/080.
- [x] Confirmar causa CSS común: scroll-margin-top no alcanza h2/h3/h4 sin ID.
- [ ] Extender el offset responsive a todos los encabezados h2/h3/h4 dentro de main.
- [ ] Verificar geometría Chromium de todos los encabezados afectados en 390/768 px; conservar C08 M2 PASS.


## M1–M12 — MAN-CORR-C09, implementación del offset sticky común
- [x] Extender scroll-margin-top de 4.5rem a h2/h3/h4 dentro de main en el breakpoint móvil/tablet.
- [x] Conservar el ID de M2 y retirar la regla CSS específica redundante.
- [x] Añadir prueba Chromium que recorre encabezados de M3/M4/M7/M8/M9/M11 a 390/768 px.
- [ ] Obtener resultado Chromium; todos los encabezados deben mantener gap ≥8 px frente al botón sticky.


## MAN-CORR-C09 — resultado parcial y repetición de QA
- [x] Recorrer 284 encabezados de M3/M4/M7/M8/M9/M11 en 390/768 px; todos con gap mínimo 31 px.
- [x] Identificar dos avisos `compute-pressure` procedentes de reproductores YouTube en M7, ajenos a la página principal.
- [x] Ajustar el reporte para conservarlos como avisos externos documentados; los demás errores siguen siendo bloqueantes.
- [ ] Repetir Chromium y confirmar PASS sin incidencias de la página principal.


## M11 — MAN-CORR-C10, ST-907
- [x] Comparar pinout web con la capa de texto de GPS Tracker ST.pdf p.1 y extracción DOCX.
- [x] Complementar alt y pie de figura para identificar pin 87a como cable azul; la fuente no especifica su uso en ese punto.
- [x] Corregir la secuencia literal `\n` entre el párrafo y la figura.
- [ ] Confirmar con ficha OEM/responsable técnico si pin 87a debe permanecer sin uso; no modificar esa instrucción sin aprobación.
- [ ] Ejecutar QA Chromium M11 y HTML5 posterior al cambio.


## MAN-CORR-C09 — ampliación de prueba de títulos principales
- [x] Detectar h1 M11 superpuesto: botón sticky top 8/bottom 56 px, h1 top 16/bottom 72 px.
- [x] Incluir h1 de header y main en el offset responsive de 4.5rem.
- [x] Ampliar prueba a M1–M12 y encabezados h1/h2/h3/h4 en 390/768 px.
- [x] Hacer que QA visual M11 falle ante focus.overlap=true y activar workflow ante cambios CSS.
- [ ] Ejecutar QA ampliado; todos los títulos deben quedar ≥8 px debajo del botón.


## MAN-CORR-C09 — cierre de offset sticky h1–h4 (2026-12-08)
- [x] QA Chromium M1–M12 en 390/768 px: 24 páginas, 448 encabezados, 0 incidencias, 0 avisos externos.
- [x] Gap mínimo 31 px en todos los encabezados h1/h2/h3/h4 frente al botón sticky.
- [x] Render M11: focus.overlap=false en 360/390/768/1366; tres imágenes cargadas, cero rotas/alt ausentes, cero overflow y errores.
- [x] HTML5 PASS; CSS conformance PASS; navegación 230/230 PASS; QA M2 focalizado PASS.
- **Evidencia sticky:** artifact 16133677196. **Evidencia M11:** artifact 16134895107.

## MAN-CORR-C10 — cierre descriptivo/HTML ST-907
- [x] Alt y figcaption identifican pin 87a como cable azul conforme a GPS Tracker ST.pdf p.1.
- [x] Literal `\n` eliminado.
- [x] QA M11 4/4 viewports PASS; tres imágenes cargadas, cero rotas, cero alt ausentes, cero overflow, cero errores JS/consola.
- [x] QA sticky verifica fila 87a Azul y ausencia del literal.
- [ ] BLK-006: confirmar técnicamente si pin87a debe permanecer sin uso. No cambiar la advertencia hasta aprobación.


## M12 — MAN-CORR-C11, correcciones estructurales y visuales
- [x] Reubicar encabezados 01–06 junto a sus secciones y colocar tabla de parámetros bajo 03 / Información de operación.
- [x] Diferenciar patrones LED rojo, verde, azul y blanco según PDF p.3.
- [x] Retirar duplicación de marcadores en pasos 1–3; conservar numeración de fotografías.
- [x] Agrupar fotos de pasos 1 y 3 en pares horizontales en tablet/escritorio y verticales en móvil.
- [x] Eliminar captura celular duplicada y texto OCR; reagrupar equipo + captura con marco y alt/captions; limitar captura a 340 px.
- [x] Reubicar encabezado 4.7 después de 4.6.
- [ ] Ejecutar QA Chromium 390/768/1366 y revisar capturas.


## MAN-CORR-C11 — diagnóstico de primera ejecución
- [x] Orden de secciones/tabla, secuencia 4.6/4.7, duplicados, pares, figura celular, límite 340 px, imágenes/alt y overflow PASS en 390/768/1366.
- [x] Identificar error del selector QA: aria-label en el div contenedor, no en table; corregido el selector sin modificar contenido.
- [ ] Repetir Chromium y confirmar tabla LED Rojo/Verde/Azul/Blanco.


## MAN-CORR-C11 — legibilidad de tabla LED móvil
- [x] Detectar compresión de las cuatro columnas en captura móvil.
- [x] Añadir ancho mínimo de 760 px al table dentro de contenedor desplazable.
- [ ] Confirmar scroll interno en 390/768 px y ancho legible en escritorio; sin overflow del documento.
# Lista de pruebas Beta — Manual Técnico GPS

**Propósito:** validar el manual desplegado en su entorno real. Esta lista es seguimiento posterior al despliegue y no bloquea la implementación, Code Review ni QA automatizado en Chromium.

## Antes de iniciar
- [ ] Confirmar URL y versión/commit desplegado.
- [ ] Registrar navegador, sistema operativo y dispositivo.
- [ ] Guardar fecha, responsable y evidencia de cada incidencia.

## Presentación y responsive
- [ ] Portada y navegación en móvil (360 y 390 px).
- [ ] MAN-UX-011: confirmar que «Manual de capacitación» queda en una línea y «Técnica» en segunda, centradas, sin recorte ni overflow a 360/390 px.
- [ ] Portada y navegación en tablet (768 px).
- [ ] MAN-UX-010/011: confirmar las dos líneas centradas del título y la presentación compacta de la portada a 768/1366 px.
- [ ] M1–M12 en escritorio (1440 px).
- [ ] M1–M12: comprobar en 320, 360, 390, 430, 768, 850, 1024 y 1440 px; repetir orientación vertical/horizontal y zoom en dispositivos físicos.
- [ ] Comprobar que no exista desplazamiento horizontal inesperado.
- [ ] Revisar alineación de títulos, párrafos, tarjetas, tablas, avisos e imágenes.
- [ ] Confirmar que diagramas, formularios e infografías se puedan leer y ampliar cuando corresponda.
- [ ] Confirmar que no haya imágenes rotas, recortes ni superposiciones.
- [ ] M11: abrir el manual desplegado en un navegador real y confirmar que la figura local del arnés ST-907 cargan en móvil y escritorio; comprobar zoom, proporción y ausencia de overflow horizontal.

## Navegación y operación
- [ ] Abrir cada módulo desde la portada.
- [ ] Probar índice, enlaces internos, enlaces profundos y retorno al inicio.
- [ ] Abrir/cerrar acordeones en móvil y escritorio.
- [ ] Verificar botones, enlaces y estados activos.
- [ ] Recorrer controles con teclado y comprobar foco visible.
- [ ] Revisar que el contenido no quede oculto tras el panel móvil.

## Contenido y medios
- [ ] M7: confirmar que los cuatro videos externos (Sleep Mode, bomba de combustible — método tradicional y tipo ignición, y motocicletas) cargan y reproducen el contenido esperado; registrar pantallas negras, errores o restricciones de acceso.
- [ ] Confirmar que cada imagen corresponde al paso o explicación junto a la que aparece.
- [ ] M2 §Serie GV300: confirmar que las vistas «IMAGEN 1» y «IMAGEN 2» aparecen antes de «IMAGEN 3» y que las figuras se leen completas.
- [ ] M11: confirmar que no hay visor PDF, iframe, embed, object ni enlace al PDF fuente en la interfaz.
- [ ] Revisar que los avisos críticos e importantes estén presentes y sean legibles.
- [ ] Comprobar títulos, numeración, tablas y pies de figura.
- [ ] Registrar cualquier discrepancia con módulo, sección y captura.

## Registro de resultados
- [ ] Clasificar cada hallazgo como bloqueante, importante o menor.
- [ ] Adjuntar captura y pasos para reproducir.
- [ ] No ejecutar procedimientos eléctricos del manual como parte de la prueba visual.
- [ ] Registrar resultados y crear tareas correctivas independientes.

**Criterio:** la ausencia de ejecución Beta no detiene el desarrollo. Las correcciones de seguridad que requieran fuente OEM/aprobación técnica conservan su propio estado y no bloquean tareas independientes.


## Accesibilidad manual post-despliegue
- [ ] M3: comprobar con lector de pantalla el orden de lectura de los datos de recepción, la advertencia ante discrepancias y las indicaciones Neutral/P; verificar foco y lectura de encabezados.
- [ ] M8 y M10: recorrer las tablas con teclado y lector de pantalla; comprobar asociación de encabezados, lectura de celdas y desplazamiento horizontal sin pérdida de foco.
- [ ] M7: revisar manualmente los reproductores externos que axe marca como incomplete y confirmar carga/reproducción de los cuatro videos.


## M11 — referencia visual ST-907 sin visor PDF
- [x] Confirmar estáticamente que la figura local del arnés existe en el repositorio y que M11 la referencia con alt y figcaption descriptivos; la tabla de pines también está presente.
- [x] Confirmar estáticamente que M11 no contiene visor PDF, iframe ni enlace al PDF fuente (no sustituye la prueba visual desplegada).
- [ ] Confirmar en navegador real que la figura aparece en móvil y escritorio.
- [ ] Ampliar la figura y comprobar legibilidad de las referencias, proporción y ausencia de recorte.
- [ ] Revisar la tabla de pines y registrar navegador, dispositivo, resolución, fecha y evidencia..


## M12 — Dashcam JC371
- [ ] Revisar texto, tablas e imágenes frente al DOCX y PDF fuente.
- [ ] Verificar carga y ampliación de imágenes en 360/390/768/1366 px.
- [ ] Verificar navegación, teclado, axe y ausencia de visor PDF.
- [ ] Validar ubicación de montaje antes de presentarla como definitiva.


## M12 — Dashcam JC371
- [ ] Comparar las 18 secciones HTML con el DOCX y el PDF de 15 páginas.
- [ ] Revisar las 29 figuras y sus 28 imágenes WebP únicas en el contexto correcto.
- [ ] Verificar carga y ampliación de imágenes en 360/390/768/1366 px.
- [ ] Verificar navegación, teclado, axe y ausencia de visor/enlace PDF.
- [ ] Confirmar que la ubicación controvertida no se presenta como definitiva.


## MAN-SOURCE-EXTRACT-SEPARATION-001 — extracción PDF/Word
- [ ] Confirmar que ninguna página PDF completa se publique como imagen.
- [ ] Comprobar extracción textual de PDF nativo y PDF escaneado mediante OCR.
- [ ] Comprobar que diagramas, iconos y señalizaciones se extraen como figuras independientes y conservan su texto integrado.
- [ ] Verificar orden de párrafos, tablas e imágenes en DOCX frente al documento original.
- [ ] Confirmar que cada imagen aparece junto a su explicación y que no existen notas de procedencia/editoriales en el contenido visible.
- [ ] Revisar carga, proporción, nitidez y ampliación a 360/390/768/1366 px.


## Resultados automatizados — MAN-SOURCE-EXTRACT-SEPARATION-001 (2026-12-03)

| Verificación | Resultado |
|---|---|
| Extracción PDF/Word y self-test | PASS |
| Cero páginas completas en artefactos | PASS |
| Orden DOCX párrafo/tabla/imagen | PASS |
| Responsive, 71 ejecuciones | PASS, 0 fallos |
| Overflow horizontal | 0 |
| Imágenes rotas | 0 |
| Imágenes sin alt | 0 |
| Navegación y teclado | PASS |
| Axe-core WCAG | Job SUCCESS; 1 violación moderada landmark-unique en M12, corrección en curso |
| Revisión manual en dispositivos físicos | Pendiente; no simulada |

M11 ST-907: dos imágenes WebP canónicas, sin duplicados; capturas revisadas a 390 y 1366 px. M12 JC371: 29 referencias y 28 WebP únicos; diagramas con rótulos conservados y capturas revisadas a 390 y 1366 px.


## M5 — herramientas, lote 2D
- [ ] Confirmar que la indicación del cúter orienta la hoja en dirección opuesta al cuerpo y al cableado interno.
- [ ] Verificar lectura y presentación de la sección en móvil y escritorio.

- [ ] M5: verificar que las precauciones de la remachadora describen las fallas por crimpeado incorrecto y la protección frente a humedad, vibración y corrosión.

- [ ] M2: comprobar en la versión física del GV300 la numeración, colores y funciones de los pines 4, 5, 7, 12, 15 y 16 contra la etiqueta/ficha de la revisión instalada.
- [ ] M2: confirmar que la nota aclara que las entradas/salidas programables no se conectan sin validar su configuración y que los cables no utilizados quedan aislados.

- [ ] M12: comprobar con lector de pantalla que las regiones de identificación, estados LED, accesorios y especificaciones se distinguen por sus nombres accesibles.


## Resultados automatizados — extracción y QA (2026-12-04, commit b92c3dd)
| Verificación | Resultado |
|---|---|
| Extracción PDF/DOCX, mapa e integradores M3/M5/M7/M11/M12/M4 | PASS — run 47254852055 |
| Auditoría de paridad Word→HTML | PASS — run 47254852055 |
| Navegación y teclado M1–M12 | PASS — run 47254852071 |
| Responsive Chromium | PASS — run 47254852071 |
| Axe-core WCAG M1–M12 | Job SUCCESS — run 47254852071; revisar informe y resultados incomplete, no equivale a cero hallazgos |
| Beta en dispositivos físicos y lector de pantalla | Pendiente; no simulada |

Artefactos publicados: fuentes-extraidas, fuentes-texto-trazabilidad, qa-visual-manual-137, qa-navigation-manual-137 y qa-accessibility-manual-137.


## M5 — coherencia de herramientas de desmontaje
- [ ] Confirmar en móvil y escritorio que la indicación de desarmadores reserva la herramienta plana a tapas/puntos de fijación compatibles y recomienda herramientas plásticas para clips de presión.


## QA automatizada — autoavance de acordeones (2026-12-05)
- Commit validado: 4c8484958c338dd66a895e7657965647e4232a17.
- HTML5 run 47485788240: SUCCESS; 154 mensajes informativos, 0 errores; node --check de JS PASS; CSS tinycss2 0 errores.
- Chromium run 47485788227: navegación/teclado 213/213 PASS; responsive 136/136 PASS, 0 incidencias; axe 26 escaneos, 0 violaciones y 0 críticas/serias, REVIEW por incomplete.
- Casos añadidos: no apertura al clic, autoavance al final, no cascada, scroll ascendente, cierre manual, hash directo, conservación de foco/hash y PageDown.
- Las pruebas físicas en vehículos, lectores de pantalla reales y validación en dispositivos GPS quedan como pruebas Beta manuales; no se marcan como realizadas por CI.


## M4 — verificación final y evidencias por servicio
- [ ] §4.4.2: comprobar que la indicación de verificar los LED remite a la documentación del modelo y la configuración del servicio; no presenta colores ni secuencias universales.
- [ ] §4.4.6: confirmar que la solicitud de pruebas y el envío de evidencias se describen mediante canales internos autorizados y destinatarios correspondientes.
- [ ] §4.4.7: comprobar que la lista Tracklink se distingue de la lista ControlCar y que ambas remiten al formulario vigente.
- [ ] Confirmar que el manual no publica IMEI/SIM reales, formularios completados, fotos de vehículos ni ubicaciones precisas del GPS o del botón de pánico.
- [ ] Verificar que las evidencias operativas reales se conservan únicamente en el sistema interno aprobado con acceso restringido. No usar datos reales ni fotografías sensibles en la prueba pública.


## QA automatizada — portada y secuencias visuales (2026-12-05, commit `3db59fae5f5de79bc38a9d251189adcbfa6272da`)
| Verificación | Resultado |
|---|---|
| HTML5 | SUCCESS — run 47526513685 |
| CSS | SUCCESS — run 47526513718 |
| Navegación/teclado | PASS — 230/230, run 47526513791 |
| Responsive Chromium | PASS — 136/136, 0 incidencias, run 47526513791 |
| axe-core | 28 escaneos, 0 violaciones y 0 hallazgos críticos/serios; REVIEW por comprobaciones incomplete |
| GitHub Pages build/deploy | SUCCESS — run 47526513015 |

Capturas finales: artifact `qa-navigation-manual-207.zip`, ID `15935029682` (`index-360.png`, `index-768.png`, `index-1366.png`). La inspección física en dispositivos reales y lector de pantalla sigue pendiente; CI no se considera sustituto de Beta.


## QA automatizada — matriz responsive de ocho anchos (2026-12-05, commit `da77eec631fd5f0bf815149af7db545bbef58a6f`)
| Verificación | Resultado |
|---|---|
| Responsive Chromium M1–M12 y M5 | PASS — 149 ejecuciones, 0 incidencias; run 47527518399 |
| Navegación/teclado | PASS — 230/230; run 47527518399 |
| axe-core | 28 escaneos, 0 violaciones/0 críticas-serias; REVIEW por incomplete |

La prueba física, orientación horizontal/vertical, zoom y lector de pantalla siguen pendientes; CI no sustituye Beta.


## Accesibilidad automatizada — transferencia de pendientes (2026-12-05)
- axe-core run `47541808858`: 28 escaneos, 0 violaciones, 0 críticas/serias; estado REVIEW.
- Revisión pendiente `color-contrast`: M10, M12, M2, M8 y prototipo editorial; 36 nodos agregados en anchos 390/1366. Las celdas/leyendas productivas de M2/M8/M10/M12 ya cuentan con medición runtime independiente (mínimo 13.57:1 en tablas y 14.82:1 en leyendas; sin centros cubiertos). El prototipo editorial queda pendiente de revisión visual manual.
- Revisión pendiente `frame-tested`: M7, 8 nodos en 390/1366; revisar reproductor externo cross-origin, nombre accesible, controles y carga. axe no puede inspeccionar su DOM interno.
- Mantener pendientes las pruebas con lector de pantalla real (M3, M7, M8 y M10) y dispositivos físicos. No marcar ejecutadas por resultados de CI.


## Seguimiento de accesibilidad — cierre de ejecución CI (2026-12-05)
| Verificación | Resultado |
|---|---|
| axe-core | SUCCESS — 28 escaneos, 0 violaciones, 0 críticas/serias; REVIEW por incomplete, run 47541808858 |
| Navegación y teclado | SUCCESS, job 145741521361 |
| Responsive Chromium | SUCCESS, job 145741521405 |
| GitHub Pages build/deploy | SUCCESS, run 47542200843 |
| Lector de pantalla real M3/M7/M8/M10 | Pendiente; no ejecutado por CI |
| Reproductor externo M7 (nombre accesible, controles y carga) | Pendiente de revisión manual; iframe cross-origin |
| Prototipo editorial: revisión visual de contraste | Pendiente de revisión manual |
| Pruebas físicas, orientación, zoom y uso real | Pendiente; no simuladas |

El resultado automatizado no equivale a conformidad WCAG global ni sustituye la aceptación Beta manual.


## M11 — reconciliación de prueba Beta ST-907 (2026-12-05)
- [ ] Verificar en navegador real que la figura local del arnés ST-907 carga correctamente, conserva proporción y permite leer las referencias en móvil y escritorio.
- [ ] Comprobar la continuidad visual del contenido M11, la tabla de pines y el pie/alternativo de la figura.
- [x] Auditoría estática: confirmar que M11 ya no contiene visor PDF/iframe; commit histórico de retirada `4063dceb7fcea7e2af7fe5077b604acb8c37a153`.
- Nota: se elimina de esta lista la comprobación de renderizado de dos PDF embebidos porque esos visores ya no existen en el HTML vigente. La comprobación real de figura/dispositivo sigue pendiente y no se marca como ejecutada por CI.


## Parte VII — reconciliación Beta posterior a lotes 21–24
- [ ] M4 §4.4.1: verificar comunicación, GNSS y cada periférico instalado, registrando correcto/con incidencia/no aplicable.
- [ ] M4 §§4.4.2–4.4.4: comprobar tendido del arnés, fijación, ausencia de tensión/rozamiento, conectores y reinstalación de paneles/mecanismos.
- [ ] M9 §§9.4–9.5: revisar navegación y lectura de desinstalación/reactivación; no utilizar datos reales IMEI/SIM ni fotografías sensibles en evidencia pública.
- [ ] M8 §8.4.5: confirmar que la advertencia de autodescarga no se interpreta como autorización para desconectar una batería instalada sin procedimiento OEM.


## M4 — criterio de aceptación de instalación en norma
- [ ] Confirmar que M4 §4.4.8 reúne seguridad, electricidad, arnés, componentes, integridad física, pruebas, documentación y limpieza.
- [ ] Verificar que una prueba obligatoria pendiente, falla sin corregir o documentación incompleta impide declarar la instalación aprobada.
- [ ] Comprobar en navegador real que el nuevo apartado 4.4.8 aparece en el acordeón correcto y mantiene lectura en móvil/escritorio.


## M8 — diagnóstico de no-arranque posterior a bloqueo
- [ ] Confirmar que el flujo indica detener nuevas pruebas y mantener el vehículo detenido en lugar seguro.
- [ ] Verificar que la identificación de fusible/relé remite al manual y diagrama OEM, sin asignaciones universales.
- [ ] Confirmar que solo se permite fusible del mismo tipo/amperaje y que no se sugieren puentes ni inversión de terminales.
- [ ] Comprobar que el caso se escala cuando la falla persiste o no se identifica el circuito.


## PDF — revisión de cobertura 63–115
- [ ] M7 §7.5: revisar en navegador la sección de localización de bomba/ignición y sus ejemplos específicos.
- [ ] M9 §9.1/9.3: verificar restricciones de vehículos y motocross 2T; confirmar que GPS Móvil aparece como alternativa cuando corresponde.
- [ ] M4 §§4.4.1–4.4.8: ejecutar checklist de pruebas, Monitoreo, tendido, paneles y aceptación en un vehículo de prueba autorizado.
- [ ] M8 §§8.2–8.4: revisar los flujos de no ubicación, no-arranque, movimiento falso, botón de pánico y batería.
- [ ] Medios: confirmar procedencia y variante de image15–17/image31; no incorporar imágenes con marca de agua ni diagramas genéricos de pinout.


## M1 — precisión GNSS y glosario (2026-12-05)
- [x] Revisión estática: M1 distingue GNSS/constelaciones, trilateración y comunicación móvil GSM/LTE.
- [x] Revisión estática: A-GPS se presenta como asistencia y no como sustituto de las señales satelitales.
- [ ] Revisar la legibilidad y el desplazamiento de las siete nuevas entradas del glosario en móvil y escritorio.
- [x] Revisión estática: IMEI e ICCID se definen como identificadores y su uso/registro se limita a canales o sistemas corporativos autorizados.
- Nota: los checks marcados corresponden al contenido HTML; la presentación y el desplazamiento siguen pendientes de Beta real.

## M2 — capacidades y conectores GV58LAU/GV75W (2026-12-05)
- [x] Revisión estática: las cuatro áreas funcionales se describen como capacidades posibles dependientes del modelo, accesorios, configuración y servicio.
- [x] Revisión estática: ante holgura, daño o falso contacto del GV75W, se indica suspender la instalación y solicitar un conector/arnés compatible; se prohíben empalmes directos como solución general.
- [x] Revisión estática: GV58LAU remite a la etiqueta/ficha técnica de la revisión instalada y descarta una secuencia universal basada solo en color.
- [ ] Verificar presentación responsive de los nuevos párrafos y listas en M2.


## M5 — multímetro digital y medición de corriente (2026-12-05)
- [x] Revisión estática: resistencia/continuidad se realizan solo con circuito desenergizado y aislado según el procedimiento del fabricante.
- [x] Revisión estática: la corriente se mide en serie; se prohíbe conectar el amperímetro en paralelo con la batería.
- [x] Revisión estática: se explican borne de corriente, límite del instrumento, fusible interno, rango inicial y exclusión de corrientes elevadas de arranque.
- [x] Revisión estática: al terminar, se indica desenergizar, retirar el instrumento y devolver la punta roja al borne de voltaje/resistencia.
- [ ] Verificar el procedimiento en práctica supervisada con un multímetro real; no se simula la prueba.


## M7 — medios originales de bomba e ignición
- [x] Integrar image15 (Ford Territory 2025, RY02), image16 (Ford Territory 2025, F29 10 A) e image31 (Honda Africa Twin 2022, FUEL PUMP 10 A) desde los medios originales, sin recreación.
- [x] Revisión estática de HTML: las tres figuras tienen texto alternativo, pie descriptivo y carga diferida; los pies conservan modelo/año y los valores fuente.
- [x] Confirmar estáticamente que image17 no se publica como figura y que su correspondencia exacta sigue pendiente.
- [x] Confirmar que el texto limita números, amperajes y ubicación a los modelos/años documentados y remite a verificación OEM.
- [ ] En navegador real, comprobar carga, proporción, legibilidad, recorte, pies y responsive en móvil/escritorio.


## M7 — lectura guiada de las referencias OEM (2026-12-05)
- [ ] En navegador, comprobar que las dos figuras Ford aparecen inmediatamente después del ejemplo Ford y que los cuatro pasos de lectura se entienden en móvil/escritorio.
- [ ] Confirmar que la figura Honda aparece junto a la referencia EFI y que el texto limita FUEL PUMP 10 A a Africa Twin 2022.
- [ ] Verificar carga, proporción, legibilidad y texto alternativo de las tres imágenes WebP.
- [x] Revisión estática: image17 no se presenta como figura y no se sugieren pruebas de corte, puentes ni pinouts universales.


## Reconciliación estática M7 — 2026-12-05
- Se marcan como verificadas únicamente las condiciones observables en el repositorio: rutas y figuras, alt, pies, carga diferida, límites de modelo/año y ausencia de publicación de image17.
- Las comprobaciones de carga real, proporción renderizada, legibilidad, recorte y responsive en navegador/dispositivos siguen sin marcar y requieren aceptación Beta real.


## Reconciliación estática M11 — 2026-12-05
- La figura `imagen st907_referencia_arnes2.png` está presente (blob `e8e377577aaefe415655c080b823f43d1dadead9`) y su HTML contiene alt y pie. La sección conserva la tabla de pines; no hay referencias PDF ni iframe.
- La verificación de carga en navegador, zoom, legibilidad, proporción y responsive continúa pendiente de Beta manual.


## Reconciliación estática M1/M2/M5 — 2026-12-05
- Se comprobaron los criterios textuales de GNSS/glosario, conectores GV58LAU/GV75W y uso seguro del multímetro directamente en los HTML vigentes.
- Las comprobaciones de lectura, desplazamiento, responsive y práctica con multímetro real permanecen abiertas. No se declara aceptación Beta visual ni práctica.


## M3 — aseguramiento del área de trabajo (revisión estática 2026-12-05)
- [x] Confirmar en HTML que M3 §3.1.3 contiene preparación/delimitación del área y condiciones de acceso despejado.
- [x] Confirmar que aparecen cinco verificaciones previas y la figura local `m3_aseguramiento_area_trabajo.webp` con texto alternativo.
- [ ] Cotejar los cinco criterios y la secuencia contra el documento DOCX fuente; la presencia en HTML no demuestra paridad completa.
- [ ] Validar la comprensión y aplicación de los criterios en un área de trabajo real, además de la presentación visual en móvil/escritorio.
- Nota: las marcas [x] corresponden exclusivamente a inspección estática del HTML, no a aceptación Beta práctica.


## M2 — unidades descontinuadas (2026-12-05)
- [x] Revisión estática: la definición contempla tanto el retiro de suministro para nuevas instalaciones como la obsolescencia de tecnología de comunicación, con 2G/apagón tecnológico como ejemplo contextual.
- [x] Revisión estática: se conserva el flujo de reemplazo por modelo vigente y reporte a Central de Monitoreo y a un superior ante fallas de comunicación, reinicios o daño físico.
- [ ] Confirmar en revisión editorial que el ejemplo de redes 2G se interpreta como caso contextual y no como regla universal de compatibilidad.
- Nota: las marcas [x] reflejan el texto del HTML y su comparación con la fuente; no constituyen prueba de operación de equipos ni aceptación Beta visual.


## M2 — guía de conexión rápida GV300 (2026-12-05)
- [x] Revisión estática: el texto indica comparar el arnés con la infografía lateral de la unidad antes de energizar.
- [x] Revisión estática: la comprobación queda condicionada a etiqueta y ficha técnica de la variante/revisión exactas; los conductores no utilizados deben aislarse individualmente.
- [ ] En una instalación de prueba autorizada, confirmar que el técnico identifica el arnés y consulta la documentación OEM de la unidad real antes de energizar; no usar pinouts genéricos.
- Nota: las marcas [x] reflejan presencia y alcance del texto HTML, no validación eléctrica de conexiones.


## M3 — aproximación inicial con el cliente (2026-12-05)
- [x] Revisión estática: M3 §3.1.4 contempla atención en taller y domicilio, saludo cordial, presentación del técnico y solicitud de llaves/control.
- [x] Revisión estática: se solicita documentación vehicular para confirmar los datos antes de continuar con la inspección.
- [ ] Comparar la infografía fuente de Parte II con la figura web y confirmar que no se omite ningún paso visual.
- [ ] Validar la secuencia en una recepción real supervisada y revisar su lectura en móvil/escritorio.
- Nota: las marcas [x] confirman solo presencia del texto HTML, no ejecución de recepción real.


## M3 — procedimiento de encendido y registro de testigos (2026-12-05)
- [x] Revisión estática: el procedimiento diferencia llave mecánica y Smart Key.
- [x] Revisión estática: para Smart Key, la activación de ignición/arranque remite a instrucciones OEM y evita fijar una secuencia universal de pulsaciones.
- [x] Revisión estática: se indica registrar en la hoja de trabajo los testigos que permanezcan encendidos después del arranque.
- [ ] Validar la secuencia con modelos de vehículo de prueba autorizados y confirmar que el procedimiento OEM se sigue correctamente.
- Nota: las marcas [x] verifican texto HTML; no representan arranque real ni aceptación Beta de vehículo.


## M3 — voltaje y verificación del sistema de baterías (2026-12-05)
- [x] Revisión estática: el contenido distingue sistemas de 12/24 V y explica configuraciones de baterías en serie/paralelo.
- [x] Revisión estática: la tensión se confirma con instrumento/documentación; no se recomienda inferirla por el brillo de un probador de línea.
- [x] Revisión estática: se incorpora la regla de no desconectar la batería durante la instalación y se limita el ejemplo Honda; no se indica conducir el vehículo para apagar testigos.
- [ ] Validar el flujo con un vehículo de prueba y responsable autorizado, sin desconectar batería ni ejecutar procedimientos no autorizados.
- Nota: las marcas [x] confirman contenido HTML; la práctica de campo permanece pendiente.


## M4 — higiene y limpieza durante/después de instalación (2026-12-05)
- [x] Revisión estática: el apartado 4.4.5 incluye protección de superficies, guantes cuando corresponda, orden de herramientas y retiro inmediato de residuos.
- [x] Revisión estática: incluye limpieza final, revisión de tablero/puertas/asientos/alfombras/consola, retiro de adhesivos ajenos a la instalación y checklist de entrega.
- [ ] Verificar en una instalación supervisada que el vehículo se entrega limpio, sin herramientas/residuos y con superficies en condición equivalente a la inicial.
- Nota: las marcas [x] confirman presencia del contenido en HTML, no una inspección física de vehículo.


## M5 — identificación de coaxial, fibra óptica y conductores comunes (2026-12-05)
- [x] Revisión estática: el contenido diferencia estructura y características de cables coaxiales, fibra óptica y conductores eléctricos comunes.
- [x] Revisión estática: se advierte sobre cables de sensores trenzados, circuitos SRS/airbag y líneas sensibles; no se recomienda cortar ni probar conductores desconocidos.
- [ ] Verificar la legibilidad de la figura comparativa en móvil/escritorio y validar el reconocimiento de conductores con práctica supervisada, sin intervenir líneas sensibles.
- Nota: las marcas [x] confirman presencia de contenido y advertencias en HTML, no una prueba práctica.


## M6 — desmontaje de paneles y almacenamiento de piezas (2026-12-05)
- [x] Revisión estática: se indican herramientas plásticas, localización de tornillos/retenciones ocultas y aplicación gradual de fuerza.
- [x] Revisión estática: se indica apagar el vehículo antes de desconectar periféricos, revisar seguros/orientación y no tirar de cables.
- [x] Revisión estática: se contempla proteger superficies, fotografiar conectores cuando sea necesario, ordenar piezas y reportar daños accidentales al superior.
- [ ] Validar el procedimiento en vehículo de prueba autorizado, incluyendo clips/fijaciones específicos del modelo y almacenamiento de piezas.
- Nota: no se recomienda aplicar lubricantes en clips sin validación de compatibilidad; las marcas [x] son verificaciones del HTML, no práctica de desmontaje.


## M3 — aseguramiento del área de trabajo / figura fuente image16 (2026-12-05)
- [ ] Confirmar que el workflow publica el artifact selectivo `parte-ii-image16-selectiva`.
- [ ] Verificar SHA-256 `61bbbe5d18d6e31b8d20f9fed98c3b05b566862716d0fbc34e9e651282433cad` y tamaño 1,751,641 bytes del PNG extraído.
- [ ] Comparar visualmente la figura fuente con `m3_aseguramiento_area_trabajo.webp`; registrar diferencias de contenido, no solo de formato/compresión.
- [ ] Confirmar que los cinco criterios textuales de M3 reflejan la figura sin omisiones ni añadidos.
- Nota: no se declara equivalencia visual hasta inspeccionar ambos recursos reales.


### M3 — aseguramiento del área de trabajo / figura fuente image16 (2026-12-05)
- [x] Extraer selectivamente el PNG fuente mediante workflow CI y verificar SHA-256/tamaño.
- [x] Comparar visualmente el PNG original con el WebP publicado: cinco bloques, textos, iconos, fotografías, marca y orden coincidentes; sin omisiones/añadidos detectados.
- [ ] Validar la comprensión y aplicación de los criterios en un área de trabajo real.
- [ ] Revisar presentación responsive en navegador/dispositivos móvil y escritorio.
- Nota: la comparación de archivos no equivale a aceptación práctica ni Beta responsive.


### M7 — fotografía de fusilera image17 Parte V
- [ ] Ejecutar extracción selectiva y verificar SHA-256/tamaño de image17.png.
- [ ] Revisar visualmente caja, etiquetas y elementos identificables frente al contexto fuente Ford Territory 2025.
- [ ] Confirmar si la variante fotografiada coincide con tabla image15 y esquema image16; si no es demostrable, mantener excluida.
- [ ] Si se aprueba su integración en una tarea separada, revisar presentación responsive en móvil/escritorio.
- Nota: no inferir compatibilidad ni publicar una correspondencia OEM que la imagen no demuestre.


### M7 — fotografía de fusilera image17 Parte V
- [x] Extraer selectivamente image17 y verificar SHA-256/tamaño.
- [x] Revisar la fotografía: caja de fusibles/relés y flecha naranja visibles.
- [x] Evaluar correspondencia con image15/image16: no se identifica de forma legible modelo, variante o referencia de caja; no queda demostrada la correspondencia exacta.
- [x] Decisión Beta/documental: mantener la imagen excluida; no publicar por inferencia.
- [ ] Reconsiderar únicamente si se obtiene evidencia OEM que identifique la variante y confirme la correspondencia.


### M3 §3.1.5 — cotejo de figura fuente Parte II V.4
- [x] Extraer image17 de Parte II y verificar SHA-256/tamaño (run `47562891291`, artifact `15951076975`).
- [x] Comparar PNG original con WebP M3: título, objetivo, ilustración, ocho componentes, pertenencias y registro fotográfico coincidentes.
- [x] Separar la lectura OCR adyacente de los pasos de encendido; no pertenecen a la imagen V.4.
- [x] Decisión: conservar el recurso actual; sin cambios productivos.
- [ ] Revisar presentación responsive y comprensión en Beta real.
- Nota: cotejo de archivo completado; no equivale a aceptación práctica/dispositivo.


### M3 §3.1.6.1 — figura de confirmación de identidad del vehículo
- [ ] Extraer image15.png de Parte II y verificar SHA-256/tamaño.
- [ ] Comparar visualmente con m3_identificacion_vehiculo.webp: campos, textos, iconos, orden y datos de ejemplo.
- [ ] Confirmar que la figura no incorpora ni omite requisitos de identificación frente a la fuente.
- [ ] Registrar decisión y mantener datos de ejemplo sin tratarlos como datos reales.


### M3 §3.1.6.1 — identidad del vehículo (revisión fuente)
- [x] Ejecutar extracción selectiva y verificar tamaño/SHA-256 (run `47563230602`, artifact `15950883092`).
- [x] Confirmar los seis campos de la fuente: marca, modelo, color, año, placa y VIN.
- [x] Confirmar que M3 documenta comparación con orden/documentos y detención/registro/reporte de discrepancias antes de intervenir.
- [ ] Recuperar WebP destino y comparar visualmente textos, iconos, orden y datos de ejemplo.
- [ ] Revisar presentación responsive en Beta real.
- Nota: la cobertura semántica no sustituye cotejo visual ni aceptación práctica.


## Reconciliación pendiente — Parte II V.5 / M3 §3.1.6 (2026-12-05)
- Fuente: Parte II DOCX §§V.5, párrafos 239–245; siete figuras image18–image24 (WMF/PNG/JPEG/EMF).
- Destino: M3 §3.1.6, procedimiento de encendido.
- Extracción selectiva instrumentada con validación individual de tamaño/SHA-256; CI y cotejo pendientes.
- Criterio: respetar diferencias de sistemas de arranque, mantener Smart Key sujeto al fabricante y revisar procedencia/atribución antes de publicar medios.


### M3 §3.1.6 — procedimiento de encendido (Parte II V.5)
- [ ] Ejecutar extracción selectiva de image18–image24 y verificar tamaño/SHA-256 de cada original.
- [ ] Inspeccionar las cinco figuras del párrafo 239 y las dos del párrafo 245; convertir copias WMF/EMF solo para visualización.
- [ ] Comparar secuencia de llave mecánica, Smart Key, pedales y registro de testigos con M3.
- [ ] Revisar procedencia, marcas de agua y atribución de recursos.
- [ ] Confirmar que M3 no fija pulsaciones Smart Key ni aplica embrague a todos los vehículos.
- [ ] Revisar responsive y legibilidad en Beta real.


### M2 — GV58LAU / rango de alimentación (MAN-WORD-MIGRATION-002-GV58LAU-VOLTAGE-001)
- [x] Confirmar tabla fuente de Parte I y lista existente en M2.
- [x] Incorporar rango 8–32 V en el conductor rojo, con alcance limitado al bloque GV58LAU y verificación de etiqueta/ficha técnica.
- [x] Revisar diff: una frase añadida, sin cambios adyacentes.
- [ ] Revisar presentación visual en escritorio/móvil.
- [ ] Confirmar el rango contra la ficha técnica/etiqueta de la revisión exacta de la unidad; no declarar validación OEM hasta disponer de esa evidencia.


### M3 — Parte II V.6–V.8 / testigos y funciones eléctricas
- [x] Confirmar cobertura textual de testigos del tablero y registro de los que persisten tras el arranque.
- [x] Confirmar instrucción de revisar, comunicar y registrar anomalías eléctricas.
- [x] Confirmar revisión de funciones disponibles y figuras relacionadas en M3.
- [x] Identificar duplicados de medios por SHA-256 para evitar repetición.
- [ ] Comparar visualmente image25/image26/image27–image30 con los recursos publicados en M3.
- [ ] Revisar legibilidad y composición responsive en móvil/escritorio.



### M3 §3.1.6 — V.5 / revisión estática del procedimiento de encendido
- [x] Inspeccionar el bloque M3 de preparación, freno de estacionamiento, transmisión, llave mecánica, Smart Key y registro de testigos persistentes.
- [x] Confirmar que M3 no fija pulsaciones Smart Key universales ni exige embrague en todos los vehículos.
- [x] Registrar la discrepancia de la presentación derivada sin trasladarla al procedimiento normativo.
- [ ] Extraer y verificar image18–image24 desde el DOCX original.
- [ ] Comparar los siete medios originales con los recursos publicados en M3 y revisar procedencia/atribución.
- [ ] Revisar responsive en móvil y escritorio.
- Nota: la revisión estática no equivale a cotejo visual primario ni a prueba práctica.


### M3 — Parte II V.6–V.8 / inspección visual secundaria
- [x] Inspeccionar las diapositivas 9–10 de la presentación derivada como referencia secundaria.
- [x] Confirmar cobertura temática general de testigos y grupos de funciones con texto/alt de M3.
- [ ] Cotejar image25/image26/image27–image30 del DOCX original contra assets M3.
- [ ] Resolver cualquier diferencia de agrupación solo con la fuente DOCX primaria.
- [ ] Revisar legibilidad y composición responsive en móvil/escritorio.
- Nota: no declarar equivalencia exacta por comparación con la presentación derivada.



### M3 §3.1.6.1 — identidad del vehículo / revisión secundaria
- [x] Inspeccionar la diapositiva 4 de la presentación derivada y confirmar los seis campos de identificación.
- [x] Confirmar cobertura textual en M3: marca, modelo, color, año, placa y VIN.
- [x] Confirmar regla de detener, registrar y reportar discrepancias antes de intervenir.
- [ ] Recuperar image15.png del DOCX original y validar tamaño/SHA-256.
- [ ] Comparar el PNG original con `m3_identificacion_vehiculo.webp`: textos, iconos, orden, composición y datos ilustrativos.
- [ ] Revisar responsive móvil/escritorio.
- Nota: la presentación derivada solo aporta referencia secundaria; no prueba paridad del original.



### M3 §3.1.6.1 — identidad del vehículo / cotejo primario
- [x] Recuperar artifact selectivo `15950883092` y verificar PNG original.
- [x] Confirmar tamaño, dimensiones y SHA-256.
- [x] Comparar visualmente image15 con `m3_identificacion_vehiculo.webp`: seis campos, textos, iconos, ilustración, marca, regla y distribución coincidentes.
- [x] Confirmar que los datos de ejemplo permanecen ilustrativos.
- [x] Decisión: conservar recurso M3; sin cambios productivos.
- [ ] Revisar responsive en móvil/escritorio y comprensión en Beta real.
- Nota: el cotejo de archivo no sustituye la aceptación práctica ni responsive.



### M3 — Parte II V.6–V.8 / contraste de assets secundarios
- [x] Visualizar `m1_inspeccion_de_vehiculo_12.png` y contrastar con lámina de tablero/mandos de presentación derivada.
- [x] Visualizar `m1_inspeccion_de_vehiculo_14.png` y `m1_inspeccion_de_vehiculo_15.png`; coinciden con los grupos de funciones de la diapositiva 10.
- [ ] Inspeccionar `m3_testigos_tablero_compacto.webp`; la descarga base64 recibida quedó truncada.
- [ ] Cotejar los originales DOCX image25–image30 con los recursos M3.
- [ ] Revisar responsive móvil/escritorio.
- Nota: revisión secundaria no sustituye cotejo primario.



### M3 §3.1.6 — V.5 / contraste visual secundario de assets
- [x] Visualizar los siete recursos actuales usados en el procedimiento de encendido.
- [x] Confirmar correspondencia temática con freno de estacionamiento, P/neutral, llave, testigos, pedal y Start/Stop.
- [x] Mantener Smart Key conforme al fabricante, sin adoptar pulsaciones fijas de la presentación derivada.
- [ ] Extraer image18–image24 del DOCX primario y verificar tamaño/SHA-256.
- [ ] Comparar cada original con su asset M3 y revisar procedencia/marcas de agua.
- [ ] Revisar responsive móvil/escritorio.
- Nota: la inspección secundaria no demuestra paridad primaria.



### M3 — recurso de testigos del tablero / incidencia de imagen
- [x] Comprobar referencia HTML a `m3_testigos_tablero_compacto.webp`.
- [x] Verificar tamaño reportado por GitHub (5,817 bytes) y cabecera RIFF/WebP (9,044 bytes declarados).
- [x] Confirmar que el decodificador no puede abrir el archivo.
- [ ] Recuperar image25.png original y verificar SHA-256/tamaño.
- [ ] Reconstruir WebP desde la fuente primaria y verificar que se decodifique.
- [ ] Comparar contenido y revisar presentación responsive.
- Nota: no usar imágenes de la presentación derivada como sustituto de la fuente original.



### M2 — GV58LAU / revisión visual de etiqueta
- [x] Inspeccionar la imagen M2 del equipo y registrar que el rótulo visible identifica rojo como VIN.
- [x] Confirmar que la etiqueta visual no contiene un rango numérico 8–32 V.
- [x] Mantener el rango únicamente en el bloque textual GV58LAU y sujeto a la revisión exacta.
- [ ] Confirmar 8–32 V con ficha técnica oficial/etiqueta de la unidad física correspondiente.
- [ ] Resolver la discrepancia documental «GV50Lau»/«GV58LAU» con evidencia OEM/editorial.
- [ ] Revisar el bloque en móvil/escritorio.
- Nota: la imagen respalda identificación de conductores, no la especificación de voltaje.


### M3 — MAN-IMG-ASSET-TESTIGOS-001 / recuperación secundaria local
- [x] Extraer xref125 de `Modulo 1.pdf`, página física 8 / impresa 28.
- [x] Verificar visualmente los siete símbolos y rótulos.
- [x] Generar WebP 889×377 (20,056 B); SHA-256 `ab7603ac32f8837ac490716fc2358f88b9e1599c8d410ceae2dcca35eb2b4fc2`.
- [x] Comprobar decodificación y coincidencia del tamaño RIFF con bytes reales.
- [x] Confirmar que M3 HTML mantiene referencia y texto alternativo correctos.
- [ ] Publicar el nuevo WebP en la rama de trabajo; el binario productivo sigue dañado.
- [ ] Recuperar DOCX image25 y cotejar; prevalece la fuente primaria.
- [ ] Revisar responsive móvil/escritorio y lectura en Beta.
- Nota: recuperación local secundaria; no equivale a paridad primaria ni a aceptación Beta.


### M3 — MAN-IMG-ASSET-TESTIGOS-001 / fuente primaria DOCX
- [x] Recuperar artifact de medios `15933803623`.
- [x] Extraer image25 y verificar tamaño/hash/dimensiones contra inventario.
- [x] Revisar visualmente siete testigos y precaución integrada.
- [x] Generar candidato WebP desde image25; decodificación e integridad RIFF PASS.
- [x] Extraer image26–image30 y verificar hash/tamaño/dimensiones; confirmar duplicados image27=image29 e image28=image30.
- [ ] Publicar WebP primario; el asset productivo sigue truncado.
- [ ] Cotejar image26–image30 con recursos M3 y verificar que no se dupliquen figuras.
- [ ] Ejecutar Beta responsive móvil/escritorio y revisar legibilidad.


### M3 — V.5 encendido y preparación del arranque / cotejo primario DOCX
- [x] Extraer image18–image24 y validar tamaño/SHA-256 contra inventario.
- [x] Comparar visualmente las siete figuras originales con los recursos vigentes M3; correspondencia de cada paso confirmada.
- [x] Verificar que WMF/EMF se inspeccionaron mediante copias y que los originales permanecen intactos.
- [x] Confirmar que no se adopta una secuencia fija de pulsaciones Smart Key; seguir instrucciones OEM del vehículo.
- [ ] Revisar legibilidad y distribución de las figuras en navegador móvil y escritorio.
- [ ] Validar el procedimiento en vehículo de prueba autorizado y bajo supervisión.
- Nota: el cotejo visual de fuente no equivale a prueba práctica ni a aceptación Beta.


### M3 — V.6–V.8 / cotejo visual primario DOCX
- [x] Recuperar image25–image30 directamente del artifact de medios del DOCX y validar los hashes/tamaños registrados.
- [x] Comparar image25 con el candidato WebP generado desde la fuente primaria; siete indicadores y precaución preservados, decodificación/RIFF PASS.
- [x] Comparar image26 con el recurso de inspección interior ya existente en M3/M1.
- [x] Confirmar duplicados image27=image29 e image28=image30 y su correspondencia con los dos grupos ya publicados; no duplicar medios.
- [x] Cerrar cotejo visual primario de fuente; no se requieren cambios HTML por contenido faltante.
- [ ] Publicar el WebP de image25 y verificar la recuperación del recurso en GitHub.
- [ ] Ejecutar Beta responsive móvil/escritorio en navegador y dispositivo.
- Nota: cotejo visual estático completado no equivale a reparación productiva ni aceptación Beta.


### M3 — Parte III §§9–12 / inspección y comunicación
- [x] Comparar inspección interior: paneles, parabrisas/polarizado, asientos/tapizados, herramientas y llanta de repuesto.
- [x] Comparar inspección exterior: carrocería, daños, faros, retrovisores, insignias y neumáticos.
- [x] Confirmar registro de anomalías en orden de trabajo.
- [x] Confirmar comunicación de observaciones, teléfono de contacto y firma del cliente.
- [x] Confirmar condición de completar inspección e informar al cliente antes de instalar.
- [ ] Ejecutar Beta visual responsive móvil/escritorio y prueba práctica supervisada.
- Nota: paridad documental/HTML estática completada; no equivale a aceptación Beta.


### Parte III — sección VI / consideraciones pre-instalación
- [x] Confirmar cobertura de 12/24 V, serie/paralelo y capacidad Ah.
- [x] Confirmar medición de tensión con multímetro; no usar brillo de probador como estimación de voltaje.
- [x] Confirmar selección de relé por tensión operativa.
- [x] Unificar criterio de desconexión de batería bajo procedimiento OEM, sin regla automática.
- [x] Añadir precaución para identificación/manipulación de CAN, coaxial y fibra óptica.
- [x] Revisar diffs y Code Review focalizado.
- [x] Validar sintaxis HTML de fragmentos modificados con HTMLParser.
- [ ] Validación práctica OEM y Beta visual móvil/escritorio.
- Nota: PASS estático no equivale a prueba en vehículo.


### Parte III — sección VII / desmontaje y ensamble de arnés
- [x] Confirmar herramientas plásticas, liberación de clips, tornillos ocultos y fuerza gradual en M5.
- [x] Confirmar fotos de orientación de conectores, almacenamiento ordenado y reporte de daños.
- [x] Confirmar ensamble, selección de calibre por especificación, tendido y protección del arnés en M4.
- [x] Retirar consejo genérico de lubricante; exigir compatibilidad OEM para plásticos/acabados.
- [x] Revisar diff y Code Review focalizado.
- [x] HTMLParser del fragmento modificado: PASS.
- [ ] Beta de desmontaje/reensamble en vehículo y validación de producto compatible.


### M7 — MAN-ELECTRICAL-CONTENT-102-LOTE31 / coherencia de relés (2026-12-06)
- [x] Confirmar que M7 §7.1 ya no publica el puente genérico 30–85 ni la activación negativa por pin 86 como procedimiento universal.
- [x] Confirmar que el caso Mitsubishi L200 2025 y sus figuras de cableado no permanecen en el contenido visible de §7.1.
- [x] Confirmar que se conserva la descripción general de terminales y la sección independiente de motocicletas.
- [x] Confirmar que el enlace de remisión a criterios OEM en §7.5 funciona y que no hay enlaces internos rotos.
- [ ] Revisión visual móvil/escritorio en navegador desplegado.
- [ ] Validación OEM para cualquier futuro procedimiento específico y prueba práctica solo bajo autorización técnica.
- Nota: verificación estática de contenido/HTML; no se realizó conexión ni prueba eléctrica.


### M7 — MAN-SRC-007A / bloqueo de arranque y medición IGN (2026-12-06)
- [x] Confirmar que el bloqueo de arranque se describe como impedimento de un nuevo arranque, no como método para detener un vehículo en marcha.
- [x] Confirmar que la medición IGN exige punto de prueba autorizado y método no invasivo, sin perforar aislamiento.
- [ ] Validar valores ON/START y secuencia de medición contra el diagrama OEM de cada variante aplicable.
- [ ] Revisión visual móvil/escritorio del módulo desplegado.
- Nota: corrección y revisión estática del texto; no se realizó medición eléctrica ni prueba en vehículo.


## M7 — rectificación de contenido fuente e imágenes (2026-12-06)

- [x] Restituir en M7 §7.1 la configuración general del relé y el caso particular Mitsubishi L200 GL 2025 desde la fuente Parte III.
- [x] Restituir las referencias a las figuras m2_configuracion_del_relee_3.png, _4.png y _5.png; los assets existen en assets/images/.
- [ ] Cotejar y migrar las imágenes originales faltantes de identificación de relés/fusibles de bomba de combustible e ignición.
- [ ] Incorporar las figuras fuente para señales de botones, Kill Switch/señal de ahogador, bloqueo de arranque, BCM y demás tipos de corte.
- [ ] Verificar que cada imagen conserve el contexto exacto de marca, modelo, año y variante, con pie explicativo.
- [ ] Ejecutar revisión visual real de M7 en móvil y escritorio tras completar la migración.
- [ ] Validación técnica/OEM y prueba práctica supervisada: pendientes; no marcar como aprobadas por la revisión estática.


## MAN-M7-IMG-SOURCE-001 — cobertura visual pendiente
- [ ] Push Start: figuras fuente para identificación de señal y configuración positiva.
- [ ] Bomba de combustible: leyenda de fusilera, fusible/relé, acceso posterior y conductor asociado.
- [ ] Alimentación de bomba: figuras de estados y comportamiento de las variantes documentadas.
- [ ] Ignición: identificación de relé/fusible, bobina y circuito IG1.
- [ ] BCM: figuras fuente y contexto del caso.
- [ ] Bloqueo de arranque: cable mecánico, circuito START y alimentación del switch.
- [ ] Motocicletas: fusible de ignición, Kill Switch, conductores de entrada/salida y recorrido.
- [ ] Señal de ahogador/CDI y relé de interfaz.
- [ ] Bomba EFI de motocicleta y ejemplo de fusible.
- [ ] Revisar cada imagen en móvil/escritorio, con texto alternativo y pie contextual.
- [ ] Prueba Beta visual real y revisión técnica/OEM cuando aplique.

### Integración parcial verificada
- [x] Imagen de referencia del botón Start/Stop añadida a la sección Push Start.
- [x] Imagen de referencia del mando Kill Switch añadida al apartado de motocicletas.
- [x] Diagrama de relé de pulso negativo para motocicleta añadido con advertencia de no extrapolar.
- [x] Comprobación estática: 17 referencias únicas, 0 recursos faltantes, div 35/35, p 65/65, figure 6/6.
- [ ] Completar el resto de imágenes fuente y ejecutar revisión visual móvil/escritorio.


## Norma de conservación y Ford Territory 2025 — seguimiento
- [x] Añadir norma: no retirar contenido ni imágenes salvo duplicado u obsoleto demostrado; documentos originales como fuente de verdad.
- [x] Retirar del contenido visible de M7 las referencias editoriales a archivos Word/PDF y notas internas de cotejo.
- [ ] Incorporar el archivo binario original de la fotografía de fusilera Ford Territory 2025 (image17.png) en assets/images, sin recreación.
- [ ] Mostrar la fotografía junto a la tabla RY02 y el esquema F29, con pie y texto alternativo.
- [ ] Revisar la visualización de la fotografía en móvil y escritorio y corregir la imagen que se ve negra.
- [ ] Completar figuras faltantes de bomba, ignición, BCM, START, Kill Switch y CDI/ahogador.


### Ford Territory 2025 — revisión de imágenes
- [x] Detectar que el bloque negro estaba en el margen de la tabla RY02, no en la fotografía física de la fusilera.
- [x] Aplicar recorte de presentación a la tabla RY02 sin reemplazar el archivo original.
- [x] Confirmar que la fotografía física original de la fusilera se ve correctamente al inspeccionar el recurso original.
- [ ] Incorporar la fotografía física original como asset independiente.
- [ ] Comprobar RY02, F29 y fotografía física en navegador móvil y escritorio.


### M7 — cobertura textual adicional
- [x] Comparación relé frente a fusible y consideraciones de bobina 85/86 añadidas.
- [x] Variantes Push Start señal única, doble y positiva añadidas.
- [x] Ejemplo ZNA Rich 6/Rich 7 incorporado como caso específico.
- [x] Ejemplos de cable de salida GPS GV310LAU azul y GV58LAU verde aclarados como referencias del equipo, no del cableado del vehículo.
- [ ] Comprobar las figuras originales que acompañan estos procedimientos y migrarlas sin omitirlas.
- [ ] Mantener en la migración image5/image6 con marcas de agua; revisar atribución sin eliminarlas.


### M7 — BCM y bloqueo de arranque
- [x] Diferenciar intervención sobre señal de ignición BCM y alimentación positiva del módulo.
- [x] Incorporar las dos configuraciones documentadas de relé para START y positivo del switch, con advertencias de aplicación específica.
- [ ] Incorporar y revisar las figuras originales asociadas.


### M7 — procedimientos de motocicletas
- [x] Ampliar identificación de entrada y salida del Kill Switch y recorrido hacia CDI/ECU.
- [x] Añadir criterios de calibre, ruta y detención ante pruebas que puedan apagar el motor.
- [x] Ampliar señal de ahogador/CDI y uso de relé de interfaz.
- [ ] Integrar fotografías originales de mando, cableado, CDI/ahogador y recorrido del arnés.
- [ ] Revisar visualmente el procedimiento completo en móvil y escritorio.


## Requisito visual transversal — MAN-M7-IMG-LAYOUT-002 (2026-12-06)
- [ ] Comparar cada grupo de figuras del módulo con su disposición original: dimensiones relativas, proporción, orientación, alineación, orden y posición respecto al texto.
- [ ] Confirmar que imágenes originalmente separadas no estén agrupadas en galería/carrusel/fila horizontal.
- [ ] En móvil, comprobar que las imágenes se adapten proporcionalmente, permanezcan completas y no generen scroll horizontal.
- [ ] Revisar escritorio y móvil; registrar las diferencias y no marcar el bloque como aprobado sin inspección visual.


### M7 — continuidad de ejemplos BCM e ignición (2026-12-06)
- [x] Confirmar que M7 incorpora Toyota Tacoma y Buick Envision como ejemplos de casos BCM, y Ford Territory híbrido como ejemplo de terminal negativo de bobina del relé de ignición.
- [x] Confirmar que los ejemplos se presentan como casos particulares y no como asignaciones universales.
- [ ] Cotejar e integrar las figuras originales asociadas a BCM/ignición.
- [ ] Verificar dimensiones, proporciones, alineación, orden y ubicación contextual de cada figura en móvil y escritorio.
- Nota: revisión documental/estática; no equivale a validación OEM ni prueba eléctrica.


### M7 — MAN-M7-IMG-LAYOUT-002 / tabla RY02 (2026-12-06)
- [x] Confirmar que la tabla RY02 se presenta completa, sin ampliación ni recorte CSS/inline.
- [x] Confirmar que el elemento conserva un contenedor de figura independiente y texto alternativo/pie.
- [ ] Verificar visualmente dimensiones relativas, alineación y proporción en navegador móvil/escritorio.
- [ ] Confirmar incorporación de la fotografía física original image17 junto a RY02/F29; permanece pendiente mientras no esté publicado el binario.
- Nota: revisión estática de HTML; no equivale a Beta visual real.


## MAN-MIGRACION-INTEGRAL-PDF-DOCX-001 — control de cierre de migración (2026-12-06)
- [ ] Inventario y hashes de las 14 fuentes verificados contra HEAD vigente.
- [ ] Extracción de texto, tablas, listas, notas, pies y figuras verificada por fuente.
- [ ] Partes Word I–VII cotejadas íntegramente con M1–M12.
- [ ] PDF consolidado cotejado íntegramente con las partes Word y el manual.
- [ ] Dos PDF históricos comparados y clasificados con evidencia, sin exclusión por su nombre.
- [ ] GPS Tracker ST DOCX/PDF migrado a M11 con texto y recursos pertinentes sin visor PDF.
- [ ] Dashcam JC371 DOCX/PDF migrado a M12 con contenido y medios pertinentes; discrepancias preservadas.
- [ ] Matriz final de cobertura sin omisiones confirmadas sin resolver.
- **Regla de secuencia:** no iniciar la auditoría/editoría visual global hasta que los puntos de migración e integridad anteriores estén completos.
- Las verificaciones de esta lista son puertas de control; no se marcan PASS sin evidencia trazable.


### MAN-M7-IMG-SOURCE-001 — Ford Territory image17
- [ ] Confirmar publicación binaria de `ford-territory-2025-fusilera-fisica.webp` y su referencia en M7 tras el workflow.
- [x] Preparar inserción contextual después de F29, con texto alternativo y pie, sin recreación.
- [ ] Continuar la migración de figuras originales restantes de Parte V.


### MAN-M7-IMG-SOURCE-001 — publicación binaria Ford Territory image17
- [ ] Confirmar que el workflow publique `assets/images/ford-territory-2025-fusilera-fisica.webp` (no basta con que el script la genere localmente).
- [ ] Confirmar que la ruta referenciada en M7 exista en el árbol Git.


### MAN-M7-IMG-SOURCE-001 — medios selectivos Parte V
- [ ] Confirmar publicación del artefacto `parte-v-m7-media-selective`.
- [ ] Inspeccionar todos los medios fuente incluidos y reconciliar cada uno con el contexto del DOCX y M7.


### MAN-MIGRACION-INTEGRAL-PDF-DOCX-001 — publicación M12
- [ ] Confirmar que el integrador Dashcam publique M12 sin rechazo non-fast-forward.
- [ ] Revisar el contenido de M12 frente al DOCX y PDF; la generación desde DOCX por sí sola no demuestra paridad PDF.


### MAN-M7-IMG-SOURCE-001 — lote Parte V image1–13 y image18–30
- [ ] Confirmar commit de los 26 medios originales y sus hashes.
- [ ] Confirmar que M7 referencia todos los recursos y que no hay rutas inexistentes.
- [x] Preservar QR originales y sus enlaces de video; no sustituir los QR por el reproductor embebido.
- [x] Mantener image13 compuesta como recurso original junto a los iconos lock/unlock individuales.
- [ ] Tras la migración de todas las fuentes, realizar cotejo editorial y visual global contra Word/PDF.


### MAN-M7-IMG-SOURCE-001 — medios Parte V publicados
- [x] 31/31 imágenes fuente de Parte V representadas en M7 (26 nuevos recursos y cinco recursos previamente migrados).
- [x] 48 referencias de imagen y 44 nombres únicos; cero referencias faltantes en el inventario requerido.
- [x] Hashes fuente validados para los 26 archivos originales copiados; se conservan los cinco recursos previos con trazabilidad.
- [x] QR de los cuatro videos conservados como imágenes y enlaces.
- [ ] Paridad textual Parte V con DOCX/PDF.
- [ ] Auditoría visual comparativa manual móvil/escritorio, que se realizará después de la migración integral.


## MAN-MIGRACION-EXTRACT-ALL-001 — cobertura real de fuentes
- [ ] Confirmar extracción de los siete DOCX de partes I–VII.
- [ ] Confirmar extracción del PDF consolidado y los dos PDF históricos.
- [ ] Confirmar extracción DOCX/PDF de GPS Tracker ST y Dashcam JC371.
- [ ] Confirmar que el comparador registra bloques de las siete partes (sin descartar `[PARRAFO N]`) y todos los PDF/DOCX disponibles.
- [ ] Revisar páginas OCR_NO_TEXT, páginas escaneadas y medios PDF pendientes.
- [ ] Crear matriz final de cobertura antes de modo auditor/editor.


### MAN-BATTERY-CONSISTENCY-M3-M5-001
- [ ] Confirmar que M3 y M5 no recomiendan desconexión general ni la presentan como alternativa para identificar líneas.
- [ ] Confirmar que la excepción queda limitada a aislamiento requerido por procedimiento OEM específico.
- [ ] Confirmar que se conserva la advertencia Honda: el técnico no conduce el vehículo para apagar testigos.
- [ ] Revisar consistencia con M4 y `Normas_repositorio.md`.


### M2 — cierre de cobertura textual Parte I
- [x] Confirmar definición de unidades descontinuadas con obsolescencia de red (ejemplo 2G) y flujo de reemplazo/reporte.
- [x] Confirmar cotejo del arnés GV300 con infografía lateral de la unidad exacta antes de energizar.
- [ ] Comparación visual manual de estos recursos con el Word/PDF, reservada para la fase auditor/editor posterior a la migración integral.


### MAN-DASHCAM-STRUCTURE-001 / MAN-DASHCAM-PDF-P15-001
- [ ] Confirmar publicación de los encabezados 01–06 y subsecciones 1.2, 4.1 Avisos y 4.7 Pruebas de funcionamiento.
- [ ] Inspeccionar el medio único del PDF Dashcam página 15 y decidir si contiene información que deba migrarse.
- [ ] Revisar los 14 medios PDF únicos de GPS Tracker ST y Dashcam frente a sus módulos.
- [ ] No marcar la migración PDF Dashcam completa hasta documentar el recurso de página 15.


### MAN-ELECTRICAL-CONTENT-102-LOTE30 — PDF pp.109–115
- [ ] Confirmar publicación del lote de texto M8 y que M9 §9.5 mantiene la reactivación.
- [ ] Revisar referencias a terminales 30/87a y cable blanco/café-pin85: siempre condicionadas al diagrama exacto.
- [ ] Confirmar que no se recomienda desconectar batería ni puentear conductores.
- [ ] Revisar recursos gráficos PDF únicos de las páginas cuando el artefacto selectivo se publique.

### MAN-PDF-DEVICE-MEDIA-SELECTIVE-001
- [ ] Confirmar que el workflow publique el artefacto `device-pdf-unique-media` tras corregir el delimitador TSV.


### M11/M12 — medios PDF únicos de manuales de dispositivo
- [ ] Confirmar que M11 incluye la fotografía interna del ST-907 con hash fuente verificado.
- [ ] Confirmar que el diagrama de arnés y el formulario de trabajo del ST-907 están representados; no duplicar el formulario manuscrito.
- [ ] Cotejar los 38 medios PDF únicos de Dashcam con las imágenes DOCX y M12.
- [ ] Confirmar que las figuras relevantes de componentes, cableado, fusilera, instalación y cámaras adicionales están representadas.
- [ ] Confirmar que M12 genera encabezados 01–06 y subsecciones 1.2/4.1/4.7 en cada ejecución del integrador.


### M11 — imagen interna ST-907 desde PDF
- [ ] Confirmar que la imagen interna del equipo corresponde al recurso PDF original y se muestra correctamente.
- [ ] Verificar que el diagrama de arnés y el formulario siguen presentes sin visor PDF.


### M11/M12 — cierre de migración de manuales de dispositivo
- [x] Cotejar 38 medios PDF únicos Dashcam con 33 imágenes raster Word y 29 referencias HTML; 28 recursos técnicos únicos están representados en M12.
- [x] Documentar exclusión de dos logotipos y ocho recursos negros/transparentes sin información visual útil.
- [x] Confirmar texto de Consideraciones finales PDF p.15 en M12.
- [x] Incorporar fotografía interna del ST-907 desde PDF p.1 image1 con SHA-256 verificado.
- [x] Confirmar diagrama de arnés, registro R2, tabla de pines y prueba de monitoreo limitada a ubicación en M11.
- [x] Confirmar candidatos automáticos 1.2 LED en M12.
- [x] Verificar integradores y Pages build/deploy exitosos.


### MAN-PDF-MEDIA-M4-M7-001
- [ ] Confirmar artefacto selectivo PDF páginas 41–42, 67–68 y 72–73.
- [ ] Cotejar recursos con M4/M7 y las fuentes Word; registrar los que ya estén representados.
- [ ] Verificar contexto Ford Territory 2025 y Yamaha WR155 sin extrapolar configuraciones.
- [ ] Confirmar QR/video y procedencia antes de enlazar o publicar.
- [ ] Revisar estructura y referencias de imagen tras integración.


### MAN-PDF-MEDIA-M4-M7-001
- [x] Extraer y revisar 14 medios PDF únicos de páginas 41–42 y 67–73.
- [x] Identificar duplicados visuales Ford Territory y motocicleta contra assets actuales.
- [ ] Revisar renders de páginas completas para resolver cuatro imágenes extraídas en negro.
- [ ] Integrar el diagrama de localización p.41 y la fotografía de ruta p.42 si el cotejo final confirma que no están representados.
- [ ] Añadir contexto Yamaha WR155 al recurso ya integrado si corresponde al mismo ejemplo.
- [ ] Ejecutar revisión estática de referencias y registrar cierre.


### M8 — PDF consolidado p.115: diagnóstico externo
- [x] Incorporar explicación de batería descargada y medición inicial de voltaje en reposo sin desconectar batería.
- [x] Incorporar terminales flojas, corroídas, sucias o con mal contacto.
- [x] Incorporar batería dañada con pérdida de capacidad de almacenamiento/descarga rápida.
- [x] Incorporar causas mecánicas relacionadas con compresión y sincronización.
- [ ] Confirmar HTML5/Pages tras publicar el cambio.
- [ ] Validar en Beta lectura y jerarquía de los nuevos subtítulos.

### M4/M7 — cotejo de medios PDF páginas 41–73
- [ ] Revisar en móvil y escritorio las dos nuevas figuras de M4: proporción, nitidez, contexto y pies.
- [ ] Revisar la figura Yamaha WR155 y la figura Italika DM150 en M7.
- [ ] Escanear el QR Yamaha WR155 desde el manual desplegado y confirmar que abre el video esperado.
- [ ] Confirmar que las imágenes no generan desbordamiento horizontal.


### Estado de QA automatizada de base — run 47680583399
- Navegación/teclado: PASS.
- axe-core: FAIL, 4 violaciones (estructura de listas/figuras en M7 y contraste en M10/M12/M2/M8); revisar en etapa de auditor/editor.
- Responsive: FAIL, 24 incidencias en 149 ejecuciones; revisar artefacto y repetir después de la integración final M4/M7.
- [ ] Confirmar QR Yamaha corregido y escaneable desde la versión desplegada.
- [ ] Repetir QA HTML5, accesibilidad y responsive después del recorte corregido.


### Repetición del integrador M4/M7
- [ ] Confirmar que el recorte QR corregido se genera y se registra sin error.
- [ ] Confirmar publicación del artefacto historical-pdf-media con 37 recursos.
- [ ] Repetir HTML5/Pages y QA visual después del commit final.


### M7 — Ford Territory 2025: procedencia y orden de figuras
- [ ] Confirmar que el rótulo de procedencia del manual de usuario Ford Territory 2025 aparece junto a F29.
- [ ] Comparar el orden de figuras con PDF y Word; no modificarlo sin cerrar el cotejo de ambas fuentes.


### MAN-PDF-MEDIA-M4-M7-001 — inspección del artefacto selectivo
- [x] Artefacto del run `47678069602` completado y 14 recursos inspeccionados.
- [x] Figuras M4 p.41/p.42 representadas en el módulo.
- [x] Figuras M7 de advertencia, Ford Territory, Yamaha WR155 e Italika DM150 cotejadas con recursos actuales.
- [x] QR Yamaha decodificado y destino coincidente con el enlace M7.
- [ ] Resolver p.73 img003: comparar la variante de relé con los diagramas existentes y migrar si es exclusiva.
- [ ] Revisar los cuatro recursos oscuros en el render de página completa para descartar pérdida de visualización.
- [ ] Revisar orden de figuras Ford y responsive M4/M7 en la fase auditor/editor.


### MAN-HISTORICAL-PDF-MIGRATION-001 — comparación visual
- [x] Confirmar artefacto corregido con 37 imágenes únicas y revisar hoja de contacto.
- [x] Asignar mapeo preliminar por página a M2–M7.
- [ ] Cotejar uno a uno con los 221 medios Word y los assets M1–M12.
- [ ] Revisar los 10 medios no estándar WDP/WMF/EMF.
- [ ] Integrar las imágenes exclusivas vigentes o justificar cada exclusión.


### MAN-HISTORICAL-PDF-CROSSCHECK-002
- [ ] Run de extracción actualizado termina SUCCESS.
- [ ] Confirmar artefactos `docx-media-verified` (221), `docx-media-nonstandard` (10) y `manual-assets-current`.
- [ ] Comparar los 37 medios PDF históricos con DOCX y HTML actuales; documentar coincidencias exactas, equivalencias visuales y recursos exclusivos.


### MAN-PDF-MEDIA-M4-M7-003
- [ ] Integrar diagrama original PDF p.73 img003 en M7 junto a señal Shock.
- [ ] Confirmar hash SHA-256 y tamaño del PNG copiado.
- [ ] Confirmar pie conserva «No es necesario cortar ningún cable» y limita el ejemplo al circuito representado.
- [ ] Verificar que el integrador es idempotente y que no duplica la figura.


### MAN-EXTRACTION-URL-DECODE-001
- [x] Diagnosticar fallo de extracción: ruta `src` percent-encoded no se resolvió.
- [ ] Repetir extracción y confirmar publicación de `manual-assets-current`.
- [ ] Confirmar éxito completo del job y conservar artefactos de comparación.


### MAN-PDF-HISTORICAL-UNIQUE-IMAGE-001
- [ ] Integrar fotografía original del interruptor de encendido PDF histórico II p.25 img001 en M7.
- [ ] Validar tamaño (577,445 bytes) y SHA-256 `8587ad985594b45e8f40885b4b8c9841fa5fc0f2817a2e72b757683c8d031a39`.
- [ ] Añadir pie contextual: la foto no identifica por sí sola 12V+, ACC, IGN ni START; validar con diagrama y método no invasivo.
- [ ] Verificar inserción idempotente del integrador y presentación responsive.

### MAN-PDF-MEDIA-M4-M7-003
- [ ] Integrar diagrama original PDF consolidado p.73 img003 (69,768 bytes; SHA-256 `136db1811ae1fa26c4f9bd5e94303a331ed1355e7d4910b91987d35d02687681`).
- [ ] Conservar la leyenda «No es necesario cortar ningún cable» y limitarla al circuito representado.


### MAN-PDF-MEDIA-M4-M7-004
- [ ] Ejecutar integrador M4/M7 y validar tamaño/SHA de ambos recursos.
- [ ] Confirmar las dos nuevas referencias de imagen en M7 sin duplicados.
- [ ] Confirmar HTML5/Pages y ausencia de enlaces rotos.
- [ ] Revisar ambas figuras y pies en móvil/escritorio.


### MAN-PDF-MEDIA-M4-M7-004 — corrección de publicación
- [x] Diagnosticar fallo: PNG generados no estaban incluidos en `git add`.
- [ ] Repetir workflow y confirmar que M7 y los dos assets se publican en el mismo commit.
- [ ] Confirmar Pages build/deploy SUCCESS.


### MAN-PDF-MEDIA-M4-M7-004 — publicación directa
- [x] Confirmar staging correcto: commit local incluyó ambos PNG y cambios HTML.
- [ ] Repetir workflow con push directo fast-forward, sin pull/rebase sobre artefactos no rastreados.
- [ ] Confirmar commit remoto y Pages deploy.


### MAN-PDF-MEDIA-M4-M7-004 — validación de push
- [x] Identificar y retirar las dos llamadas a `git pull --rebase` que impedían publicar commits de integración.
- [ ] Repetir extracción/integración y confirmar push remoto fast-forward.

### MAN-PDF-HISTORICAL-UNIQUE-IMAGE-001 — integración
- [x] Integrador copia el PNG histórico II p.25 con tamaño/SHA validados.
- [x] Figura incluida en M7 junto al bloque 12V+/ACC/IGN/START.
- [x] Pie evita inferir señales por la imagen y exige diagrama/método no invasivo.
- [ ] Revisar presentación móvil/escritorio y lectura del pie.

### MAN-PDF-MEDIA-M4-M7-003 — integración
- [x] Integrador copia el PNG PDF p.73 con tamaño/SHA validados.
- [x] Figura incluida en el bloque de señal Shock y conserva la leyenda «No es necesario cortar ningún cable».
- [ ] Revisar legibilidad del diagrama en móvil/escritorio.


### MAN-DOCX-NONSTANDARD-MEDIA-001
- [x] Convertir y revisar visualmente los 10 medios no estándar sin alterar originales.
- [x] Registrar nueve decisiones de duplicación/no publicación.
- [ ] Confirmar si `Manual_Borrador_parte_II__hdphoto1.wdp` está referenciado en OOXML y determinar su destino.
- [ ] Ejecutar prueba final de referencias una vez resuelto el WDP pendiente.


### MAN-DOCX-NONSTANDARD-MEDIA-001 — relaciones OOXML
- [ ] Run actualizado termina SUCCESS y publica `docx-nonstandard-reference-audit`.
- [ ] Revisar estado REFERENCED/ORPHAN_NO_RELATION de `Manual Borrador_parte II.docx` hdphoto1.wdp.


### Migración de medios DOCX no estándar
- [ ] Verificar que el artefacto incluya los 11 medios que reporta la auditoría OOXML, sin omisiones.
- [ ] Confirmar conversión visual de WDP/WMF/EMF y correspondencia con el contexto original.
- [ ] Comprobar que cada recurso útil esté representado en el módulo correcto o tenga una exclusión documentada.


### MAN-HISTORICAL-PDF-CROSSCHECK-002 — verificación documental
- [x] Artefacto histórico corregido contiene 37 medios únicos.
- [x] Contrastar los 37 medios con 166 assets actuales; 36 coincidencias SHA-256 y un recurso único ya integrado en M7.
- [x] Confirmar referencias de imagen de M1–M12 y registrar las decisiones en auditoría.
- [x] Run de extracción 47693991502 SUCCESS.
- [ ] Resolver contexto OOXML de las cuatro relaciones WDP pendientes antes de cerrar el lote DOCX.
- [ ] En fase posterior, revisar visualmente orden, pies, escala y responsive de las figuras; esta prueba no reemplaza la migración.

### MAN-DOCX-NONSTANDARD-OOXML-002 — verificación de medios
- [x] Confirmar 11/11 relaciones WDP/WMF/EMF con estado REFERENCED.
- [x] Confirmar 11/11 archivos presentes en el artefacto corregido.
- [x] Confirmar duplicado binario Parte II hdphoto2 / Parte I hdphoto1 mediante SHA-256.
- [ ] Recuperar contexto y destino de rId13, rId23, rId25 y rId27.
- [ ] Verificar si el relé gris y las imágenes de relés/prueba eléctrica requieren integración adicional.


### MAN-OOXML-CONTEXT-001 — prueba de trazabilidad
- [ ] Workflow SUCCESS con TSV OOXML ampliado.
- [ ] El TSV registra usos y párrafo de contexto para las 11 relaciones.
- [ ] Confirmar que rId13/rId23/rId25/rId27 quedan asociados a párrafos y texto legible.
- [ ] Validar que el informe no clasifique como huérfano un recurso con relación presente y uso en el XML.


### MAN-DASHCAM-PUSH-002 — concurrencia de publicación
- [x] Confirmar que el run 47695257183 falló por rebase automático en CHANGESLOG.md.
- [x] Verificar que el integrador ya no ejecuta pull/rebase.
- [ ] Repetir el workflow desde el HEAD actualizado y confirmar push fast-forward de M12.
- [ ] Confirmar que no se alteró main.


### MAN-DOCX-WDP-M7-003 — ejecución de integrador
- [ ] Confirmar conversión de los tres WDP a PNG y hash de origen.
- [ ] Confirmar referencias y pies en M7, sin duplicados.
- [ ] Verificar lectura en móvil/escritorio y Pages build.
- [ ] Revisar técnicamente en fase editorial el uso de brillo del probador como referencia de voltaje.


### MAN-WDP-WORKFLOW-YAML-001 — sintaxis y compilación
- [x] Corregir trigger YAML con salto de línea real.
- [x] Añadir el integrador WDP a py_compile.
- [ ] Confirmar run SUCCESS y conversión de medios.


### MAN-WDP-M7-004 — verificación de publicación
- [ ] Confirmar que el HEAD remoto contiene las tres referencias WDP en M7.
- [ ] Confirmar que los tres PNG existen y no están vacíos.
- [ ] Confirmar que los pies y textos alternativos están presentes.


### MAN-WDP-M7-005 — staging y publicación
- [ ] Confirmar staging de M7 y los tres PNG en el commit del integrador.
- [ ] Confirmar referencias y tamaños remotos después del push.


### MAN-DOCX-WDP-M7-006 — validación de publicación
- [x] Confirmar tres PNG publicados en assets/images.
- [x] Confirmar las tres referencias en modulo7.html.
- [x] Confirmar workflow de extracción SUCCESS.
- [ ] Confirmar Pages build 47697588816.
- [ ] Revisar legibilidad de marcados de relé y comportamiento responsive.


### MAN-PARIDAD-PARTE-I-001 — término de glosario M10
- [ ] Confirmar visualización del término 19 en el glosario M10.
- [ ] Revisar que no duplique «Datos de Orden de Trabajo».
- [ ] Confirmar el ajuste de la lista numerada y navegación responsive.
- [ ] Mantener sin publicar una tabla GV50Lau separada hasta validación del modelo.


### MAN-PARTE-III-CABLES-001 — ejecución del integrador M4
- [ ] Confirmar workflow SUCCESS y publicación de image41/image42.
- [ ] Confirmar que M4 muestra calibre 16, calibre 22 y la advertencia de sustitución.
- [ ] Revisar imágenes y pies en móvil y escritorio.


### MAN-PARTE-III-CABLES-002 — reintento de publicación
- [ ] Confirmar push fast-forward del commit con M4 y dos PNG.
- [ ] Confirmar registro actualizado de checkpoint y tareas.


### MAN-MIGRACION-WDP-M4-M12-007 — validación del lote integrado
- [x] Workflow de extracción 47698792160 SUCCESS.
- [x] Verificar artefacto con las 11 relaciones OOXML y 11 archivos fuente no estándar.
- [x] Verificar referencias y assets WDP en M7.
- [x] Verificar texto, advertencia y dos imágenes de calibre/empalmes en M4.
- [x] Confirmar commit de integración Dashcam M12.
- [ ] Confirmar Pages build/deploy posterior a los commits M12/WDP/M4.
- [ ] Revisar legibilidad y responsive de las figuras nuevas en Beta móvil y escritorio.
- [ ] Continuar paridad semántica de las fuentes restantes antes de auditoría visual global.


### MAN-PARIDAD-PARTE-VI-001 — viabilidad del bloqueo remoto en M4
- [ ] Confirmar que la sección distingue ubicación GPS y bloqueo remoto.
- [ ] Revisar que vehículos eléctricos/alta tensión no reciben instrucciones de intervención.
- [ ] Verificar que los criterios se leen correctamente en 360/390/768/1366 px.
- [ ] Confirmar navegación, encabezados y ausencia de desbordamiento.


### MAN-PARIDAD-PARTE-VII-001 — periféricos y uniones
- [ ] Revisar en Beta la ubicación y figuras de micrófono/parlante en M2.
- [ ] Confirmar que las referencias de pines de audio y buzzer mantienen advertencia de verificación por modelo/revisión.
- [ ] Resolver técnicamente la discrepancia de empalme tipo «cola de rata».
- [ ] Continuar triage de los candidatos restantes de Parte VII.


### MAN-A11Y-M7-M12-001 — listas y encabezados
- [ ] Confirmar axe-core sin violaciones de lista en M7.
- [ ] Confirmar axe-core sin salto de encabezado en M12.
- [ ] Revisar visualmente las figuras dentro de listas en M7 para asegurar que no alteran el diseño.
- [ ] Revisar resultados incomplete de iframes y contraste.



### MAN-PARTE-VII-PARKING-AREA-CLEANUP-001 — limpieza del área de estacionamiento
- [ ] Confirmar que M4 §4.4.5 indica revisar el área donde estuvo estacionado el vehículo y retirar restos de cable de la instalación.
- [ ] Comprobar que el punto no duplica la lista de residuos dentro del vehículo ni altera el resto del apartado.
- [ ] Revisar legibilidad en móvil y escritorio durante la Beta del módulo M4.


### MAN-PARTE-VII-GPS-STARTUP-001 — puesta en marcha del dispositivo
- [ ] Confirmar que M4 indique asegurar el conector y esperar el inicio/comunicación antes de continuar con las pruebas.
- [ ] Verificar que los indicadores LED se remitan a la documentación del modelo y servicio, sin secuencia universal.
- [ ] Confirmar que no se recomiende desconectar la batería.
- [ ] Revisar legibilidad en móvil y escritorio.


### MAN-PDF-BLOCK-ACTIVE-LOCK-001 — confirmación de bloqueo activo
- [ ] Confirmar que M8 indique consultar con Monitoreo si existe una solicitud vigente de bloqueo emitida por un usuario autorizado o tercero autorizado según el servicio.
- [ ] Verificar que la referencia a una entidad financiera sea condicional al contrato.
- [ ] Confirmar que no se instruya a desactivar/puentear el bloqueo ni a modificar relés/fusibles durante el triage.
- [ ] Revisar legibilidad de la tabla en móvil y escritorio.


### MAN-PARTE-VII-FUSE-FORMATS-001 — formatos físicos de fusibles
- [ ] Confirmar que M7 enumere Micro2, Micro3, Low Profile Mini, Mini Blade/ATM, ATO/ATC, Maxi Blade y PAL.
- [ ] Verificar que se indique confirmar formato, amperaje y especificación en la documentación OEM.
- [ ] Confirmar que no se utilice el color para inferir el circuito ni se sugiera intercambiar formatos.
- [ ] Revisar legibilidad en móvil y escritorio.


### MAN-PARTE-VII-FUSE-TEST-001 — comprobación de fusibles
- [ ] Confirmar que la inspección visual no se presenta como única prueba concluyente.
- [ ] Verificar que el probador/multímetro se use según instrucciones del instrumento y OEM.
- [ ] Confirmar que la continuidad solo se pruebe con el circuito desenergizado.
- [ ] Confirmar que se sustituya por el mismo formato y capacidad; sin puentes ni mayor amperaje.
- [ ] Revisar legibilidad en móvil y escritorio.


### MAN-PARTE-III-M6-DISASSEMBLY-001 — desmontaje y reensamble
- [ ] Confirmar que M6 indique revisar tapas y tornillos alrededor de manijas, portavasos y accesorios.
- [ ] Confirmar que la orientación y posición original de piezas, clips y tornillos pueda documentarse mediante fotografías cuando sea necesario.
- [ ] Verificar que la advertencia sobre lubricantes genéricos se mantenga y no recomiende aerosoles de forma universal.
- [ ] Revisar legibilidad de M6 §6.2 y §6.5 en móvil y escritorio.


- [ ] MAN-PARTE-III-M6-DISASSEMBLY-001: revisar M6 §§6.2 y 6.5 en móvil/escritorio; comprobar lectura de instrucciones de fijaciones, orientación y fotografías de referencia.


### MAN-PARTE-III-M3-TACHOMETER-001 — indicador de voltaje
- [ ] Confirmar que la mención al tacómetro está condicionada a que el vehículo disponga de indicador de voltaje.
- [ ] Confirmar que la lectura se presenta como referencia y se mantiene la comprobación con multímetro.
- [ ] Revisar legibilidad de la sección M3 en móvil y escritorio.


- [ ] MAN-PARTE-III-M3-TACHOMETER-001: comprobar en móvil/escritorio la lectura del apartado de voltaje y verificar que el tacómetro se presenta como opción dependiente del vehículo.


### MAN-PARIDAD-PARTE-III-001 — cierre textual y seguimiento visual
- [ ] Revisar en navegador móvil y escritorio M3 (indicador de voltaje), M6 (desmontaje) y M4/M7 (cobertura de arnés y relé).
- [ ] Confirmar que la lectura del tacómetro siga condicionada a que el vehículo disponga de indicador y se confirme con multímetro.
- [ ] Confirmar que no se use el brillo del probador como medición de voltaje.
- [ ] Confirmar que no se recomiende lubricante genérico para clips.
- [ ] Revisar las 13 figuras fuente de Parte III pendientes de coincidencia perceptual y su ubicación contextual.


### MAN-PARTE-III-MEDIA-001 — cotejo de imágenes fuente
- [ ] Confirmar integridad SHA-256 de cada medio extraído de Parte III.
- [ ] Comparar las 13 figuras sin coincidencia perceptual cercana con los recursos existentes de M1–M12.
- [ ] Confirmar que las imágenes originales no se recorten, recreen ni sustituyan.
- [ ] Revisar orden, proporción, alineación y ubicación contextual en escritorio y móvil.


### MAN-PARTE-III-MEDIA-001 — revisión de imágenes originales
- [ ] Verificar las 5 figuras nuevas de M3 (baterías, voltímetro y toma 12/24 V).
- [ ] Verificar las 3 figuras de M2 (arnés GV300 y GV58LAU) y sus advertencias de variante.
- [ ] Verificar las 3 fotografías de relé/arnés GV58LAU en M7.
- [ ] Confirmar que imagen 22 e imagen 26 no se dupliquen porque ya existe cobertura visual equivalente.
- [ ] Revisar en móvil y escritorio proporciones, orden, pies y legibilidad.


### MAN-PARTE-III-MEDIA-001 — figuras integradas
- [ ] Confirmar las dos figuras de baterías serie/paralelo en M3 y sus pies.
- [ ] Confirmar indicador de voltaje y toma de corriente 12/24 V en M3.
- [ ] Confirmar arnés GV300 y vistas de arnés GV58LAU en M2.
- [ ] Confirmar las tres vistas de relé/arnés GV58LAU en M7 y su advertencia de especificidad.
- [ ] Revisar que las figuras equivalentes de coaxial/fibra y guantes no se dupliquen.
- [ ] Revisar proporción, orden, carga y legibilidad en móvil y escritorio.


### MAN-DOCX-NONSTANDARD-OOXML-003 — verificación de cierre técnico
- [x] Confirmar la relación `rId13` con el contexto «Relay 12v o 24V».
- [x] Confirmar que `m7_rele_carcasa_sellada.png` existe y está referenciada en M7.
- [x] Confirmar que `hdphoto2.wdp` (`rId16`) es duplicado del icono de advertencia.
- [x] Confirmar presencia y referencias de los tres WDP únicos aprobados en M7.
- [ ] Revisar visualmente proporción, legibilidad y ubicación de las figuras en móvil y escritorio.


### MAN-PARTE-IV-IGNITION-CUT-001 — ubicación y figuras del corte de ignición
- [x] Confirmar que M7 conserve la distancia mínima de 20 cm desde el conector más cercano.
- [x] Confirmar que las ubicaciones alternativas de la fusilera, clúster, radio y módulo de clima estén contextualizadas.
- [x] Verificar la figura original de separación del corte y su relación con el procedimiento.
- [x] Verificar la figura original del ejemplo Ford Escape 2013–2019 y su pie contextual.
- [ ] Comprobar proporción, orden, legibilidad y ausencia de recorte en móvil y escritorio.


### MAN-PARTE-IV-MOTO-RELAY-001 — configuración de pulso negativo
- [ ] Confirmar que la mención de 87a sin uso esté limitada al diagrama específico.
- [ ] Confirmar que no se indique cortar el conductor original en la configuración ilustrada.
- [ ] Verificar que la referencia negativa desde batería esté condicionada al esquema exacto.
- [ ] Revisar legibilidad, orden y pie de figura en móvil y escritorio.


### MAN-PARIDAD-PARTE-IV-001 — triage de contenido
- [x] Revisar 20 candidatos POSIBLE_OMISION de Parte IV.
- [x] Verificar que los bloques excluidos/bloqueados no se conviertan en instrucciones universales.
- [ ] Revisar la paridad textual de los candidatos REVISAR_PARAFRASIS y PROBABLEMENTE_PRESENTE.


### MAN-PARTE-IV-CUT-SAFETY-001 — aislamiento de extremos
- [ ] Confirmar que la precaución esté condicionada a un procedimiento autorizado.
- [ ] Verificar que los extremos se mantengan separados y aislados.
- [ ] Confirmar la indicación de restaurar continuidad con un conector/terminal aprobado si el conductor no corresponde.
- [ ] Revisar presentación en móvil y escritorio.


### MAN-PARTE-IV-CUT-ENDS-001 — identificación de extremos
- [ ] Inspeccionar image35.png y confirmar su contexto visual.
- [ ] Confirmar integridad SHA-256 y dimensiones del original.
- [ ] Verificar que M7 identifique ambos extremos solo con instrumento y diagrama del vehículo.
- [ ] Confirmar que no se publique el pinout 30/87a sin validación específica.
- [ ] Revisar proporción y legibilidad móvil/escritorio.


- [ ] MAN-PARTE-IV-CUT-ENDS-001: confirmar en navegador real la carga de image35 en M7, proporción 1280:572, legibilidad del pie y adaptación en 360/390/768/1440 px.


### MAN-PARIDAD-PARTE-V-001 — imagen image28
- [x] Confirmar que image28 corresponde al arnés Yamaha WR155.
- [x] Confirmar equivalencia visual con `m7_moto_kill_switch_arnes.png`; no duplicar.
- [ ] Revisar en navegador móvil/escritorio el recurso existente y su pie contextual.




## MAN-PARTE-VI-MEDIA-001 — figuras y recursos de Parte VI
- [ ] Verificar figuras nuevas de M2/M4/M7 frente al contexto de origen.
- [ ] Confirmar proporción, orden, posición junto al texto y ausencia de recortes en 360/390/768/1366 px.
- [ ] Confirmar que recursos reutilizados entre partes no se publiquen duplicados.
- [ ] Verificar que diagramas de relé/CDI, señales de apertura, antenas y micrófono no sugieran pinouts o conexiones universales.


## M7 — Parte V, medios originales
- [ ] Confirmar en navegador que las figuras Push Start, bomba, ignición, BCM, bloqueo de arranque y motocicletas conservan orden, proporción y pies.
- [ ] Resolver image5 (marca de agua ManualsLib) y documentar la decisión de publicación.
- [ ] Verificar que image17 no se presente como asignación de fusibles de un modelo no identificado.
- [ ] Escanear image29 desde un dispositivo móvil y confirmar apertura del video de motocicletas; la decodificación estática ya coincide con el enlace M7.



## MAN-PARTE-V-MEDIA-RECONCILE-001 — retiro de imágenes con marca de agua
- [ ] Confirmar que M7 ya no carga image5/ManualsLib ni image6/RustyAutos.
- [ ] Confirmar que las dos URLs de assets devuelven 404 tras publicación.
- [ ] Verificar que image7 se mantiene con alt/pie de ejemplo Kia y advertencia de variante desconocida.
- [ ] Revisar la sección de bomba en 360/390/768/1366 px para confirmar que no queda espacio vacío ni salto de composición.


### MAN-M7-QR-VIDEO-EMBED-001 — reproductores en lugar de QR (2026-12-07)
- [ ] Confirmar que M7 no referencia ni muestra imágenes `*_video_qr.png`.
- [ ] Confirmar seis reproductores en las cinco posiciones fuente más el reproductor Sleep Mode existente, con cuatro IDs únicos.
- [ ] Pulsar Play y verificar reproducción real de bomba tradicional, bomba tipo ignición, alimentación temporizada y métodos de apagado en motocicletas.
- [ ] Confirmar los videos repetidos en ambos contextos (Sleep Mode/alimentación temporizada y Yamaha WR155/métodos de apagado) sin alterar sus destinos.
- [ ] Verificar enlaces alternativos de YouTube cuando el reproductor no cargue.
- [ ] Revisar proporción 16:9, orden, márgenes y ausencia de desbordamiento en 360/390/768/1366 px.
- Nota: este requisito supersede el criterio anterior de conservar los QR como imágenes; los archivos originales permanecen en el repositorio, pero no se muestran en el manual.


## MAN-QA-VISUAL-FUNCIONAL-001 — auditoría integral de fidelidad visual y funcional (2026-12-07)
- [ ] Comparar las siete partes DOCX y el PDF consolidado con M1–M10; registrar por página/sección/figura.
- [ ] Mantener M11 (GPS Tracker ST) y M12 (Dashcam) identificados como manuales complementarios.
- [ ] Alinear la jerarquía M3: 12 subtemas del panel lateral frente a un único acordeón.
- [ ] Verificar subtemas y tema activo en el panel lateral de todos los módulos.
- [ ] Entrar a cada módulo sin fragmento y confirmar apertura contextual del primer tema; probar enlaces profundos y avance automático.
- [ ] Desplazarse manualmente y confirmar que el tema resaltado sigue al contenido visible.
- [ ] Comparar Check Engine, EPC, Lock y Unlock con Word/PDF: iconos individuales, escala y posición.
- [ ] Comparar triángulos amarillos de nota/importante y rojos de advertencia; confirmar tamaño y contexto.
- [ ] Verificar infografías y formularios/órdenes: tamaño editorial, proporción, legibilidad y posición fuente.
- [ ] Para cada imagen Word, revisar marco, recorte, relleno, orientación y posición; no aprobar solo el raster extraído.
- [ ] Revisar figuras compuestas y secuencias para que no se separen ni agrupen distinto a la fuente.
- [ ] Revisar Orden de Instalación y Orden de Trabajo como documentos distintos y completos.
- [ ] Verificar transiciones/animaciones y `prefers-reduced-motion` sin interrumpir lectura.
- [ ] Probar cuatro videos únicos M7 con audio/video reales y enlaces alternativos.
- [ ] Inspeccionar 360/390/768/1024/1366 px; sin desbordes, superposiciones ni imágenes deformadas.
- [ ] Clasificar las 34 incidencias del run 47846422017 y separar defectos propios de avisos externos de YouTube.
- Nota: el workflow responsive terminó FAILURE (149 ejecuciones, 34 incidencias); axe-core y navegación/teclado terminaron SUCCESS. La auditoría visual manual sigue ABIERTA.

- [ ] Comparar el orden de las figuras Ford Territory 2025 F29, RY02 y fotografía de fusilera entre PDF, DOCX y M7; no reordenar hasta confirmar la fuente primaria.

- [ ] Confirmar escala y posición en móvil/escritorio de la infografía Parte II image15 / M3 identificación del vehículo; conservar la composición completa.
- [ ] Confirmar escala y posición de las figuras Parte IV image34 y image36 en M7; image36 debe permanecer como una sola composición de tres vistas.

- [ ] Verificar que el triángulo amarillo de M7 se muestre como icono compacto junto a su texto, no como figura de ancho completo.
- [ ] Verificar Check Engine como icono de tablero (Parte V image14) y no como figura de 260 px.
- [ ] Confirmar que Lock/Unlock se mantengan como dos iconos independientes y no aparezca la cuadrícula extraída de image13.

- [ ] Confirmar que las imágenes fuente con marcas de agua de Parte V no se muestran en M7 y que no se reinsertan sin alternativa autorizada.
- [ ] Verificar que diagramas/pinouts retenidos de Parte VI sigan bloqueados hasta validación OEM; registrar por separado exclusiones intencionales y omisiones reales.

- [ ] Confirmar estado inicial de acordeones en M1–M12: 66 botones, ninguno activo en HTML; validar apertura contextual sin hash y con hash.
- [ ] Revisar `README.txt`: no debe presentar todas las tareas históricas como completadas mientras el registro maestro tenga pendientes.

- [ ] Cerrar la revisión visual de los 13 medios de Parte III sin coincidencia perceptual cercana; confirmar si son equivalentes, faltantes o exclusiones justificadas.
- [ ] Verificar los recursos gráficos de Parte VII y documentar el estado del único bloque retenido por privacidad.
- [ ] Confirmar las dos validaciones técnicas pendientes de Parte I sin inferir modelo o comportamiento.


## MAN-QA-VISUAL-FUNCIONAL-002 — estructura de portada y navegación
- [ ] Confirmar que la portada sea la página inicial independiente y que la tabla de contenido del PDF no aparezca como página duplicada en el manual web.
- [ ] Confirmar que el panel lateral de portada incluya la introducción breve y el enlace a la introducción completa.
- [ ] Confirmar que la introducción completa aparezca al inicio de M1, inmediatamente después de la portada.
- [ ] Confirmar que el panel lateral genere su propia navegación por módulos/subtemas y que el elemento activo siga la sección visible al desplazarse manualmente.
- [ ] Confirmar que el glosario permanezca al final de cada módulo; no tratar esta ubicación como defecto.
- [ ] Repetir comprobaciones de navegación, estado activo y apertura/cierre del panel en móvil y escritorio.
- [ ] M1: comprobar la legibilidad de la tabla del glosario y su desplazamiento horizontal a 360/390/768/1440 px.
- [ ] M1: verificar que los apartados de conocimientos y glosario mantienen su orden y contenido íntegro al abrir/cerrar los acordeones.
- [ ] M2: comparar visualmente las figuras de modelos, etiquetas GV300, arneses GV58LAU/GV75W y tablas de pines con las fuentes; revisar orden, recorte, proporción y legibilidad en 360/390/768/1440 px.
- [ ] M2: comprobar que las advertencias específicas de GV58LAU y GV75W sean visibles, legibles y estén junto al modelo correspondiente; no ejecutar conexiones eléctricas como parte de la prueba visual.


## MAN-QA-VISUAL-FUNCIONAL-002 — Módulo 3: recepción y preparación
- [ ] Comparar en navegador las figuras fuente de aproximación al cliente, formulario de OT, testigos, inspección interior/exterior, baterías, voltaje y relé; registrar recortes, proporción, orden y legibilidad.
- [ ] Confirmar que las figuras de identificación del vehículo, aseguramiento del área e inspección visual interior se muestran completas y legibles en 360/390/768/1440 px.
- [ ] Comprobar el orden de los apartados de recepción: aproximación, identidad, aseguramiento del área, inspección y encendido; registrar si existe repetición de saludo.
- [ ] Verificar que las advertencias sobre no desconectar la batería y el procedimiento Smart Key se lean correctamente; no ejecutar pruebas eléctricas como parte de la revisión visual.

- [ ] M3: decidir si la fotografía fuente de baterías reales en serie/paralelo (Parte III, imagen 14) debe acompañar a los esquemas web; registrar la aprobación de su omisión o incorporación.
- [ ] M3: cotejar las imágenes fuente 18 y 19 del probador de línea con la decisión técnica registrada en QA-VIS-012.


## MAN-QA-VISUAL-FUNCIONAL-002 — Módulo 4: arnés, empalmes y periféricos
- [ ] Comparar visualmente las figuras fuente de empalme Wester Short, empalmes tipo T, terminales remachables, relé para motocicleta, micrófono y parlante con sus recursos web.
- [ ] Verificar que la imagen de calibres conserve legibles las referencias cable café 16 y calibre 22, y que no se recorte ninguna flecha o rótulo.
- [ ] Verificar las figuras de puntos de conexión, recorrido del arnés y empalmes escalonados en móvil/escritorio.
- [ ] Confirmar legibilidad de la lista de verificación final, evidencia fotográfica y criterios de aceptación en 360/390/768/1440 px.


## MAN-QA-VISUAL-FUNCIONAL-002 — Módulo 5: herramientas y seguridad
- [ ] Comparar individualmente las imágenes fuente de desarmadores, multímetro, probador de línea, cúter, pelacables, remachadora y otros materiales con sus recursos web.
- [ ] Distinguir fotografías, ilustraciones didácticas e iconos de advertencia; verificar que ningún icono se presente como fotografía o figura técnica.
- [ ] Revisar legibilidad de las advertencias del multímetro y probador de línea, especialmente las restricciones para CAN/LIN, airbags y módulos electrónicos.
- [ ] Comprobar en móvil/escritorio la presentación de listas de herramientas, imágenes y advertencias en 360/390/768/1440 px.


## MAN-QA-VISUAL-FUNCIONAL-002 — Módulo 6: desmontaje y desinstalación
- [ ] Comparar las figuras de Trim Tools, localización del GPS por botón de pánico, reinstalación y almacenamiento con las fuentes; comprobar si falta la figura de localización de PDF p. 104.
- [ ] Verificar que el procedimiento de desinstalación muestre claramente identificación de unidad/accesorios, restauración de circuitos, pruebas, OT, fotos y notificación a monitoreo.
- [ ] Comprobar que la reactivación indique el umbral temporal, la condición de unidad REC y las autorizaciones correspondientes una vez validadas.
- [ ] Revisar legibilidad de advertencias y listas de verificación en 360/390/768/1440 px.


## MAN-QA-VISUAL-FUNCIONAL-002 — Módulo 7: señales, relés e inmovilización
- [ ] Cotejar texto, diagramas y configuraciones de relés con las páginas y apartados fuente correspondientes; distinguir esquema ilustrativo de aplicación validada por vehículo.
- [ ] Comparar las fotografías de relés/arneses GV58LAU y las configuraciones particulares con la secuencia, recorte, proporción y contexto de la fuente.
- [ ] Revisar el orden y la composición de los ejemplos Ford Territory 2025 (RY02, F29 y fotografía de fusilera); no reordenar hasta confirmar la fuente primaria.
- [ ] Verificar Push Start, bomba de combustible, ignición, BCM y bloqueo de arranque: cada imagen debe conservar su contexto y no sugerir conexiones universales.
- [ ] Revisar Lock/Unlock: mantener los iconos individuales donde corresponda y determinar si la figura compuesta `m7_bloqueo_seguros_iconos.png` repetida dos veces en 7.2.2 es intencional o duplicada.
- [ ] Confirmar que Check Engine se presente como icono compacto y que los triángulos/avisos sean iconos junto al texto, no figuras ampliadas.
- [ ] Revisar las figuras de motocicletas y Kill Switch, conservando secuencia, proporción, pie y contexto del modelo.
- [ ] Probar seis instancias de video y cuatro IDs únicos; confirmar reproducción real de audio/video, enlaces alternativos y proporción 16:9.
- [ ] Revisar acordeones, panel lateral y navegación activa en 360/390/768/1024/1366/1440 px.
- [ ] No modificar código ni recursos durante la auditoría; registrar evidencia y hallazgos únicamente en el informe único.

## Criterio estructural aclarado por el responsable (2026-12-07)
- [ ] Glosario al final de cada módulo: ubicación correcta, no es incidencia.
- [ ] Introducción breve en el panel lateral de portada y contenido completo al inicio de M1, después de la portada.
- [ ] La tabla de contenido del PDF no se reproduce como página web; la sustituye la navegación propia del panel lateral.
- [ ] El panel lateral mantiene navegación independiente y sincroniza el tema activo con el contenido visible.

- [ ] Confirmar en M7 las cuatro parejas de recursos gráficos repetidos (`moto_rele_pulso_negativo.webp`, `m7_rele_interfaz_senal_positiva.png`, `m7_bloqueo_seguros_iconos.png`, `m7_advertencia_circuito.png`) contra la secuencia y contexto fuente; conservar repeticiones intencionales.
- [ ] Verificar que las 53 referencias de imagen que actualmente resuelven localmente sigan cargando correctamente en navegador; la comprobación estática de rutas no valida descarga/renderizado real.


## MAN-QA-VISUAL-FUNCIONAL-002 — M1, verificación pendiente para Beta/navegador real
- [ ] M1: comprobar tabla 1.2.10 en 320/360/390/430/768/1024/1440 px; verificar scroll horizontal interno, encabezados, foco del contenedor y legibilidad sin overflow global.
- [ ] M1: comprobar glosario 1.4 en 320/360/390/430/768/1024/1440 px; verificar ancho de columnas, cortes de palabras, altura de filas y ausencia de recorte.
- [ ] M1: verificar apertura/cierre de los cuatro acordeones, enlaces profundos, retorno al inicio y sincronización del panel lateral al hacer scroll manual.
- [ ] M1: revisar en navegador real la posición, tamaño y alineación de los dos iconos de triángulo; cotejar su color con la consecuencia técnica de cada aviso.
- [ ] M1: confirmar que el aviso de fusibles no se interprete como obligación universal hasta que QA-VIS-024 tenga resolución técnica documentada.


## M1 — actualización de clasificación y evidencia fuente (2026-12-07)
- [ ] En fase autorizada, cambiar el triángulo del aviso «Importante: la ubicación no es universal» a warning_icon1.png (rojo), porque omitir la consulta del diagrama antes de intervenir puede causar daño eléctrico. No modificar durante auditoría.
- [ ] Validar técnicamente la instrucción «Use siempre Add-a-Fuse» antes de definir si corresponde nota amarilla, advertencia roja o reformulación del bloque.
- [ ] M3: localizar «Verificación del Sistema de Baterías» y comparar las cuatro figuras PDF p.33 / Word Parte III p.4 (dos diagramas serie/paralelo y dos fotografías), verificando orden, tamaño, proporción, recorte, pies y presentación en 360/390/768/1440 px.
- [ ] Módulo de diagnóstico: cotejar Word Parte VII p.56 y pp.57–58 «Diagnóstico del sistema de carga y del alternador» con el módulo web de destino; resolver la diferencia de versión respecto del PDF consolidado.


## M1 — resultado de navegación automatizada (2026-12-07)
- [x] Enlace profundo M1 conserva hash y expande el acordeón destino (run 47858867300, artifact 16076068382, report.md PASS).
- [x] Navegación M1: Enter abre acordeón, Espacio cierra, retorno al índice funciona y no se registran excepciones JS en los escenarios ensayados.
- [x] Autoavance: abre el siguiente panel al llegar al final, no por clic ni al desplazarse hacia arriba; no abre paneles en cascada y conserva foco/hash.
- [ ] Abrir/cerrar manualmente cada uno de los cuatro acordeones de M1 y revisar sus estados en todos los viewports.
- [ ] Verificar que el panel lateral siga la sección visible durante desplazamiento manual (QA-VIS-001); el informe automatizado no cubre esta condición.
- **Resultado automatizado general:** 230/230 PASS. No equivale a aprobación visual/responsive completa ni a cierre de M1.


## Resultados del QA responsive transversal — run 47858867300
- [x] M1: verificados HTTP 200 y ausencia de overflow global, imágenes rotas, alt ausente y errores JS en 320/360/390/430/768/850/1024/1440 px.
- [x] M1: confirmados iconos warning de 34×34 px en los ocho viewports.
- [ ] M1: corregir en fase autorizada la tabla 1.2.10; a 320 px mide 238 px y a 390 px 308 px, sin scroll interno, pero con palabras partidas y filas excesivamente altas. El aviso de desplazamiento se muestra sin overflow.
- [ ] M4/M7/M11: revisar las señales del reporte QA-VIS-046 contra PDF/Word antes de aceptar o descartar los 34 avisos del script.
- **Resultado del job responsive:** FAIL, 149 ejecuciones y 34 incidencias; no hay errores de consola. Las incidencias se concentran en M4, M7 y M11; M1 no genera fallos en el reporte general, aunque QA-VIS-033 sigue confirmado por legibilidad.


## M1 — accesibilidad automatizada
- [x] axe-core en Chromium a 390 y 1366 px: HTTP 200 y cero violaciones, cero incomplete (run 47858867300, job 146767195828, artifact 16077167032).
- [ ] Completar revisión manual de lector de pantalla, navegación real con teclado y contenido alternativo; el PASS de axe-core no cubre por sí solo estas comprobaciones.


## QA-VIS-048 — cotejo visual de M1 1.3 y 1.4
- [x] Comparación PDF p.7 / Word Parte I p.8 con web M1 390/1440: siete competencias en el mismo orden general; QA-VIS-002 conserva los detalles de contenido que deben restituirse.
- [x] Comparación PDF p.8 / Word Parte I p.9 con tabla web: doce definiciones fuente, estructura convertida a tabla de dos columnas y términos adicionales; QA-VIS-003 conserva las diferencias de definición/terminología.
- [ ] Restituir contenido fuente en fase autorizada y volver a validar legibilidad de glosario a 320/360/390/430/768/1024/1440 px.


## QA-VIS-049 — cotejo visual de presaberes M1
- [x] PDF p.6 / Word Parte I p.7 comparados con web 390/1440: estructura de cuatro apartados y orden general conservados.
- [ ] Resolver QA-VIS-004: validar la terminología «Triangulación» / «Trilateración» y conservar la referencia fuente a latitud, longitud y altitud.
- [ ] Revisar el alcance de los bloques adicionales «Constelaciones GNSS» sin sustituir el contenido fuente.


## QA-VIS-050 — M1 1.2.1–1.2.10, comprobación visual y seguimiento
- [x] Inspeccionar captura Chromium M1 390 px desde 1.2.1 hasta 1.2.10; consultar captura 1440 px para la presentación de escritorio.
- [x] Cotejar renders PDF pp.32–33 y Word Parte III/VI/VII: separar material conceptual de M1 de procedimientos de preinstalación, arnés, fusibles, relés y diagnóstico.
- [x] Confirmar que no corresponde declarar omitidas en M1 las figuras de baterías, fusibles, relés y arnés que pertenecen a etapas/procedimientos distintos.
- [ ] Cuando se auditen los módulos de destino, comprobar la presencia y paridad de las figuras fuente: orden, proporción, resolución, recorte, pie y contexto semántico.
- [ ] Resolver QA-VIS-024 con validación técnica independiente antes de aprobar o reformular «Use siempre Add-a-Fuse».
- [ ] Corregir en fase autorizada QA-VIS-033: tabla 1.2.10 debe ser legible a 320–430 px; no debe mostrar indicación de desplazamiento si no existe scroll horizontal funcional.
- **Resultado:** QA-VIS-050 completa la comparación observacional. No equivale a aprobación Beta de M1 ni cierra los hallazgos pendientes.


## QA-VIS-051 — introducción general M1
- [x] PDF p.5 y Word Parte I p.6 comparados con capturas web Chromium 390/1440 px.
- [x] Cuatro párrafos y secuencia conservados; no se observan figuras fuente en esa página.
- [ ] Revisar fragmentación de palabras con guiones al final de línea en otros viewports y evaluar legibilidad con revisión visual/manual.
- [ ] Mantener cualquier corrección tipográfica o responsive fuera de la fase de auditoría, hasta autorización de implementación.
- **Resultado:** hallazgo visual registrado; no equivale a corrección ni cierre de M1.


- [x] Ampliar la revisión visual de QA-VIS-051 a 320/360/390/430/768/1024/1440 px; el patrón de fragmentación con guion aparece en todos, más notorio en 320/360 px.


## QA-VIS-052 — fuente HTML de referencia visual del PDF
- [x] Identificada `documentos/fuentes/manual/manual.html` y sus 115 PNG de página.
- [x] Verificada la estructura combinada: imagen de página más texto HTML posicionado; algunas páginas tienen fondo PNG blanco y texto extraído en HTML.
- [x] Método de inspección alternativo documentado para fallos de render PDF/Word: extraer PNG por base64 y revisar la capa de texto del pageN-div.
- [ ] Utilizar esta referencia en el cotejo visual continuo de M1 y los módulos siguientes cuando corresponda, registrando discrepancias sin editar código.


## QA-VIS-053 — diferencia de jerarquía entre HTML fuente y web M1
- [x] Fuente HTML p.6: 1.1–1.4; web: 1.1.1–1.1.4 (mismos ejes temáticos, distinto nivel jerárquico).
- [x] Fuente HTML p.7: siete competencias bajo 2.1; web: competencias en 1.3.
- [x] Fuente HTML p.8: glosario «3. Términos y conceptos claves»; web: 1.4.
- [ ] Resolver prevalencia de numeración comparando PDF y Word vigentes; no realizar correcciones durante la auditoría.
- [x] Páginas 5–8 sin imágenes de contenido; p.9 con cuatro GPS de Parte II.


- [x] Control de fuente QA-VIS-053: confirmar que las dos rutas del PDF consolidado son el mismo archivo (SHA idéntico); no contarlas como dos versiones.
- [ ] No validar la numeración del HTML convertido frente a PDF/Word hasta que la evidencia visual de esos renders muestre explícitamente la numeración. Mantener como observación abierta, sin cambios productivos.


## QA-VIS-054 — seguimiento complementario M1 1.2.8–1.2.10
- [x] Revisar la capa de texto de la fuente HTML p.5–9 y confirmar que 1.2.8–1.2.10 no tienen equivalentes directos ni figuras dedicadas en páginas fuente 5–8; p.9 inicia Parte II.
- [x] Confirmar en el HTML web que 1.2.8/1.2.9 son texto/listas y 1.2.10 es tabla de tres columnas con aviso contextual.
- [ ] En navegador real, probar el scroll horizontal interno de 1.2.10 a 320/360/390/430/768/1024/1440 px y verificar foco/teclado; QA-VIS-033 sigue abierto.
- [ ] Resolver por validación técnica la clasificación del aviso Add-a-Fuse (QA-VIS-024) y aplicar en fase autorizada la clasificación roja ya registrada para el aviso de ubicación (QA-VIS-044).
- **Nota:** esta ampliación fue inspección estática dirigida; no equivale a una nueva captura ni a una prueba interactiva.


## Estado de auditoría visual por módulo — 2026-12-07
- [x] M1: auditoría visual comparativa cerrada y hallazgos consolidados en QA-VIS-055.
- [ ] M2: continuar comparación visual de secciones, recursos y posición renderizada; QA-VIS-056 es un avance parcial, no cierre.
- **Separación de estados:** las incidencias M1 y las verificaciones Beta pendientes permanecen en sus listas individuales. No bloquean el cierre de la auditoría visual M1 ni el inicio de M2. No se ejecutaron correcciones ni pruebas de procedimientos eléctricos.


## M2 — QA-VIS-057, figuras de periféricos
- [x] Inspeccionar visualmente las fuentes manual055–057 y manual084–090.
- [x] Comparar con el inventario de imágenes del HTML M2: los cuatro recursos de botón de pánico están presentes, con diferencia de orden en los tres primeros.
- [x] Registrar ausencia de referencias gráficas para antena externa, micrófono, parlante, buzzer y sensores de temperatura/nivel de combustible.
- [x] Obtener y revisar capturas renderizadas M2 en móvil y escritorio; verificar posición, escala, flujo de texto y responsive (QA-VIS-070).
- **Nota:** auditoría observacional; no insertar ni reordenar imágenes durante esta etapa.


## M2 — QA-VIS-058, refinamiento de recursos GV300/GV58
- [x] Confirmar que las vistas de etiquetas GV300W/GV300LAU están presentes en dos recursos web independientes; retirar la sospecha provisional de omisión.
- [x] Identificar que los recursos de arnés GV300/GV58 corresponden a figuras de la fuente de ensamble de arnés (p.40), aunque se ubican en el bloque de modelos de M2.
- [x] Registrar el recurso GV58 con portafusible 5A como diferencia de contexto/procedencia pendiente junto a la precaución fuente de ausencia de fusible aéreo.
- [ ] Obtener captura renderizada M2 para confirmar posición, escala y responsive.


## M2 — QA-VIS-059, jerarquía y tablas de pines
- [x] Comparar la estructura de la fuente p.9 con los acordeones 2.1/2.2 y las listas de capacidades web.
- [x] Verificar que los pines 1–16 GV300 están enumerados en el HTML web; registrar el cambio de tablas fuente a listas/diagramas.
- [x] Registrar la conversión de tablas fuente GV300/GV58/GV75W a listas y recursos gráficos web.
- [ ] Revisar en captura Chromium M2 la legibilidad, proporción, espaciado y adaptación responsive de listas/diagramas.


## M2 — QA-VIS-060, cotejo detallado de periféricos
- [x] Inspeccionar visualmente manual084–manual090: antena, micrófono, pinout MICP/AGND, ubicaciones, parlante, conexión, buzzer y sensores.
- [x] Comparar asignación fuente del micrófono (rojo→pin 1 MICP; dorado→pin 2 AGND) con texto M2 y registrar su ausencia.
- [x] Comparar detalles de antena, preparación/alimentación del parlante y requisito del módulo de temperatura.
- [x] Rastrear CAN/BCM añadido en sensor de combustible; la búsqueda no encontró esas expresiones en el pasaje fuente de sensores. Referencias separadas de CAN y BCM existen en otros contextos.
- [x] Registrar figuras y triángulos amarillos visibles en las páginas fuente que no están referenciados en los bloques 2.3.2–2.3.6.
- [x] Revisar presentación y responsive en capturas Chromium M2 a 390, 768 y 1366 px (QA-VIS-070).


## M2 — QA-VIS-061/062, botón de pánico y modelos/pines
- [x] Comparar sección de botón de pánico con fuente pp.55–57; registrar condensaciones y adición de referencia naranja no expresada en esa sección.
- [x] Verificar diferencia GV300 pin 10: fuente morado/línea blanca; web morado/línea negra.
- [x] Verificar omisión en GV300 pin 6 de chasis/borne negativo de batería.
- [x] Comparar precaución GV58: versiones sin conector, ausencia de fusible aéreo y secuencia de conexión negativa.
- [x] Comparar procedimiento de conector GV75W; documentar discrepancia entre empalme directo indicado por fuente y desaconsejado por web, pendiente de validación.
- [ ] Validar con responsable técnico/ficha OEM las discrepancias que afectan instrucciones de conexión; esta validación pertenece a la fase técnica posterior y no bloquea el registro de auditoría.


## M2 — QA-VIS-063, marcadores de precaución
- [x] Comparar triángulos amarillos de páginas fuente 12–13 con el recurso y la regla CSS de M2.
- [x] Registrar tamaño CSS fijo 34×34 y diferencia de composición del aviso.
- [x] Comprobar visualmente escala, alineación y adaptación móvil/escritorio en capturas Chromium (QA-VIS-070).


## M2 — QA-VIS-064, configuración de instalación estándar
- [x] Buscar las indicaciones del bloque en todo el HTML fuente convertido; no se localizaron coincidencias.
- [x] Contrastar el bloque con las extracciones DOCX de las siete partes; QA-VIS-069 delimita la coincidencia parcial de Parte IV, párrafo 155.


## M2 — QA-VIS-065, micrófono y parlante
- [x] Comparar asignación de micrófono (rojo→MICP pin 1; dorado→AGND pin 2) y registrar que M2 no la conserva como referencia específica.
- [x] Comparar preparación/aislamiento de uniones, ubicación discreta y condiciones de confidencialidad del micrófono.
- [x] Contrastar el texto de autorización del servicio con la norma editorial: titular del contrato/persona contratante indicada; no ampliar por iniciativa propia a terceros ni añadir requisitos legales.
- [x] Confirmar las cuatro asignaciones del parlante (rojo/positivo, negro/GND, blanco/pin 9, azul/pin 10) y los criterios de ubicación.
- [x] Revisar posición y presentación en Chromium; la ausencia de figuras fuente en M2 se confirma en QA-VIS-070 y permanece registrada en QA-VIS-057/060.


## M2 — QA-VIS-066, figuras de parlante, buzzer y sensores
- [x] Inspeccionar PNG fuente p.14–15 e identificar ilustración de ubicación del parlante y fotografías de buzzer, conjunto de temperatura y sensor de nivel.
- [x] Inspeccionar HTML de M2 2.3.4–2.3.6; no se encontraron referencias de imagen dentro de los bloques.
- [x] Restituir las figuras originales en su contexto y verificar proporción/ubicación responsive; 14 figuras en seis galerías y QA M2 PASS en ocho viewports (C05/C06).


## M2 — QA-VIS-067, buzzer y sensores
- [x] Comparar conductores y referencia de salida del buzzer con fuente p.15.
- [x] Confirmar módulo adicional/configuración del sensor de temperatura; fuente no define pinout en este apartado.
- [x] Confirmar compatibilidad descrita para sensores de combustible (GV300W/GV310LAU), baja frecuencia y variabilidad de instalación.
- [x] Validar visualmente bloques y figuras en 390, 768 y 1366 px; figuras fuente ausentes permanecen registradas (QA-VIS-070).


## M2 — QA-VIS-068, figuras de identificación de modelos
- [x] Comparar página fuente 9 con recursos web de modelos; registrar inversión del orden CalAmp/GMT100.
- [x] Confirmar correspondencia de GV300W, GV310LAU, GV58LAU y GV75W de fuente p.10 con recursos web.
- [x] Revisar tamaño, alineación y responsive de las figuras en capturas Chromium móvil/escritorio (QA-VIS-070).


## M2 — QA-VIS-069, verificación DOCX del bloque de configuración estándar
- [x] Revisar las extracciones textuales de las siete partes DOCX originales.
- [x] Confirmar ausencia de las instrucciones generales de medir antes de cortar, corte diagonal de conductores no utilizados y longitud de reserva.
- [x] Delimitar coincidencia parcial de Parte IV, párrafo 155, al cable del botón de pánico.
- [x] Comparación visual renderizada móvil/escritorio completada con fuente HTML/PDF y web M2; Word Parte I páginas 10–15 también renderizadas (QA-VIS-070).


## M2 — QA-VIS-070, inspección visual renderizada completa
- [x] Renderizar fuente HTML/PDF índices 9–13, 55–57 y 84–90; verificar 918×1188 px y carga de imágenes de fondo.
- [x] Renderizar Word Parte I páginas 10–15 correspondientes a párrafos 199–285; salida 1102×1426 px.
- [x] Capturar manual web M2 a 390×844, 768×1024 y 1366×900 con cuatro acordeones expandidos.
- [x] Verificar 21 imágenes cargadas, cero rotas, cero alt ausentes, cero overflow y cero errores JS/consola.
- [x] Comparar modelos, pines, botón de pánico y periféricos; actualizar trazabilidad sin duplicar QA-VIS-057/059/061/066/068.
- [x] Registrar solapamiento del botón sticky «Contenido» con encabezado 2.3.6 en móvil/tablet.
- [x] Corregir el solapamiento sticky del encabezado 2.3.6 mediante MAN-CORR-C08; Chromium PASS con gap 31–32 px en 320/360/390/430/768/850.
- [ ] Revisar diferencias visuales restantes registradas, fuera del alcance de C08.


## M3 — QA-VIS-071, evidencia visual renderizada
- [x] Renderizar fuente HTML/PDF pp.20–35 (16 páginas) y Word Parte II, párrafos 155–259 (páginas Word 6–15).
- [x] Capturar manual web M3 en 360, 390, 768 y 1366 px, con acordeón principal expandido.
- [x] Verificar 38 imágenes cargadas, cero rotas, cero alt ausentes, tres alt vacíos decorativos, cero overflow y cero errores JS/consola.
- [x] Revisar sección de baterías: las dos fotografías reales están en imagen compuesta; cerrar QA-VIS-013 y mantener diferencia de orden QA-VIS-042.
- [x] Registrar solapamiento sticky y tarjetas estrechas en móvil (QA-VIS-071).
- [ ] Resolver técnicamente secuencia Smart Key/voltaje con responsable/fabricante (QA-VIS-011/012).
- [ ] Verificar si las imágenes de ráchet, llaves métricas, palanca y relé pertenecen a M3 o a M4/M5.
- [ ] Corregir responsive y orden editorial en una fase autorizada posterior.


## M3 — cierre de evidencia visual QA-VIS-072
- [x] Fuente HTML/PDF pp.20–35 y Word Parte II párrs.155–259 renderizados.
- [x] Manual web M3 capturado a 360, 390, 768 y 1366 px; 38 imágenes cargadas, 0 rotas, 0 alt ausentes, 3 alt vacíos decorativos, 0 overflow y 0 errores.
- [x] Verificar que las fotos de baterías sí están presentes en la imagen compuesta; cerrar QA-VIS-013.
- [x] Verificar cobertura cruzada de herramientas y cable coaxial/fibra óptica en M5.
- [x] Registrar la posible ausencia del relé general 12/24 V y mantener QA-VIS-011/012/042 abiertos según corresponda.
- [ ] Resolver diferencias de secuencia, Smart Key, voltaje y orden de figuras en fase autorizada.

## M4 — preparación de auditoría visual
- [ ] Renderizar HTML/PDF páginas fuente 10–12, 35–50 y 84–90; confirmar páginas exactas y correspondencia.
- [ ] Renderizar Word Parte III párrs.194–236 y Parte IV párrs.21–138.
- [ ] Capturar manual web M4 a 360, 390, 768 y 1366 px.
- [ ] Comparar arnés, calibres, puntos de conexión, empalmes, encintado, terminales y periféricos.
- [ ] Revalidar QA-VIS-014–016; revisar imágenes, responsive y pruebas.


## M4 — cierre de evidencia visual QA-VIS-073
- [x] Renderizar HTML/PDF índices 10–12, 35–50 y 84–90 (26 páginas) y Word Parte III párrs.194–236 / Parte IV párrs.21–138 (14 páginas).
- [x] Capturar M4 web en 360, 390, 768 y 1366 px, con cinco acordeones expandidos.
- [x] Verificar 24 imágenes cargadas, cero rotas, cero alt ausentes, cuatro alt vacíos decorativos, cero overflow y cero errores JS/consola.
- [x] Revalidar QA-VIS-014–016: contradicción soldadura/micrófono, sección 4.5 sin imágenes ni pinouts/ubicaciones y «Norma Técnica» Western Union sin referencia.
- [x] Registrar solapamiento sticky y mantener relé general 12/24 V como posible brecha de medio.
- [ ] Corregir hallazgos en una fase autorizada y con validación técnica.

## M5 — preparación de auditoría visual
- [ ] Renderizar fuente HTML/PDF pp.14–20 y Word Parte II párrs.1–151.
- [ ] Capturar manual web M5 a 360, 390, 768 y 1366 px.
- [ ] Revalidar QA-VIS-016/017/018: medidas de herramientas, método de voltaje y duplicación coaxial/fibra óptica/desmontaje.
- [ ] Comparar todas las herramientas, imágenes y medidas con la fuente; revisar ubicación canónica de contenido compartido con M4/M6.


## M5 — cierre de evidencia visual QA-VIS-074
- [x] Renderizar HTML/PDF pp.14–20 y Word Parte II párrs.1–151.
- [x] Capturar M5 web en 360, 390, 768 y 1366 px, con cuatro acordeones expandidos.
- [x] Verificar 33 imágenes cargadas, cero rotas, cero alt ausentes, cinco alt vacíos decorativos, cero overflow y cero errores JS/consola.
- [x] Registrar medidas de herramientas y referencia Ford Escape no respaldadas por fuente (QA-VIS-016).
- [x] Confirmar que la guía de brillo del probador coincide con la fuente p.15 y contradice M3 (QA-VIS-017).
- [x] Revalidar QA-VIS-018: contenidos M4/M5/M6 complementarios, no duplicados sustantivos.
- [ ] Resolver medidas añadidas y discrepancia de voltaje en fase autorizada.

## M6 — preparación de auditoría visual
- [ ] Renderizar HTML/PDF pp.100–108 y Word Parte VII párrs.555–721.
- [ ] Capturar manual web M6 a 360, 390, 768 y 1366 px.
- [ ] Revalidar QA-VIS-019/020/021: método de localización por botón de pánico, figura, umbral de un mes, condiciones REC y contenido adicional.
- [ ] Comparar desmontaje, restauración de circuitos, pruebas, documentación y reactivación.


## M6 — cierre de evidencia visual QA-VIS-075
- [x] Renderizar HTML/PDF pp.100–108 y Word Parte VII párrs.555–721.
- [x] Capturar web a 360/390/768/1366 px con siete acordeones expandidos.
- [x] Verificar 2 imágenes, 0 rotas, 0 alt ausentes, 1 alt vacío decorativo, 0 overflow y 0 errores.
- [x] Confirmar omisión del método/figura del botón de pánico y del umbral de un mes/condición REC (QA-VIS-019/020).
- [x] Cerrar QA-VIS-021: el procedimiento de desmontaje/almacenamiento tiene respaldo en PDF pp.25–28.
- [ ] Corregir QA-VIS-019/020 en fase autorizada.

## M7 — preparación
- [ ] Renderizar páginas fuente de relés, señales, corte de ignición, bomba, BCM y motocicletas.
- [ ] Renderizar Word Parte III/IV/V/VI en rangos técnicos.
- [ ] Capturar web M7 a 360/390/768/1366 px y revisar imágenes/videos.


## M7 — cierre de evidencia visual QA-VIS-076
- [x] Renderizar 33 páginas HTML/PDF y 39 páginas Word de Partes III/IV/V/VI.
- [x] Capturar M7 web a 360/390/768/1366 px con cinco acordeones expandidos.
- [x] Verificar 53 imágenes, cero rotas, cero alt ausentes, un alt vacío decorativo, cero overflow y cero errores.
- [x] Registrar seis iframes (cuatro IDs únicos); capturas negras con enlaces alternativos, reproducción pendiente de verificación real.
- [x] Confirmar imágenes de relé general 12/24 V en M7 y cerrar la brecha heredada QA-VIS-072.
- [ ] Corregir solapamiento sticky y espacios verticales excesivos de galerías.

## M8 — preparación
- [ ] Renderizar páginas fuente 109–115 como contexto y capturar M8 web en cuatro viewports.
- [ ] Verificar trazabilidad de los procedimientos de diagnóstico, reclamos y revisión técnica.
- [ ] Contrastar referencias cruzadas con M4, M5, M6 y M7.


## M8 — cierre de evidencia visual QA-VIS-077
- [x] Renderizar PDF/HTML índices109–115 y capturar web a 360/390/768/1366 px.
- [x] Verificar cuatro acordeones, tres tablas, tres iconos decorativos, cero imágenes rotas, cero alt ausentes, cero overflow y cero errores.
- [x] Confirmar que la tabla principal tiene scroll horizontal con aviso visible en móvil.
- [x] Cotejar el capítulo X «Revisión por falla» y verificar límites de triage.
- [ ] Corregir el solapamiento sticky en móvil/tablet.

## M9 — QA-VIS-078 (cerrado)
- [x] Renderizar fuente PDF/HTML contextual y Word Parte VI/Parte VII.
- [x] Renderizar web M9 en cuatro viewports y expandir los cinco acordeones.
- [x] Confirmar 9.2 incompleto y sin desarrollo en Word consultado.
- [x] Verificar lista de modelos, desinstalación y reactivación.
- [x] Registrar omisión parcial del método del botón de pánico y solapamiento complementario M6/M9.

## M10 — QA-VIS-079 (cerrado)
- [x] Renderizar índices PDF/HTML contextuales 66–73 y 94–98.
- [x] Renderizar M10 web a 360/390/768/1366 px y expandir cinco acordeones.
- [x] Confirmar ausencia de imágenes y cero errores/overflow.
- [x] Registrar falta de fuente directa para fabricantes, glosario y control documental.

## M11 — QA-VIS-080 (cerrado)
- [x] Renderizar GPS Tracker ST.pdf y GPS Tracker ST.docx.
- [x] Renderizar M11 en 360/390/768/1366 px y expandir tres acordeones.
- [x] Verificar pinout, independencia, imágenes, orden de trabajo y pruebas con monitoreo.
- [x] Registrar diagrama incompleto en la etiqueta del pin 87a, secuencia literal \\n y superposición sticky.

## M12 — preparación
- [ ] Renderizar Dashcam_JC371_Manual_v2.pdf y .docx.
- [ ] Comparar 19 acordeones, 29 imágenes, diagramas, cableado, instalación y pruebas.
- [ ] Renderizar M12 en cuatro viewports con todos los acordeones expandidos.

## M12 — resultados de auditoría visual automatizada QA-VIS-088 (2026-12-07)
- [x] Renderizar Dashcam_JC371_Manual_v2.pdf (15 páginas) y .docx (16 páginas convertidas).
- [x] Comparar las 19 secciones/acordeones, las 29 referencias de imagen (28 archivos WebP únicos), tablas, diagramas, cableado, instalación y pruebas frente a las fuentes.
- [x] Renderizar M12 en 360/390/768/1366 px con los 19 acordeones expandidos.
- [x] Confirmar carga de las 29 referencias, cero imágenes rotas, cero alt ausentes/vacíos y cero overflow horizontal.
- [ ] Verificar ampliación manual de imágenes, navegación con teclado y axe; no se consideran ejecutadas por el render visual.
- [ ] Confirmar ubicación y montaje en entorno real autorizado; no se declara validada por esta auditoría.
- **Hallazgos:** QA-VIS-081–087 en la auditoría única. La aceptación Beta física sigue pendiente y no bloquea el cierre de la auditoría observacional.
- **Evidencia:** run 47946450268, artifact 16116716375 (SHA-256 8cf1462c565f5428f786b152caf6ab5869191cb1670870ce635a00a93c400f46).

## M12 — reejecución de QA tras corregir el nombre de capturas (2026-12-07)
- [x] Corregir el prefijo de archivos de evidencia para identificar M12 y no M11.
- [x] Reejecutar workflow: run 47948110709, job 147078795375, SUCCESS.
- [x] Confirmar cuatro capturas web M12 y cero fallos detectados.
- **Artefacto:** 16116703377, `qa-visual-render-m12-dashcam-2`, SHA-256 43b9ffb68e5672e690fac6a5cd4d4a3918e83d4f2b1931bae10734bcad12e2b1.
- La ampliación manual de imágenes, teclado/axe y aceptación en dispositivo físico continúan pendientes.

## M12 — ubicación de montaje pendiente de decisión técnica (2026-12-07)
- [ ] No validar ni marcar como aceptada una ubicación final mientras persista la contradicción fuente QA-VIS-090.
- [ ] Obtener decisión técnica/OEM sobre parte inferior central frente a parte superior central detrás del retrovisor.
- [ ] Después de resolverla, verificar instalación real, visibilidad de cámaras y ausencia de obstrucción del retrovisor/cámara 2 en el vehículo autorizado.


## M2 — MAN-CORR-C06, verificación focalizada posterior a la corrección textual
- [x] Cotejar el pie de la figura de temperatura con Parte VII DOCX ¶118–120: el requisito es «requiere un módulo adicional».
- [x] Corregir la leyenda para que no contradiga el párrafo de 2.3.6.
- [ ] Ejecutar job Chromium focalizado en 320/360/390/430/768/850/1024/1440 px; comprobar cuatro acordeones, seis galerías, 14 figuras, carga/alt, overflow, consistencia del pie y errores JS/consola.
- **Evidencia:** workflow QA visual del commit que incorpora `scripts/qa/m2-peripherals.cjs`; resultado pendiente al crear este registro.
- **Alcance:** el QA visual global previo terminó FAIL con 99 incidencias en 149 ejecuciones y no permite atribuirlas a M2 desde el log resumido. El job focalizado aporta aislamiento; no reemplaza la revisión visual ni declara PASS antes de su ejecución.

## M2 — MAN-CORR-C07, trazabilidad de configuración estándar
- [x] Revisar las siete partes DOCX y el HTML fuente convertido.
- [x] Delimitar coincidencias parciales: Parte IV ¶155 (solo botón de pánico), Parte I ¶318 (aislar conductores no utilizados), Parte III ¶213/220 (dimensionar longitud suficiente/adicional para el recorrido y conexiones definidas).
- [x] Registrar las tres instrucciones sin respaldo directo en `Auditoria_MAN-CORR-C07.md`.
- [x] Conservar el bloque sin cambios; no se recibió aprobación técnica.
- [ ] Obtener fuente técnica o aprobación escrita antes de modificar las instrucciones.


## M2 — cierre MAN-CORR-C06 (2026-12-08)
- [x] Corregir pie de figura de temperatura para coincidir con el requisito de módulo adicional (Parte VII ¶118–120).
- [x] QA Chromium focalizado 320/360/390/430/768/850/1024/1440: 8/8 PASS, 0 incidencias.
- [x] Cuatro acordeones expandidos; seis galerías; 14 figuras; 14 imágenes cargadas y con alt; cero overflow; cero errores JS/consola.
- [x] HTML5 run 47980716720 SUCCESS; navegación/teclado 230/230 PASS.
- [x] axe M2 0 violaciones en 390/1366; revisión manual de nodos incomplete color-contrast: 5.47:1 y 14.82:1.
- **Evidencia:** run 47980716636, artifact 16132575942.

## M2 — MAN-CORR-C08, offset del encabezado 2.3.6
- [x] Confirmar causa: el encabezado 2.3.6 no tenía ID y no recibía el scroll-margin-top móvil aplicado a objetivos identificados.
- [x] Añadir ID único y offset específico de 4.5rem dentro del breakpoint ≤850 px.
- [ ] Verificar con Chromium que el gap entre encabezado y botón sticky sea ≥8 px en seis anchos móviles/tablet.
- **Respaldo CSS previo:** blob 377129f57d2c64446cc270e485e0dae5cb69dfd4.
- **Respaldo HTML previo:** blob 6b6ba36df8fa01ee4ec57d58b8f8d9c665364c98.


## M2 — MAN-CORR-C08, verificación geométrica del encabezado 2.3.6
- [x] QA Chromium PASS en 8/8 viewports; cero incidencias.
- [x] Gap del encabezado frente al botón sticky: 31–32 px en 320/360/390/430/768/850 px.
- [x] Control móvil oculto en 1024/1440 px.
- **Evidencia:** run 47981590596, artifact 16132737052.

## M1–M12 — MAN-CORR-C09, auditoría del offset sticky común
- [x] Identificar encabezados sin ID en M3/M4/M7/M8/M9/M11 y contrastar con hallazgos Beta QA-VIS-071/073/076/077/078/080.
- [x] Confirmar causa CSS común: scroll-margin-top no alcanza h2/h3/h4 sin ID.
- [ ] Extender el offset responsive a todos los encabezados h2/h3/h4 dentro de main.
- [ ] Verificar geometría Chromium de todos los encabezados afectados en 390/768 px; conservar C08 M2 PASS.


## M1–M12 — MAN-CORR-C09, implementación del offset sticky común
- [x] Extender scroll-margin-top de 4.5rem a h2/h3/h4 dentro de main en el breakpoint móvil/tablet.
- [x] Conservar el ID de M2 y retirar la regla CSS específica redundante.
- [x] Añadir prueba Chromium que recorre encabezados de M3/M4/M7/M8/M9/M11 a 390/768 px.
- [ ] Obtener resultado Chromium; todos los encabezados deben mantener gap ≥8 px frente al botón sticky.


## MAN-CORR-C09 — resultado parcial y repetición de QA
- [x] Recorrer 284 encabezados de M3/M4/M7/M8/M9/M11 en 390/768 px; todos con gap mínimo 31 px.
- [x] Identificar dos avisos `compute-pressure` procedentes de reproductores YouTube en M7, ajenos a la página principal.
- [x] Ajustar el reporte para conservarlos como avisos externos documentados; los demás errores siguen siendo bloqueantes.
- [ ] Repetir Chromium y confirmar PASS sin incidencias de la página principal.


## M11 — MAN-CORR-C10, ST-907
- [x] Comparar pinout web con la capa de texto de GPS Tracker ST.pdf p.1 y extracción DOCX.
- [x] Complementar alt y pie de figura para identificar pin 87a como cable azul; la fuente no especifica su uso en ese punto.
- [x] Corregir la secuencia literal `\n` entre el párrafo y la figura.
- [ ] Confirmar con ficha OEM/responsable técnico si pin 87a debe permanecer sin uso; no modificar esa instrucción sin aprobación.
- [ ] Ejecutar QA Chromium M11 y HTML5 posterior al cambio.


## MAN-CORR-C09 — ampliación de prueba de títulos principales
- [x] Detectar h1 M11 superpuesto: botón sticky top 8/bottom 56 px, h1 top 16/bottom 72 px.
- [x] Incluir h1 de header y main en el offset responsive de 4.5rem.
- [x] Ampliar prueba a M1–M12 y encabezados h1/h2/h3/h4 en 390/768 px.
- [x] Hacer que QA visual M11 falle ante focus.overlap=true y activar workflow ante cambios CSS.
- [ ] Ejecutar QA ampliado; todos los títulos deben quedar ≥8 px debajo del botón.


## MAN-CORR-C09 — cierre de offset sticky h1–h4 (2026-12-08)
- [x] QA Chromium M1–M12 en 390/768 px: 24 páginas, 448 encabezados, 0 incidencias, 0 avisos externos.
- [x] Gap mínimo 31 px en todos los encabezados h1/h2/h3/h4 frente al botón sticky.
- [x] Render M11: focus.overlap=false en 360/390/768/1366; tres imágenes cargadas, cero rotas/alt ausentes, cero overflow y errores.
- [x] HTML5 PASS; CSS conformance PASS; navegación 230/230 PASS; QA M2 focalizado PASS.
- **Evidencia sticky:** artifact 16133677196. **Evidencia M11:** artifact 16134895107.

## MAN-CORR-C10 — cierre descriptivo/HTML ST-907
- [x] Alt y figcaption identifican pin 87a como cable azul conforme a GPS Tracker ST.pdf p.1.
- [x] Literal `\n` eliminado.
- [x] QA M11 4/4 viewports PASS; tres imágenes cargadas, cero rotas, cero alt ausentes, cero overflow, cero errores JS/consola.
- [x] QA sticky verifica fila 87a Azul y ausencia del literal.
- [ ] BLK-006: confirmar técnicamente si pin87a debe permanecer sin uso. No cambiar la advertencia hasta aprobación.


## M12 — MAN-CORR-C11, correcciones estructurales y visuales
- [x] Reubicar encabezados 01–06 junto a sus secciones y colocar tabla de parámetros bajo 03 / Información de operación.
- [x] Diferenciar patrones LED rojo, verde, azul y blanco según PDF p.3.
- [x] Retirar duplicación de marcadores en pasos 1–3; conservar numeración de fotografías.
- [x] Agrupar fotos de pasos 1 y 3 en pares horizontales en tablet/escritorio y verticales en móvil.
- [x] Eliminar captura celular duplicada y texto OCR; reagrupar equipo + captura con marco y alt/captions; limitar captura a 340 px.
- [x] Reubicar encabezado 4.7 después de 4.6.
- [ ] Ejecutar QA Chromium 390/768/1366 y revisar capturas.


## MAN-CORR-C11 — diagnóstico de primera ejecución
- [x] Orden de secciones/tabla, secuencia 4.6/4.7, duplicados, pares, figura celular, límite 340 px, imágenes/alt y overflow PASS en 390/768/1366.
- [x] Identificar error del selector QA: aria-label en el div contenedor, no en table; corregido el selector sin modificar contenido.
- [ ] Repetir Chromium y confirmar tabla LED Rojo/Verde/Azul/Blanco.
# Lista de pruebas Beta — Manual Técnico GPS

**Propósito:** validar el manual desplegado en su entorno real. Esta lista es seguimiento posterior al despliegue y no bloquea la implementación, Code Review ni QA automatizado en Chromium.

## Antes de iniciar
- [ ] Confirmar URL y versión/commit desplegado.
- [ ] Registrar navegador, sistema operativo y dispositivo.
- [ ] Guardar fecha, responsable y evidencia de cada incidencia.

## Presentación y responsive
- [ ] Portada y navegación en móvil (360 y 390 px).
- [ ] MAN-UX-011: confirmar que «Manual de capacitación» queda en una línea y «Técnica» en segunda, centradas, sin recorte ni overflow a 360/390 px.
- [ ] Portada y navegación en tablet (768 px).
- [ ] MAN-UX-010/011: confirmar las dos líneas centradas del título y la presentación compacta de la portada a 768/1366 px.
- [ ] M1–M12 en escritorio (1440 px).
- [ ] M1–M12: comprobar en 320, 360, 390, 430, 768, 850, 1024 y 1440 px; repetir orientación vertical/horizontal y zoom en dispositivos físicos.
- [ ] Comprobar que no exista desplazamiento horizontal inesperado.
- [ ] Revisar alineación de títulos, párrafos, tarjetas, tablas, avisos e imágenes.
- [ ] Confirmar que diagramas, formularios e infografías se puedan leer y ampliar cuando corresponda.
- [ ] Confirmar que no haya imágenes rotas, recortes ni superposiciones.
- [ ] M11: abrir el manual desplegado en un navegador real y confirmar que la figura local del arnés ST-907 cargan en móvil y escritorio; comprobar zoom, proporción y ausencia de overflow horizontal.

## Navegación y operación
- [ ] Abrir cada módulo desde la portada.
- [ ] Probar índice, enlaces internos, enlaces profundos y retorno al inicio.
- [ ] Abrir/cerrar acordeones en móvil y escritorio.
- [ ] Verificar botones, enlaces y estados activos.
- [ ] Recorrer controles con teclado y comprobar foco visible.
- [ ] Revisar que el contenido no quede oculto tras el panel móvil.

## Contenido y medios
- [ ] M7: confirmar que los cuatro videos externos (Sleep Mode, bomba de combustible — método tradicional y tipo ignición, y motocicletas) cargan y reproducen el contenido esperado; registrar pantallas negras, errores o restricciones de acceso.
- [ ] Confirmar que cada imagen corresponde al paso o explicación junto a la que aparece.
- [ ] M2 §Serie GV300: confirmar que las vistas «IMAGEN 1» y «IMAGEN 2» aparecen antes de «IMAGEN 3» y que las figuras se leen completas.
- [ ] M11: confirmar que no hay visor PDF, iframe, embed, object ni enlace al PDF fuente en la interfaz.
- [ ] Revisar que los avisos críticos e importantes estén presentes y sean legibles.
- [ ] Comprobar títulos, numeración, tablas y pies de figura.
- [ ] Registrar cualquier discrepancia con módulo, sección y captura.

## Registro de resultados
- [ ] Clasificar cada hallazgo como bloqueante, importante o menor.
- [ ] Adjuntar captura y pasos para reproducir.
- [ ] No ejecutar procedimientos eléctricos del manual como parte de la prueba visual.
- [ ] Registrar resultados y crear tareas correctivas independientes.

**Criterio:** la ausencia de ejecución Beta no detiene el desarrollo. Las correcciones de seguridad que requieran fuente OEM/aprobación técnica conservan su propio estado y no bloquean tareas independientes.


## Accesibilidad manual post-despliegue
- [ ] M3: comprobar con lector de pantalla el orden de lectura de los datos de recepción, la advertencia ante discrepancias y las indicaciones Neutral/P; verificar foco y lectura de encabezados.
- [ ] M8 y M10: recorrer las tablas con teclado y lector de pantalla; comprobar asociación de encabezados, lectura de celdas y desplazamiento horizontal sin pérdida de foco.
- [ ] M7: revisar manualmente los reproductores externos que axe marca como incomplete y confirmar carga/reproducción de los cuatro videos.


## M11 — referencia visual ST-907 sin visor PDF
- [x] Confirmar estáticamente que la figura local del arnés existe en el repositorio y que M11 la referencia con alt y figcaption descriptivos; la tabla de pines también está presente.
- [x] Confirmar estáticamente que M11 no contiene visor PDF, iframe ni enlace al PDF fuente (no sustituye la prueba visual desplegada).
- [ ] Confirmar en navegador real que la figura aparece en móvil y escritorio.
- [ ] Ampliar la figura y comprobar legibilidad de las referencias, proporción y ausencia de recorte.
- [ ] Revisar la tabla de pines y registrar navegador, dispositivo, resolución, fecha y evidencia..


## M12 — Dashcam JC371
- [ ] Revisar texto, tablas e imágenes frente al DOCX y PDF fuente.
- [ ] Verificar carga y ampliación de imágenes en 360/390/768/1366 px.
- [ ] Verificar navegación, teclado, axe y ausencia de visor PDF.
- [ ] Validar ubicación de montaje antes de presentarla como definitiva.


## M12 — Dashcam JC371
- [ ] Comparar las 18 secciones HTML con el DOCX y el PDF de 15 páginas.
- [ ] Revisar las 29 figuras y sus 28 imágenes WebP únicas en el contexto correcto.
- [ ] Verificar carga y ampliación de imágenes en 360/390/768/1366 px.
- [ ] Verificar navegación, teclado, axe y ausencia de visor/enlace PDF.
- [ ] Confirmar que la ubicación controvertida no se presenta como definitiva.


## MAN-SOURCE-EXTRACT-SEPARATION-001 — extracción PDF/Word
- [ ] Confirmar que ninguna página PDF completa se publique como imagen.
- [ ] Comprobar extracción textual de PDF nativo y PDF escaneado mediante OCR.
- [ ] Comprobar que diagramas, iconos y señalizaciones se extraen como figuras independientes y conservan su texto integrado.
- [ ] Verificar orden de párrafos, tablas e imágenes en DOCX frente al documento original.
- [ ] Confirmar que cada imagen aparece junto a su explicación y que no existen notas de procedencia/editoriales en el contenido visible.
- [ ] Revisar carga, proporción, nitidez y ampliación a 360/390/768/1366 px.


## Resultados automatizados — MAN-SOURCE-EXTRACT-SEPARATION-001 (2026-12-03)

| Verificación | Resultado |
|---|---|
| Extracción PDF/Word y self-test | PASS |
| Cero páginas completas en artefactos | PASS |
| Orden DOCX párrafo/tabla/imagen | PASS |
| Responsive, 71 ejecuciones | PASS, 0 fallos |
| Overflow horizontal | 0 |
| Imágenes rotas | 0 |
| Imágenes sin alt | 0 |
| Navegación y teclado | PASS |
| Axe-core WCAG | Job SUCCESS; 1 violación moderada landmark-unique en M12, corrección en curso |
| Revisión manual en dispositivos físicos | Pendiente; no simulada |

M11 ST-907: dos imágenes WebP canónicas, sin duplicados; capturas revisadas a 390 y 1366 px. M12 JC371: 29 referencias y 28 WebP únicos; diagramas con rótulos conservados y capturas revisadas a 390 y 1366 px.


## M5 — herramientas, lote 2D
- [ ] Confirmar que la indicación del cúter orienta la hoja en dirección opuesta al cuerpo y al cableado interno.
- [ ] Verificar lectura y presentación de la sección en móvil y escritorio.

- [ ] M5: verificar que las precauciones de la remachadora describen las fallas por crimpeado incorrecto y la protección frente a humedad, vibración y corrosión.

- [ ] M2: comprobar en la versión física del GV300 la numeración, colores y funciones de los pines 4, 5, 7, 12, 15 y 16 contra la etiqueta/ficha de la revisión instalada.
- [ ] M2: confirmar que la nota aclara que las entradas/salidas programables no se conectan sin validar su configuración y que los cables no utilizados quedan aislados.

- [ ] M12: comprobar con lector de pantalla que las regiones de identificación, estados LED, accesorios y especificaciones se distinguen por sus nombres accesibles.


## Resultados automatizados — extracción y QA (2026-12-04, commit b92c3dd)
| Verificación | Resultado |
|---|---|
| Extracción PDF/DOCX, mapa e integradores M3/M5/M7/M11/M12/M4 | PASS — run 47254852055 |
| Auditoría de paridad Word→HTML | PASS — run 47254852055 |
| Navegación y teclado M1–M12 | PASS — run 47254852071 |
| Responsive Chromium | PASS — run 47254852071 |
| Axe-core WCAG M1–M12 | Job SUCCESS — run 47254852071; revisar informe y resultados incomplete, no equivale a cero hallazgos |
| Beta en dispositivos físicos y lector de pantalla | Pendiente; no simulada |

Artefactos publicados: fuentes-extraidas, fuentes-texto-trazabilidad, qa-visual-manual-137, qa-navigation-manual-137 y qa-accessibility-manual-137.


## M5 — coherencia de herramientas de desmontaje
- [ ] Confirmar en móvil y escritorio que la indicación de desarmadores reserva la herramienta plana a tapas/puntos de fijación compatibles y recomienda herramientas plásticas para clips de presión.


## QA automatizada — autoavance de acordeones (2026-12-05)
- Commit validado: 4c8484958c338dd66a895e7657965647e4232a17.
- HTML5 run 47485788240: SUCCESS; 154 mensajes informativos, 0 errores; node --check de JS PASS; CSS tinycss2 0 errores.
- Chromium run 47485788227: navegación/teclado 213/213 PASS; responsive 136/136 PASS, 0 incidencias; axe 26 escaneos, 0 violaciones y 0 críticas/serias, REVIEW por incomplete.
- Casos añadidos: no apertura al clic, autoavance al final, no cascada, scroll ascendente, cierre manual, hash directo, conservación de foco/hash y PageDown.
- Las pruebas físicas en vehículos, lectores de pantalla reales y validación en dispositivos GPS quedan como pruebas Beta manuales; no se marcan como realizadas por CI.


## M4 — verificación final y evidencias por servicio
- [ ] §4.4.2: comprobar que la indicación de verificar los LED remite a la documentación del modelo y la configuración del servicio; no presenta colores ni secuencias universales.
- [ ] §4.4.6: confirmar que la solicitud de pruebas y el envío de evidencias se describen mediante canales internos autorizados y destinatarios correspondientes.
- [ ] §4.4.7: comprobar que la lista Tracklink se distingue de la lista ControlCar y que ambas remiten al formulario vigente.
- [ ] Confirmar que el manual no publica IMEI/SIM reales, formularios completados, fotos de vehículos ni ubicaciones precisas del GPS o del botón de pánico.
- [ ] Verificar que las evidencias operativas reales se conservan únicamente en el sistema interno aprobado con acceso restringido. No usar datos reales ni fotografías sensibles en la prueba pública.


## QA automatizada — portada y secuencias visuales (2026-12-05, commit `3db59fae5f5de79bc38a9d251189adcbfa6272da`)
| Verificación | Resultado |
|---|---|
| HTML5 | SUCCESS — run 47526513685 |
| CSS | SUCCESS — run 47526513718 |
| Navegación/teclado | PASS — 230/230, run 47526513791 |
| Responsive Chromium | PASS — 136/136, 0 incidencias, run 47526513791 |
| axe-core | 28 escaneos, 0 violaciones y 0 hallazgos críticos/serios; REVIEW por comprobaciones incomplete |
| GitHub Pages build/deploy | SUCCESS — run 47526513015 |

Capturas finales: artifact `qa-navigation-manual-207.zip`, ID `15935029682` (`index-360.png`, `index-768.png`, `index-1366.png`). La inspección física en dispositivos reales y lector de pantalla sigue pendiente; CI no se considera sustituto de Beta.


## QA automatizada — matriz responsive de ocho anchos (2026-12-05, commit `da77eec631fd5f0bf815149af7db545bbef58a6f`)
| Verificación | Resultado |
|---|---|
| Responsive Chromium M1–M12 y M5 | PASS — 149 ejecuciones, 0 incidencias; run 47527518399 |
| Navegación/teclado | PASS — 230/230; run 47527518399 |
| axe-core | 28 escaneos, 0 violaciones/0 críticas-serias; REVIEW por incomplete |

La prueba física, orientación horizontal/vertical, zoom y lector de pantalla siguen pendientes; CI no sustituye Beta.


## Accesibilidad automatizada — transferencia de pendientes (2026-12-05)
- axe-core run `47541808858`: 28 escaneos, 0 violaciones, 0 críticas/serias; estado REVIEW.
- Revisión pendiente `color-contrast`: M10, M12, M2, M8 y prototipo editorial; 36 nodos agregados en anchos 390/1366. Las celdas/leyendas productivas de M2/M8/M10/M12 ya cuentan con medición runtime independiente (mínimo 13.57:1 en tablas y 14.82:1 en leyendas; sin centros cubiertos). El prototipo editorial queda pendiente de revisión visual manual.
- Revisión pendiente `frame-tested`: M7, 8 nodos en 390/1366; revisar reproductor externo cross-origin, nombre accesible, controles y carga. axe no puede inspeccionar su DOM interno.
- Mantener pendientes las pruebas con lector de pantalla real (M3, M7, M8 y M10) y dispositivos físicos. No marcar ejecutadas por resultados de CI.


## Seguimiento de accesibilidad — cierre de ejecución CI (2026-12-05)
| Verificación | Resultado |
|---|---|
| axe-core | SUCCESS — 28 escaneos, 0 violaciones, 0 críticas/serias; REVIEW por incomplete, run 47541808858 |
| Navegación y teclado | SUCCESS, job 145741521361 |
| Responsive Chromium | SUCCESS, job 145741521405 |
| GitHub Pages build/deploy | SUCCESS, run 47542200843 |
| Lector de pantalla real M3/M7/M8/M10 | Pendiente; no ejecutado por CI |
| Reproductor externo M7 (nombre accesible, controles y carga) | Pendiente de revisión manual; iframe cross-origin |
| Prototipo editorial: revisión visual de contraste | Pendiente de revisión manual |
| Pruebas físicas, orientación, zoom y uso real | Pendiente; no simuladas |

El resultado automatizado no equivale a conformidad WCAG global ni sustituye la aceptación Beta manual.


## M11 — reconciliación de prueba Beta ST-907 (2026-12-05)
- [ ] Verificar en navegador real que la figura local del arnés ST-907 carga correctamente, conserva proporción y permite leer las referencias en móvil y escritorio.
- [ ] Comprobar la continuidad visual del contenido M11, la tabla de pines y el pie/alternativo de la figura.
- [x] Auditoría estática: confirmar que M11 ya no contiene visor PDF/iframe; commit histórico de retirada `4063dceb7fcea7e2af7fe5077b604acb8c37a153`.
- Nota: se elimina de esta lista la comprobación de renderizado de dos PDF embebidos porque esos visores ya no existen en el HTML vigente. La comprobación real de figura/dispositivo sigue pendiente y no se marca como ejecutada por CI.


## Parte VII — reconciliación Beta posterior a lotes 21–24
- [ ] M4 §4.4.1: verificar comunicación, GNSS y cada periférico instalado, registrando correcto/con incidencia/no aplicable.
- [ ] M4 §§4.4.2–4.4.4: comprobar tendido del arnés, fijación, ausencia de tensión/rozamiento, conectores y reinstalación de paneles/mecanismos.
- [ ] M9 §§9.4–9.5: revisar navegación y lectura de desinstalación/reactivación; no utilizar datos reales IMEI/SIM ni fotografías sensibles en evidencia pública.
- [ ] M8 §8.4.5: confirmar que la advertencia de autodescarga no se interpreta como autorización para desconectar una batería instalada sin procedimiento OEM.


## M4 — criterio de aceptación de instalación en norma
- [ ] Confirmar que M4 §4.4.8 reúne seguridad, electricidad, arnés, componentes, integridad física, pruebas, documentación y limpieza.
- [ ] Verificar que una prueba obligatoria pendiente, falla sin corregir o documentación incompleta impide declarar la instalación aprobada.
- [ ] Comprobar en navegador real que el nuevo apartado 4.4.8 aparece en el acordeón correcto y mantiene lectura en móvil/escritorio.


## M8 — diagnóstico de no-arranque posterior a bloqueo
- [ ] Confirmar que el flujo indica detener nuevas pruebas y mantener el vehículo detenido en lugar seguro.
- [ ] Verificar que la identificación de fusible/relé remite al manual y diagrama OEM, sin asignaciones universales.
- [ ] Confirmar que solo se permite fusible del mismo tipo/amperaje y que no se sugieren puentes ni inversión de terminales.
- [ ] Comprobar que el caso se escala cuando la falla persiste o no se identifica el circuito.


## PDF — revisión de cobertura 63–115
- [ ] M7 §7.5: revisar en navegador la sección de localización de bomba/ignición y sus ejemplos específicos.
- [ ] M9 §9.1/9.3: verificar restricciones de vehículos y motocross 2T; confirmar que GPS Móvil aparece como alternativa cuando corresponde.
- [ ] M4 §§4.4.1–4.4.8: ejecutar checklist de pruebas, Monitoreo, tendido, paneles y aceptación en un vehículo de prueba autorizado.
- [ ] M8 §§8.2–8.4: revisar los flujos de no ubicación, no-arranque, movimiento falso, botón de pánico y batería.
- [ ] Medios: confirmar procedencia y variante de image15–17/image31; no incorporar imágenes con marca de agua ni diagramas genéricos de pinout.


## M1 — precisión GNSS y glosario (2026-12-05)
- [x] Revisión estática: M1 distingue GNSS/constelaciones, trilateración y comunicación móvil GSM/LTE.
- [x] Revisión estática: A-GPS se presenta como asistencia y no como sustituto de las señales satelitales.
- [ ] Revisar la legibilidad y el desplazamiento de las siete nuevas entradas del glosario en móvil y escritorio.
- [x] Revisión estática: IMEI e ICCID se definen como identificadores y su uso/registro se limita a canales o sistemas corporativos autorizados.
- Nota: los checks marcados corresponden al contenido HTML; la presentación y el desplazamiento siguen pendientes de Beta real.

## M2 — capacidades y conectores GV58LAU/GV75W (2026-12-05)
- [x] Revisión estática: las cuatro áreas funcionales se describen como capacidades posibles dependientes del modelo, accesorios, configuración y servicio.
- [x] Revisión estática: ante holgura, daño o falso contacto del GV75W, se indica suspender la instalación y solicitar un conector/arnés compatible; se prohíben empalmes directos como solución general.
- [x] Revisión estática: GV58LAU remite a la etiqueta/ficha técnica de la revisión instalada y descarta una secuencia universal basada solo en color.
- [ ] Verificar presentación responsive de los nuevos párrafos y listas en M2.


## M5 — multímetro digital y medición de corriente (2026-12-05)
- [x] Revisión estática: resistencia/continuidad se realizan solo con circuito desenergizado y aislado según el procedimiento del fabricante.
- [x] Revisión estática: la corriente se mide en serie; se prohíbe conectar el amperímetro en paralelo con la batería.
- [x] Revisión estática: se explican borne de corriente, límite del instrumento, fusible interno, rango inicial y exclusión de corrientes elevadas de arranque.
- [x] Revisión estática: al terminar, se indica desenergizar, retirar el instrumento y devolver la punta roja al borne de voltaje/resistencia.
- [ ] Verificar el procedimiento en práctica supervisada con un multímetro real; no se simula la prueba.


## M7 — medios originales de bomba e ignición
- [x] Integrar image15 (Ford Territory 2025, RY02), image16 (Ford Territory 2025, F29 10 A) e image31 (Honda Africa Twin 2022, FUEL PUMP 10 A) desde los medios originales, sin recreación.
- [x] Revisión estática de HTML: las tres figuras tienen texto alternativo, pie descriptivo y carga diferida; los pies conservan modelo/año y los valores fuente.
- [x] Confirmar estáticamente que image17 no se publica como figura y que su correspondencia exacta sigue pendiente.
- [x] Confirmar que el texto limita números, amperajes y ubicación a los modelos/años documentados y remite a verificación OEM.
- [ ] En navegador real, comprobar carga, proporción, legibilidad, recorte, pies y responsive en móvil/escritorio.


## M7 — lectura guiada de las referencias OEM (2026-12-05)
- [ ] En navegador, comprobar que las dos figuras Ford aparecen inmediatamente después del ejemplo Ford y que los cuatro pasos de lectura se entienden en móvil/escritorio.
- [ ] Confirmar que la figura Honda aparece junto a la referencia EFI y que el texto limita FUEL PUMP 10 A a Africa Twin 2022.
- [ ] Verificar carga, proporción, legibilidad y texto alternativo de las tres imágenes WebP.
- [x] Revisión estática: image17 no se presenta como figura y no se sugieren pruebas de corte, puentes ni pinouts universales.


## Reconciliación estática M7 — 2026-12-05
- Se marcan como verificadas únicamente las condiciones observables en el repositorio: rutas y figuras, alt, pies, carga diferida, límites de modelo/año y ausencia de publicación de image17.
- Las comprobaciones de carga real, proporción renderizada, legibilidad, recorte y responsive en navegador/dispositivos siguen sin marcar y requieren aceptación Beta real.


## Reconciliación estática M11 — 2026-12-05
- La figura `imagen st907_referencia_arnes2.png` está presente (blob `e8e377577aaefe415655c080b823f43d1dadead9`) y su HTML contiene alt y pie. La sección conserva la tabla de pines; no hay referencias PDF ni iframe.
- La verificación de carga en navegador, zoom, legibilidad, proporción y responsive continúa pendiente de Beta manual.


## Reconciliación estática M1/M2/M5 — 2026-12-05
- Se comprobaron los criterios textuales de GNSS/glosario, conectores GV58LAU/GV75W y uso seguro del multímetro directamente en los HTML vigentes.
- Las comprobaciones de lectura, desplazamiento, responsive y práctica con multímetro real permanecen abiertas. No se declara aceptación Beta visual ni práctica.


## M3 — aseguramiento del área de trabajo (revisión estática 2026-12-05)
- [x] Confirmar en HTML que M3 §3.1.3 contiene preparación/delimitación del área y condiciones de acceso despejado.
- [x] Confirmar que aparecen cinco verificaciones previas y la figura local `m3_aseguramiento_area_trabajo.webp` con texto alternativo.
- [ ] Cotejar los cinco criterios y la secuencia contra el documento DOCX fuente; la presencia en HTML no demuestra paridad completa.
- [ ] Validar la comprensión y aplicación de los criterios en un área de trabajo real, además de la presentación visual en móvil/escritorio.
- Nota: las marcas [x] corresponden exclusivamente a inspección estática del HTML, no a aceptación Beta práctica.


## M2 — unidades descontinuadas (2026-12-05)
- [x] Revisión estática: la definición contempla tanto el retiro de suministro para nuevas instalaciones como la obsolescencia de tecnología de comunicación, con 2G/apagón tecnológico como ejemplo contextual.
- [x] Revisión estática: se conserva el flujo de reemplazo por modelo vigente y reporte a Central de Monitoreo y a un superior ante fallas de comunicación, reinicios o daño físico.
- [ ] Confirmar en revisión editorial que el ejemplo de redes 2G se interpreta como caso contextual y no como regla universal de compatibilidad.
- Nota: las marcas [x] reflejan el texto del HTML y su comparación con la fuente; no constituyen prueba de operación de equipos ni aceptación Beta visual.


## M2 — guía de conexión rápida GV300 (2026-12-05)
- [x] Revisión estática: el texto indica comparar el arnés con la infografía lateral de la unidad antes de energizar.
- [x] Revisión estática: la comprobación queda condicionada a etiqueta y ficha técnica de la variante/revisión exactas; los conductores no utilizados deben aislarse individualmente.
- [ ] En una instalación de prueba autorizada, confirmar que el técnico identifica el arnés y consulta la documentación OEM de la unidad real antes de energizar; no usar pinouts genéricos.
- Nota: las marcas [x] reflejan presencia y alcance del texto HTML, no validación eléctrica de conexiones.


## M3 — aproximación inicial con el cliente (2026-12-05)
- [x] Revisión estática: M3 §3.1.4 contempla atención en taller y domicilio, saludo cordial, presentación del técnico y solicitud de llaves/control.
- [x] Revisión estática: se solicita documentación vehicular para confirmar los datos antes de continuar con la inspección.
- [ ] Comparar la infografía fuente de Parte II con la figura web y confirmar que no se omite ningún paso visual.
- [ ] Validar la secuencia en una recepción real supervisada y revisar su lectura en móvil/escritorio.
- Nota: las marcas [x] confirman solo presencia del texto HTML, no ejecución de recepción real.


## M3 — procedimiento de encendido y registro de testigos (2026-12-05)
- [x] Revisión estática: el procedimiento diferencia llave mecánica y Smart Key.
- [x] Revisión estática: para Smart Key, la activación de ignición/arranque remite a instrucciones OEM y evita fijar una secuencia universal de pulsaciones.
- [x] Revisión estática: se indica registrar en la hoja de trabajo los testigos que permanezcan encendidos después del arranque.
- [ ] Validar la secuencia con modelos de vehículo de prueba autorizados y confirmar que el procedimiento OEM se sigue correctamente.
- Nota: las marcas [x] verifican texto HTML; no representan arranque real ni aceptación Beta de vehículo.


## M3 — voltaje y verificación del sistema de baterías (2026-12-05)
- [x] Revisión estática: el contenido distingue sistemas de 12/24 V y explica configuraciones de baterías en serie/paralelo.
- [x] Revisión estática: la tensión se confirma con instrumento/documentación; no se recomienda inferirla por el brillo de un probador de línea.
- [x] Revisión estática: se incorpora la regla de no desconectar la batería durante la instalación y se limita el ejemplo Honda; no se indica conducir el vehículo para apagar testigos.
- [ ] Validar el flujo con un vehículo de prueba y responsable autorizado, sin desconectar batería ni ejecutar procedimientos no autorizados.
- Nota: las marcas [x] confirman contenido HTML; la práctica de campo permanece pendiente.


## M4 — higiene y limpieza durante/después de instalación (2026-12-05)
- [x] Revisión estática: el apartado 4.4.5 incluye protección de superficies, guantes cuando corresponda, orden de herramientas y retiro inmediato de residuos.
- [x] Revisión estática: incluye limpieza final, revisión de tablero/puertas/asientos/alfombras/consola, retiro de adhesivos ajenos a la instalación y checklist de entrega.
- [ ] Verificar en una instalación supervisada que el vehículo se entrega limpio, sin herramientas/residuos y con superficies en condición equivalente a la inicial.
- Nota: las marcas [x] confirman presencia del contenido en HTML, no una inspección física de vehículo.


## M5 — identificación de coaxial, fibra óptica y conductores comunes (2026-12-05)
- [x] Revisión estática: el contenido diferencia estructura y características de cables coaxiales, fibra óptica y conductores eléctricos comunes.
- [x] Revisión estática: se advierte sobre cables de sensores trenzados, circuitos SRS/airbag y líneas sensibles; no se recomienda cortar ni probar conductores desconocidos.
- [ ] Verificar la legibilidad de la figura comparativa en móvil/escritorio y validar el reconocimiento de conductores con práctica supervisada, sin intervenir líneas sensibles.
- Nota: las marcas [x] confirman presencia de contenido y advertencias en HTML, no una prueba práctica.


## M6 — desmontaje de paneles y almacenamiento de piezas (2026-12-05)
- [x] Revisión estática: se indican herramientas plásticas, localización de tornillos/retenciones ocultas y aplicación gradual de fuerza.
- [x] Revisión estática: se indica apagar el vehículo antes de desconectar periféricos, revisar seguros/orientación y no tirar de cables.
- [x] Revisión estática: se contempla proteger superficies, fotografiar conectores cuando sea necesario, ordenar piezas y reportar daños accidentales al superior.
- [ ] Validar el procedimiento en vehículo de prueba autorizado, incluyendo clips/fijaciones específicos del modelo y almacenamiento de piezas.
- Nota: no se recomienda aplicar lubricantes en clips sin validación de compatibilidad; las marcas [x] son verificaciones del HTML, no práctica de desmontaje.


## M3 — aseguramiento del área de trabajo / figura fuente image16 (2026-12-05)
- [ ] Confirmar que el workflow publica el artifact selectivo `parte-ii-image16-selectiva`.
- [ ] Verificar SHA-256 `61bbbe5d18d6e31b8d20f9fed98c3b05b566862716d0fbc34e9e651282433cad` y tamaño 1,751,641 bytes del PNG extraído.
- [ ] Comparar visualmente la figura fuente con `m3_aseguramiento_area_trabajo.webp`; registrar diferencias de contenido, no solo de formato/compresión.
- [ ] Confirmar que los cinco criterios textuales de M3 reflejan la figura sin omisiones ni añadidos.
- Nota: no se declara equivalencia visual hasta inspeccionar ambos recursos reales.


### M3 — aseguramiento del área de trabajo / figura fuente image16 (2026-12-05)
- [x] Extraer selectivamente el PNG fuente mediante workflow CI y verificar SHA-256/tamaño.
- [x] Comparar visualmente el PNG original con el WebP publicado: cinco bloques, textos, iconos, fotografías, marca y orden coincidentes; sin omisiones/añadidos detectados.
- [ ] Validar la comprensión y aplicación de los criterios en un área de trabajo real.
- [ ] Revisar presentación responsive en navegador/dispositivos móvil y escritorio.
- Nota: la comparación de archivos no equivale a aceptación práctica ni Beta responsive.


### M7 — fotografía de fusilera image17 Parte V
- [ ] Ejecutar extracción selectiva y verificar SHA-256/tamaño de image17.png.
- [ ] Revisar visualmente caja, etiquetas y elementos identificables frente al contexto fuente Ford Territory 2025.
- [ ] Confirmar si la variante fotografiada coincide con tabla image15 y esquema image16; si no es demostrable, mantener excluida.
- [ ] Si se aprueba su integración en una tarea separada, revisar presentación responsive en móvil/escritorio.
- Nota: no inferir compatibilidad ni publicar una correspondencia OEM que la imagen no demuestre.


### M7 — fotografía de fusilera image17 Parte V
- [x] Extraer selectivamente image17 y verificar SHA-256/tamaño.
- [x] Revisar la fotografía: caja de fusibles/relés y flecha naranja visibles.
- [x] Evaluar correspondencia con image15/image16: no se identifica de forma legible modelo, variante o referencia de caja; no queda demostrada la correspondencia exacta.
- [x] Decisión Beta/documental: mantener la imagen excluida; no publicar por inferencia.
- [ ] Reconsiderar únicamente si se obtiene evidencia OEM que identifique la variante y confirme la correspondencia.


### M3 §3.1.5 — cotejo de figura fuente Parte II V.4
- [x] Extraer image17 de Parte II y verificar SHA-256/tamaño (run `47562891291`, artifact `15951076975`).
- [x] Comparar PNG original con WebP M3: título, objetivo, ilustración, ocho componentes, pertenencias y registro fotográfico coincidentes.
- [x] Separar la lectura OCR adyacente de los pasos de encendido; no pertenecen a la imagen V.4.
- [x] Decisión: conservar el recurso actual; sin cambios productivos.
- [ ] Revisar presentación responsive y comprensión en Beta real.
- Nota: cotejo de archivo completado; no equivale a aceptación práctica/dispositivo.


### M3 §3.1.6.1 — figura de confirmación de identidad del vehículo
- [ ] Extraer image15.png de Parte II y verificar SHA-256/tamaño.
- [ ] Comparar visualmente con m3_identificacion_vehiculo.webp: campos, textos, iconos, orden y datos de ejemplo.
- [ ] Confirmar que la figura no incorpora ni omite requisitos de identificación frente a la fuente.
- [ ] Registrar decisión y mantener datos de ejemplo sin tratarlos como datos reales.


### M3 §3.1.6.1 — identidad del vehículo (revisión fuente)
- [x] Ejecutar extracción selectiva y verificar tamaño/SHA-256 (run `47563230602`, artifact `15950883092`).
- [x] Confirmar los seis campos de la fuente: marca, modelo, color, año, placa y VIN.
- [x] Confirmar que M3 documenta comparación con orden/documentos y detención/registro/reporte de discrepancias antes de intervenir.
- [ ] Recuperar WebP destino y comparar visualmente textos, iconos, orden y datos de ejemplo.
- [ ] Revisar presentación responsive en Beta real.
- Nota: la cobertura semántica no sustituye cotejo visual ni aceptación práctica.


## Reconciliación pendiente — Parte II V.5 / M3 §3.1.6 (2026-12-05)
- Fuente: Parte II DOCX §§V.5, párrafos 239–245; siete figuras image18–image24 (WMF/PNG/JPEG/EMF).
- Destino: M3 §3.1.6, procedimiento de encendido.
- Extracción selectiva instrumentada con validación individual de tamaño/SHA-256; CI y cotejo pendientes.
- Criterio: respetar diferencias de sistemas de arranque, mantener Smart Key sujeto al fabricante y revisar procedencia/atribución antes de publicar medios.


### M3 §3.1.6 — procedimiento de encendido (Parte II V.5)
- [ ] Ejecutar extracción selectiva de image18–image24 y verificar tamaño/SHA-256 de cada original.
- [ ] Inspeccionar las cinco figuras del párrafo 239 y las dos del párrafo 245; convertir copias WMF/EMF solo para visualización.
- [ ] Comparar secuencia de llave mecánica, Smart Key, pedales y registro de testigos con M3.
- [ ] Revisar procedencia, marcas de agua y atribución de recursos.
- [ ] Confirmar que M3 no fija pulsaciones Smart Key ni aplica embrague a todos los vehículos.
- [ ] Revisar responsive y legibilidad en Beta real.


### M2 — GV58LAU / rango de alimentación (MAN-WORD-MIGRATION-002-GV58LAU-VOLTAGE-001)
- [x] Confirmar tabla fuente de Parte I y lista existente en M2.
- [x] Incorporar rango 8–32 V en el conductor rojo, con alcance limitado al bloque GV58LAU y verificación de etiqueta/ficha técnica.
- [x] Revisar diff: una frase añadida, sin cambios adyacentes.
- [ ] Revisar presentación visual en escritorio/móvil.
- [ ] Confirmar el rango contra la ficha técnica/etiqueta de la revisión exacta de la unidad; no declarar validación OEM hasta disponer de esa evidencia.


### M3 — Parte II V.6–V.8 / testigos y funciones eléctricas
- [x] Confirmar cobertura textual de testigos del tablero y registro de los que persisten tras el arranque.
- [x] Confirmar instrucción de revisar, comunicar y registrar anomalías eléctricas.
- [x] Confirmar revisión de funciones disponibles y figuras relacionadas en M3.
- [x] Identificar duplicados de medios por SHA-256 para evitar repetición.
- [ ] Comparar visualmente image25/image26/image27–image30 con los recursos publicados en M3.
- [ ] Revisar legibilidad y composición responsive en móvil/escritorio.



### M3 §3.1.6 — V.5 / revisión estática del procedimiento de encendido
- [x] Inspeccionar el bloque M3 de preparación, freno de estacionamiento, transmisión, llave mecánica, Smart Key y registro de testigos persistentes.
- [x] Confirmar que M3 no fija pulsaciones Smart Key universales ni exige embrague en todos los vehículos.
- [x] Registrar la discrepancia de la presentación derivada sin trasladarla al procedimiento normativo.
- [ ] Extraer y verificar image18–image24 desde el DOCX original.
- [ ] Comparar los siete medios originales con los recursos publicados en M3 y revisar procedencia/atribución.
- [ ] Revisar responsive en móvil y escritorio.
- Nota: la revisión estática no equivale a cotejo visual primario ni a prueba práctica.


### M3 — Parte II V.6–V.8 / inspección visual secundaria
- [x] Inspeccionar las diapositivas 9–10 de la presentación derivada como referencia secundaria.
- [x] Confirmar cobertura temática general de testigos y grupos de funciones con texto/alt de M3.
- [ ] Cotejar image25/image26/image27–image30 del DOCX original contra assets M3.
- [ ] Resolver cualquier diferencia de agrupación solo con la fuente DOCX primaria.
- [ ] Revisar legibilidad y composición responsive en móvil/escritorio.
- Nota: no declarar equivalencia exacta por comparación con la presentación derivada.



### M3 §3.1.6.1 — identidad del vehículo / revisión secundaria
- [x] Inspeccionar la diapositiva 4 de la presentación derivada y confirmar los seis campos de identificación.
- [x] Confirmar cobertura textual en M3: marca, modelo, color, año, placa y VIN.
- [x] Confirmar regla de detener, registrar y reportar discrepancias antes de intervenir.
- [ ] Recuperar image15.png del DOCX original y validar tamaño/SHA-256.
- [ ] Comparar el PNG original con `m3_identificacion_vehiculo.webp`: textos, iconos, orden, composición y datos ilustrativos.
- [ ] Revisar responsive móvil/escritorio.
- Nota: la presentación derivada solo aporta referencia secundaria; no prueba paridad del original.



### M3 §3.1.6.1 — identidad del vehículo / cotejo primario
- [x] Recuperar artifact selectivo `15950883092` y verificar PNG original.
- [x] Confirmar tamaño, dimensiones y SHA-256.
- [x] Comparar visualmente image15 con `m3_identificacion_vehiculo.webp`: seis campos, textos, iconos, ilustración, marca, regla y distribución coincidentes.
- [x] Confirmar que los datos de ejemplo permanecen ilustrativos.
- [x] Decisión: conservar recurso M3; sin cambios productivos.
- [ ] Revisar responsive en móvil/escritorio y comprensión en Beta real.
- Nota: el cotejo de archivo no sustituye la aceptación práctica ni responsive.



### M3 — Parte II V.6–V.8 / contraste de assets secundarios
- [x] Visualizar `m1_inspeccion_de_vehiculo_12.png` y contrastar con lámina de tablero/mandos de presentación derivada.
- [x] Visualizar `m1_inspeccion_de_vehiculo_14.png` y `m1_inspeccion_de_vehiculo_15.png`; coinciden con los grupos de funciones de la diapositiva 10.
- [ ] Inspeccionar `m3_testigos_tablero_compacto.webp`; la descarga base64 recibida quedó truncada.
- [ ] Cotejar los originales DOCX image25–image30 con los recursos M3.
- [ ] Revisar responsive móvil/escritorio.
- Nota: revisión secundaria no sustituye cotejo primario.



### M3 §3.1.6 — V.5 / contraste visual secundario de assets
- [x] Visualizar los siete recursos actuales usados en el procedimiento de encendido.
- [x] Confirmar correspondencia temática con freno de estacionamiento, P/neutral, llave, testigos, pedal y Start/Stop.
- [x] Mantener Smart Key conforme al fabricante, sin adoptar pulsaciones fijas de la presentación derivada.
- [ ] Extraer image18–image24 del DOCX primario y verificar tamaño/SHA-256.
- [ ] Comparar cada original con su asset M3 y revisar procedencia/marcas de agua.
- [ ] Revisar responsive móvil/escritorio.
- Nota: la inspección secundaria no demuestra paridad primaria.



### M3 — recurso de testigos del tablero / incidencia de imagen
- [x] Comprobar referencia HTML a `m3_testigos_tablero_compacto.webp`.
- [x] Verificar tamaño reportado por GitHub (5,817 bytes) y cabecera RIFF/WebP (9,044 bytes declarados).
- [x] Confirmar que el decodificador no puede abrir el archivo.
- [ ] Recuperar image25.png original y verificar SHA-256/tamaño.
- [ ] Reconstruir WebP desde la fuente primaria y verificar que se decodifique.
- [ ] Comparar contenido y revisar presentación responsive.
- Nota: no usar imágenes de la presentación derivada como sustituto de la fuente original.



### M2 — GV58LAU / revisión visual de etiqueta
- [x] Inspeccionar la imagen M2 del equipo y registrar que el rótulo visible identifica rojo como VIN.
- [x] Confirmar que la etiqueta visual no contiene un rango numérico 8–32 V.
- [x] Mantener el rango únicamente en el bloque textual GV58LAU y sujeto a la revisión exacta.
- [ ] Confirmar 8–32 V con ficha técnica oficial/etiqueta de la unidad física correspondiente.
- [ ] Resolver la discrepancia documental «GV50Lau»/«GV58LAU» con evidencia OEM/editorial.
- [ ] Revisar el bloque en móvil/escritorio.
- Nota: la imagen respalda identificación de conductores, no la especificación de voltaje.


### M3 — MAN-IMG-ASSET-TESTIGOS-001 / recuperación secundaria local
- [x] Extraer xref125 de `Modulo 1.pdf`, página física 8 / impresa 28.
- [x] Verificar visualmente los siete símbolos y rótulos.
- [x] Generar WebP 889×377 (20,056 B); SHA-256 `ab7603ac32f8837ac490716fc2358f88b9e1599c8d410ceae2dcca35eb2b4fc2`.
- [x] Comprobar decodificación y coincidencia del tamaño RIFF con bytes reales.
- [x] Confirmar que M3 HTML mantiene referencia y texto alternativo correctos.
- [ ] Publicar el nuevo WebP en la rama de trabajo; el binario productivo sigue dañado.
- [ ] Recuperar DOCX image25 y cotejar; prevalece la fuente primaria.
- [ ] Revisar responsive móvil/escritorio y lectura en Beta.
- Nota: recuperación local secundaria; no equivale a paridad primaria ni a aceptación Beta.


### M3 — MAN-IMG-ASSET-TESTIGOS-001 / fuente primaria DOCX
- [x] Recuperar artifact de medios `15933803623`.
- [x] Extraer image25 y verificar tamaño/hash/dimensiones contra inventario.
- [x] Revisar visualmente siete testigos y precaución integrada.
- [x] Generar candidato WebP desde image25; decodificación e integridad RIFF PASS.
- [x] Extraer image26–image30 y verificar hash/tamaño/dimensiones; confirmar duplicados image27=image29 e image28=image30.
- [ ] Publicar WebP primario; el asset productivo sigue truncado.
- [ ] Cotejar image26–image30 con recursos M3 y verificar que no se dupliquen figuras.
- [ ] Ejecutar Beta responsive móvil/escritorio y revisar legibilidad.


### M3 — V.5 encendido y preparación del arranque / cotejo primario DOCX
- [x] Extraer image18–image24 y validar tamaño/SHA-256 contra inventario.
- [x] Comparar visualmente las siete figuras originales con los recursos vigentes M3; correspondencia de cada paso confirmada.
- [x] Verificar que WMF/EMF se inspeccionaron mediante copias y que los originales permanecen intactos.
- [x] Confirmar que no se adopta una secuencia fija de pulsaciones Smart Key; seguir instrucciones OEM del vehículo.
- [ ] Revisar legibilidad y distribución de las figuras en navegador móvil y escritorio.
- [ ] Validar el procedimiento en vehículo de prueba autorizado y bajo supervisión.
- Nota: el cotejo visual de fuente no equivale a prueba práctica ni a aceptación Beta.


### M3 — V.6–V.8 / cotejo visual primario DOCX
- [x] Recuperar image25–image30 directamente del artifact de medios del DOCX y validar los hashes/tamaños registrados.
- [x] Comparar image25 con el candidato WebP generado desde la fuente primaria; siete indicadores y precaución preservados, decodificación/RIFF PASS.
- [x] Comparar image26 con el recurso de inspección interior ya existente en M3/M1.
- [x] Confirmar duplicados image27=image29 e image28=image30 y su correspondencia con los dos grupos ya publicados; no duplicar medios.
- [x] Cerrar cotejo visual primario de fuente; no se requieren cambios HTML por contenido faltante.
- [ ] Publicar el WebP de image25 y verificar la recuperación del recurso en GitHub.
- [ ] Ejecutar Beta responsive móvil/escritorio en navegador y dispositivo.
- Nota: cotejo visual estático completado no equivale a reparación productiva ni aceptación Beta.


### M3 — Parte III §§9–12 / inspección y comunicación
- [x] Comparar inspección interior: paneles, parabrisas/polarizado, asientos/tapizados, herramientas y llanta de repuesto.
- [x] Comparar inspección exterior: carrocería, daños, faros, retrovisores, insignias y neumáticos.
- [x] Confirmar registro de anomalías en orden de trabajo.
- [x] Confirmar comunicación de observaciones, teléfono de contacto y firma del cliente.
- [x] Confirmar condición de completar inspección e informar al cliente antes de instalar.
- [ ] Ejecutar Beta visual responsive móvil/escritorio y prueba práctica supervisada.
- Nota: paridad documental/HTML estática completada; no equivale a aceptación Beta.


### Parte III — sección VI / consideraciones pre-instalación
- [x] Confirmar cobertura de 12/24 V, serie/paralelo y capacidad Ah.
- [x] Confirmar medición de tensión con multímetro; no usar brillo de probador como estimación de voltaje.
- [x] Confirmar selección de relé por tensión operativa.
- [x] Unificar criterio de desconexión de batería bajo procedimiento OEM, sin regla automática.
- [x] Añadir precaución para identificación/manipulación de CAN, coaxial y fibra óptica.
- [x] Revisar diffs y Code Review focalizado.
- [x] Validar sintaxis HTML de fragmentos modificados con HTMLParser.
- [ ] Validación práctica OEM y Beta visual móvil/escritorio.
- Nota: PASS estático no equivale a prueba en vehículo.


### Parte III — sección VII / desmontaje y ensamble de arnés
- [x] Confirmar herramientas plásticas, liberación de clips, tornillos ocultos y fuerza gradual en M5.
- [x] Confirmar fotos de orientación de conectores, almacenamiento ordenado y reporte de daños.
- [x] Confirmar ensamble, selección de calibre por especificación, tendido y protección del arnés en M4.
- [x] Retirar consejo genérico de lubricante; exigir compatibilidad OEM para plásticos/acabados.
- [x] Revisar diff y Code Review focalizado.
- [x] HTMLParser del fragmento modificado: PASS.
- [ ] Beta de desmontaje/reensamble en vehículo y validación de producto compatible.


### M7 — MAN-ELECTRICAL-CONTENT-102-LOTE31 / coherencia de relés (2026-12-06)
- [x] Confirmar que M7 §7.1 ya no publica el puente genérico 30–85 ni la activación negativa por pin 86 como procedimiento universal.
- [x] Confirmar que el caso Mitsubishi L200 2025 y sus figuras de cableado no permanecen en el contenido visible de §7.1.
- [x] Confirmar que se conserva la descripción general de terminales y la sección independiente de motocicletas.
- [x] Confirmar que el enlace de remisión a criterios OEM en §7.5 funciona y que no hay enlaces internos rotos.
- [ ] Revisión visual móvil/escritorio en navegador desplegado.
- [ ] Validación OEM para cualquier futuro procedimiento específico y prueba práctica solo bajo autorización técnica.
- Nota: verificación estática de contenido/HTML; no se realizó conexión ni prueba eléctrica.


### M7 — MAN-SRC-007A / bloqueo de arranque y medición IGN (2026-12-06)
- [x] Confirmar que el bloqueo de arranque se describe como impedimento de un nuevo arranque, no como método para detener un vehículo en marcha.
- [x] Confirmar que la medición IGN exige punto de prueba autorizado y método no invasivo, sin perforar aislamiento.
- [ ] Validar valores ON/START y secuencia de medición contra el diagrama OEM de cada variante aplicable.
- [ ] Revisión visual móvil/escritorio del módulo desplegado.
- Nota: corrección y revisión estática del texto; no se realizó medición eléctrica ni prueba en vehículo.


## M7 — rectificación de contenido fuente e imágenes (2026-12-06)

- [x] Restituir en M7 §7.1 la configuración general del relé y el caso particular Mitsubishi L200 GL 2025 desde la fuente Parte III.
- [x] Restituir las referencias a las figuras m2_configuracion_del_relee_3.png, _4.png y _5.png; los assets existen en assets/images/.
- [ ] Cotejar y migrar las imágenes originales faltantes de identificación de relés/fusibles de bomba de combustible e ignición.
- [ ] Incorporar las figuras fuente para señales de botones, Kill Switch/señal de ahogador, bloqueo de arranque, BCM y demás tipos de corte.
- [ ] Verificar que cada imagen conserve el contexto exacto de marca, modelo, año y variante, con pie explicativo.
- [ ] Ejecutar revisión visual real de M7 en móvil y escritorio tras completar la migración.
- [ ] Validación técnica/OEM y prueba práctica supervisada: pendientes; no marcar como aprobadas por la revisión estática.


## MAN-M7-IMG-SOURCE-001 — cobertura visual pendiente
- [ ] Push Start: figuras fuente para identificación de señal y configuración positiva.
- [ ] Bomba de combustible: leyenda de fusilera, fusible/relé, acceso posterior y conductor asociado.
- [ ] Alimentación de bomba: figuras de estados y comportamiento de las variantes documentadas.
- [ ] Ignición: identificación de relé/fusible, bobina y circuito IG1.
- [ ] BCM: figuras fuente y contexto del caso.
- [ ] Bloqueo de arranque: cable mecánico, circuito START y alimentación del switch.
- [ ] Motocicletas: fusible de ignición, Kill Switch, conductores de entrada/salida y recorrido.
- [ ] Señal de ahogador/CDI y relé de interfaz.
- [ ] Bomba EFI de motocicleta y ejemplo de fusible.
- [ ] Revisar cada imagen en móvil/escritorio, con texto alternativo y pie contextual.
- [ ] Prueba Beta visual real y revisión técnica/OEM cuando aplique.

### Integración parcial verificada
- [x] Imagen de referencia del botón Start/Stop añadida a la sección Push Start.
- [x] Imagen de referencia del mando Kill Switch añadida al apartado de motocicletas.
- [x] Diagrama de relé de pulso negativo para motocicleta añadido con advertencia de no extrapolar.
- [x] Comprobación estática: 17 referencias únicas, 0 recursos faltantes, div 35/35, p 65/65, figure 6/6.
- [ ] Completar el resto de imágenes fuente y ejecutar revisión visual móvil/escritorio.


## Norma de conservación y Ford Territory 2025 — seguimiento
- [x] Añadir norma: no retirar contenido ni imágenes salvo duplicado u obsoleto demostrado; documentos originales como fuente de verdad.
- [x] Retirar del contenido visible de M7 las referencias editoriales a archivos Word/PDF y notas internas de cotejo.
- [ ] Incorporar el archivo binario original de la fotografía de fusilera Ford Territory 2025 (image17.png) en assets/images, sin recreación.
- [ ] Mostrar la fotografía junto a la tabla RY02 y el esquema F29, con pie y texto alternativo.
- [ ] Revisar la visualización de la fotografía en móvil y escritorio y corregir la imagen que se ve negra.
- [ ] Completar figuras faltantes de bomba, ignición, BCM, START, Kill Switch y CDI/ahogador.


### Ford Territory 2025 — revisión de imágenes
- [x] Detectar que el bloque negro estaba en el margen de la tabla RY02, no en la fotografía física de la fusilera.
- [x] Aplicar recorte de presentación a la tabla RY02 sin reemplazar el archivo original.
- [x] Confirmar que la fotografía física original de la fusilera se ve correctamente al inspeccionar el recurso original.
- [ ] Incorporar la fotografía física original como asset independiente.
- [ ] Comprobar RY02, F29 y fotografía física en navegador móvil y escritorio.


### M7 — cobertura textual adicional
- [x] Comparación relé frente a fusible y consideraciones de bobina 85/86 añadidas.
- [x] Variantes Push Start señal única, doble y positiva añadidas.
- [x] Ejemplo ZNA Rich 6/Rich 7 incorporado como caso específico.
- [x] Ejemplos de cable de salida GPS GV310LAU azul y GV58LAU verde aclarados como referencias del equipo, no del cableado del vehículo.
- [ ] Comprobar las figuras originales que acompañan estos procedimientos y migrarlas sin omitirlas.
- [ ] Mantener en la migración image5/image6 con marcas de agua; revisar atribución sin eliminarlas.


### M7 — BCM y bloqueo de arranque
- [x] Diferenciar intervención sobre señal de ignición BCM y alimentación positiva del módulo.
- [x] Incorporar las dos configuraciones documentadas de relé para START y positivo del switch, con advertencias de aplicación específica.
- [ ] Incorporar y revisar las figuras originales asociadas.


### M7 — procedimientos de motocicletas
- [x] Ampliar identificación de entrada y salida del Kill Switch y recorrido hacia CDI/ECU.
- [x] Añadir criterios de calibre, ruta y detención ante pruebas que puedan apagar el motor.
- [x] Ampliar señal de ahogador/CDI y uso de relé de interfaz.
- [ ] Integrar fotografías originales de mando, cableado, CDI/ahogador y recorrido del arnés.
- [ ] Revisar visualmente el procedimiento completo en móvil y escritorio.


## Requisito visual transversal — MAN-M7-IMG-LAYOUT-002 (2026-12-06)
- [ ] Comparar cada grupo de figuras del módulo con su disposición original: dimensiones relativas, proporción, orientación, alineación, orden y posición respecto al texto.
- [ ] Confirmar que imágenes originalmente separadas no estén agrupadas en galería/carrusel/fila horizontal.
- [ ] En móvil, comprobar que las imágenes se adapten proporcionalmente, permanezcan completas y no generen scroll horizontal.
- [ ] Revisar escritorio y móvil; registrar las diferencias y no marcar el bloque como aprobado sin inspección visual.


### M7 — continuidad de ejemplos BCM e ignición (2026-12-06)
- [x] Confirmar que M7 incorpora Toyota Tacoma y Buick Envision como ejemplos de casos BCM, y Ford Territory híbrido como ejemplo de terminal negativo de bobina del relé de ignición.
- [x] Confirmar que los ejemplos se presentan como casos particulares y no como asignaciones universales.
- [ ] Cotejar e integrar las figuras originales asociadas a BCM/ignición.
- [ ] Verificar dimensiones, proporciones, alineación, orden y ubicación contextual de cada figura en móvil y escritorio.
- Nota: revisión documental/estática; no equivale a validación OEM ni prueba eléctrica.


### M7 — MAN-M7-IMG-LAYOUT-002 / tabla RY02 (2026-12-06)
- [x] Confirmar que la tabla RY02 se presenta completa, sin ampliación ni recorte CSS/inline.
- [x] Confirmar que el elemento conserva un contenedor de figura independiente y texto alternativo/pie.
- [ ] Verificar visualmente dimensiones relativas, alineación y proporción en navegador móvil/escritorio.
- [ ] Confirmar incorporación de la fotografía física original image17 junto a RY02/F29; permanece pendiente mientras no esté publicado el binario.
- Nota: revisión estática de HTML; no equivale a Beta visual real.


## MAN-MIGRACION-INTEGRAL-PDF-DOCX-001 — control de cierre de migración (2026-12-06)
- [ ] Inventario y hashes de las 14 fuentes verificados contra HEAD vigente.
- [ ] Extracción de texto, tablas, listas, notas, pies y figuras verificada por fuente.
- [ ] Partes Word I–VII cotejadas íntegramente con M1–M12.
- [ ] PDF consolidado cotejado íntegramente con las partes Word y el manual.
- [ ] Dos PDF históricos comparados y clasificados con evidencia, sin exclusión por su nombre.
- [ ] GPS Tracker ST DOCX/PDF migrado a M11 con texto y recursos pertinentes sin visor PDF.
- [ ] Dashcam JC371 DOCX/PDF migrado a M12 con contenido y medios pertinentes; discrepancias preservadas.
- [ ] Matriz final de cobertura sin omisiones confirmadas sin resolver.
- **Regla de secuencia:** no iniciar la auditoría/editoría visual global hasta que los puntos de migración e integridad anteriores estén completos.
- Las verificaciones de esta lista son puertas de control; no se marcan PASS sin evidencia trazable.


### MAN-M7-IMG-SOURCE-001 — Ford Territory image17
- [ ] Confirmar publicación binaria de `ford-territory-2025-fusilera-fisica.webp` y su referencia en M7 tras el workflow.
- [x] Preparar inserción contextual después de F29, con texto alternativo y pie, sin recreación.
- [ ] Continuar la migración de figuras originales restantes de Parte V.


### MAN-M7-IMG-SOURCE-001 — publicación binaria Ford Territory image17
- [ ] Confirmar que el workflow publique `assets/images/ford-territory-2025-fusilera-fisica.webp` (no basta con que el script la genere localmente).
- [ ] Confirmar que la ruta referenciada en M7 exista en el árbol Git.


### MAN-M7-IMG-SOURCE-001 — medios selectivos Parte V
- [ ] Confirmar publicación del artefacto `parte-v-m7-media-selective`.
- [ ] Inspeccionar todos los medios fuente incluidos y reconciliar cada uno con el contexto del DOCX y M7.


### MAN-MIGRACION-INTEGRAL-PDF-DOCX-001 — publicación M12
- [ ] Confirmar que el integrador Dashcam publique M12 sin rechazo non-fast-forward.
- [ ] Revisar el contenido de M12 frente al DOCX y PDF; la generación desde DOCX por sí sola no demuestra paridad PDF.


### MAN-M7-IMG-SOURCE-001 — lote Parte V image1–13 y image18–30
- [ ] Confirmar commit de los 26 medios originales y sus hashes.
- [ ] Confirmar que M7 referencia todos los recursos y que no hay rutas inexistentes.
- [x] Preservar QR originales y sus enlaces de video; no sustituir los QR por el reproductor embebido.
- [x] Mantener image13 compuesta como recurso original junto a los iconos lock/unlock individuales.
- [ ] Tras la migración de todas las fuentes, realizar cotejo editorial y visual global contra Word/PDF.


### MAN-M7-IMG-SOURCE-001 — medios Parte V publicados
- [x] 31/31 imágenes fuente de Parte V representadas en M7 (26 nuevos recursos y cinco recursos previamente migrados).
- [x] 48 referencias de imagen y 44 nombres únicos; cero referencias faltantes en el inventario requerido.
- [x] Hashes fuente validados para los 26 archivos originales copiados; se conservan los cinco recursos previos con trazabilidad.
- [x] QR de los cuatro videos conservados como imágenes y enlaces.
- [ ] Paridad textual Parte V con DOCX/PDF.
- [ ] Auditoría visual comparativa manual móvil/escritorio, que se realizará después de la migración integral.


## MAN-MIGRACION-EXTRACT-ALL-001 — cobertura real de fuentes
- [ ] Confirmar extracción de los siete DOCX de partes I–VII.
- [ ] Confirmar extracción del PDF consolidado y los dos PDF históricos.
- [ ] Confirmar extracción DOCX/PDF de GPS Tracker ST y Dashcam JC371.
- [ ] Confirmar que el comparador registra bloques de las siete partes (sin descartar `[PARRAFO N]`) y todos los PDF/DOCX disponibles.
- [ ] Revisar páginas OCR_NO_TEXT, páginas escaneadas y medios PDF pendientes.
- [ ] Crear matriz final de cobertura antes de modo auditor/editor.


### MAN-BATTERY-CONSISTENCY-M3-M5-001
- [ ] Confirmar que M3 y M5 no recomiendan desconexión general ni la presentan como alternativa para identificar líneas.
- [ ] Confirmar que la excepción queda limitada a aislamiento requerido por procedimiento OEM específico.
- [ ] Confirmar que se conserva la advertencia Honda: el técnico no conduce el vehículo para apagar testigos.
- [ ] Revisar consistencia con M4 y `Normas_repositorio.md`.


### M2 — cierre de cobertura textual Parte I
- [x] Confirmar definición de unidades descontinuadas con obsolescencia de red (ejemplo 2G) y flujo de reemplazo/reporte.
- [x] Confirmar cotejo del arnés GV300 con infografía lateral de la unidad exacta antes de energizar.
- [ ] Comparación visual manual de estos recursos con el Word/PDF, reservada para la fase auditor/editor posterior a la migración integral.


### MAN-DASHCAM-STRUCTURE-001 / MAN-DASHCAM-PDF-P15-001
- [ ] Confirmar publicación de los encabezados 01–06 y subsecciones 1.2, 4.1 Avisos y 4.7 Pruebas de funcionamiento.
- [ ] Inspeccionar el medio único del PDF Dashcam página 15 y decidir si contiene información que deba migrarse.
- [ ] Revisar los 14 medios PDF únicos de GPS Tracker ST y Dashcam frente a sus módulos.
- [ ] No marcar la migración PDF Dashcam completa hasta documentar el recurso de página 15.


### MAN-ELECTRICAL-CONTENT-102-LOTE30 — PDF pp.109–115
- [ ] Confirmar publicación del lote de texto M8 y que M9 §9.5 mantiene la reactivación.
- [ ] Revisar referencias a terminales 30/87a y cable blanco/café-pin85: siempre condicionadas al diagrama exacto.
- [ ] Confirmar que no se recomienda desconectar batería ni puentear conductores.
- [ ] Revisar recursos gráficos PDF únicos de las páginas cuando el artefacto selectivo se publique.

### MAN-PDF-DEVICE-MEDIA-SELECTIVE-001
- [ ] Confirmar que el workflow publique el artefacto `device-pdf-unique-media` tras corregir el delimitador TSV.


### M11/M12 — medios PDF únicos de manuales de dispositivo
- [ ] Confirmar que M11 incluye la fotografía interna del ST-907 con hash fuente verificado.
- [ ] Confirmar que el diagrama de arnés y el formulario de trabajo del ST-907 están representados; no duplicar el formulario manuscrito.
- [ ] Cotejar los 38 medios PDF únicos de Dashcam con las imágenes DOCX y M12.
- [ ] Confirmar que las figuras relevantes de componentes, cableado, fusilera, instalación y cámaras adicionales están representadas.
- [ ] Confirmar que M12 genera encabezados 01–06 y subsecciones 1.2/4.1/4.7 en cada ejecución del integrador.


### M11 — imagen interna ST-907 desde PDF
- [ ] Confirmar que la imagen interna del equipo corresponde al recurso PDF original y se muestra correctamente.
- [ ] Verificar que el diagrama de arnés y el formulario siguen presentes sin visor PDF.


### M11/M12 — cierre de migración de manuales de dispositivo
- [x] Cotejar 38 medios PDF únicos Dashcam con 33 imágenes raster Word y 29 referencias HTML; 28 recursos técnicos únicos están representados en M12.
- [x] Documentar exclusión de dos logotipos y ocho recursos negros/transparentes sin información visual útil.
- [x] Confirmar texto de Consideraciones finales PDF p.15 en M12.
- [x] Incorporar fotografía interna del ST-907 desde PDF p.1 image1 con SHA-256 verificado.
- [x] Confirmar diagrama de arnés, registro R2, tabla de pines y prueba de monitoreo limitada a ubicación en M11.
- [x] Confirmar candidatos automáticos 1.2 LED en M12.
- [x] Verificar integradores y Pages build/deploy exitosos.


### MAN-PDF-MEDIA-M4-M7-001
- [ ] Confirmar artefacto selectivo PDF páginas 41–42, 67–68 y 72–73.
- [ ] Cotejar recursos con M4/M7 y las fuentes Word; registrar los que ya estén representados.
- [ ] Verificar contexto Ford Territory 2025 y Yamaha WR155 sin extrapolar configuraciones.
- [ ] Confirmar QR/video y procedencia antes de enlazar o publicar.
- [ ] Revisar estructura y referencias de imagen tras integración.


### MAN-PDF-MEDIA-M4-M7-001
- [x] Extraer y revisar 14 medios PDF únicos de páginas 41–42 y 67–73.
- [x] Identificar duplicados visuales Ford Territory y motocicleta contra assets actuales.
- [ ] Revisar renders de páginas completas para resolver cuatro imágenes extraídas en negro.
- [ ] Integrar el diagrama de localización p.41 y la fotografía de ruta p.42 si el cotejo final confirma que no están representados.
- [ ] Añadir contexto Yamaha WR155 al recurso ya integrado si corresponde al mismo ejemplo.
- [ ] Ejecutar revisión estática de referencias y registrar cierre.


### M8 — PDF consolidado p.115: diagnóstico externo
- [x] Incorporar explicación de batería descargada y medición inicial de voltaje en reposo sin desconectar batería.
- [x] Incorporar terminales flojas, corroídas, sucias o con mal contacto.
- [x] Incorporar batería dañada con pérdida de capacidad de almacenamiento/descarga rápida.
- [x] Incorporar causas mecánicas relacionadas con compresión y sincronización.
- [ ] Confirmar HTML5/Pages tras publicar el cambio.
- [ ] Validar en Beta lectura y jerarquía de los nuevos subtítulos.

### M4/M7 — cotejo de medios PDF páginas 41–73
- [ ] Revisar en móvil y escritorio las dos nuevas figuras de M4: proporción, nitidez, contexto y pies.
- [ ] Revisar la figura Yamaha WR155 y la figura Italika DM150 en M7.
- [ ] Escanear el QR Yamaha WR155 desde el manual desplegado y confirmar que abre el video esperado.
- [ ] Confirmar que las imágenes no generan desbordamiento horizontal.


### Estado de QA automatizada de base — run 47680583399
- Navegación/teclado: PASS.
- axe-core: FAIL, 4 violaciones (estructura de listas/figuras en M7 y contraste en M10/M12/M2/M8); revisar en etapa de auditor/editor.
- Responsive: FAIL, 24 incidencias en 149 ejecuciones; revisar artefacto y repetir después de la integración final M4/M7.
- [ ] Confirmar QR Yamaha corregido y escaneable desde la versión desplegada.
- [ ] Repetir QA HTML5, accesibilidad y responsive después del recorte corregido.


### Repetición del integrador M4/M7
- [ ] Confirmar que el recorte QR corregido se genera y se registra sin error.
- [ ] Confirmar publicación del artefacto historical-pdf-media con 37 recursos.
- [ ] Repetir HTML5/Pages y QA visual después del commit final.


### M7 — Ford Territory 2025: procedencia y orden de figuras
- [ ] Confirmar que el rótulo de procedencia del manual de usuario Ford Territory 2025 aparece junto a F29.
- [ ] Comparar el orden de figuras con PDF y Word; no modificarlo sin cerrar el cotejo de ambas fuentes.


### MAN-PDF-MEDIA-M4-M7-001 — inspección del artefacto selectivo
- [x] Artefacto del run `47678069602` completado y 14 recursos inspeccionados.
- [x] Figuras M4 p.41/p.42 representadas en el módulo.
- [x] Figuras M7 de advertencia, Ford Territory, Yamaha WR155 e Italika DM150 cotejadas con recursos actuales.
- [x] QR Yamaha decodificado y destino coincidente con el enlace M7.
- [ ] Resolver p.73 img003: comparar la variante de relé con los diagramas existentes y migrar si es exclusiva.
- [ ] Revisar los cuatro recursos oscuros en el render de página completa para descartar pérdida de visualización.
- [ ] Revisar orden de figuras Ford y responsive M4/M7 en la fase auditor/editor.


### MAN-HISTORICAL-PDF-MIGRATION-001 — comparación visual
- [x] Confirmar artefacto corregido con 37 imágenes únicas y revisar hoja de contacto.
- [x] Asignar mapeo preliminar por página a M2–M7.
- [ ] Cotejar uno a uno con los 221 medios Word y los assets M1–M12.
- [ ] Revisar los 10 medios no estándar WDP/WMF/EMF.
- [ ] Integrar las imágenes exclusivas vigentes o justificar cada exclusión.


### MAN-HISTORICAL-PDF-CROSSCHECK-002
- [ ] Run de extracción actualizado termina SUCCESS.
- [ ] Confirmar artefactos `docx-media-verified` (221), `docx-media-nonstandard` (10) y `manual-assets-current`.
- [ ] Comparar los 37 medios PDF históricos con DOCX y HTML actuales; documentar coincidencias exactas, equivalencias visuales y recursos exclusivos.


### MAN-PDF-MEDIA-M4-M7-003
- [ ] Integrar diagrama original PDF p.73 img003 en M7 junto a señal Shock.
- [ ] Confirmar hash SHA-256 y tamaño del PNG copiado.
- [ ] Confirmar pie conserva «No es necesario cortar ningún cable» y limita el ejemplo al circuito representado.
- [ ] Verificar que el integrador es idempotente y que no duplica la figura.


### MAN-EXTRACTION-URL-DECODE-001
- [x] Diagnosticar fallo de extracción: ruta `src` percent-encoded no se resolvió.
- [ ] Repetir extracción y confirmar publicación de `manual-assets-current`.
- [ ] Confirmar éxito completo del job y conservar artefactos de comparación.


### MAN-PDF-HISTORICAL-UNIQUE-IMAGE-001
- [ ] Integrar fotografía original del interruptor de encendido PDF histórico II p.25 img001 en M7.
- [ ] Validar tamaño (577,445 bytes) y SHA-256 `8587ad985594b45e8f40885b4b8c9841fa5fc0f2817a2e72b757683c8d031a39`.
- [ ] Añadir pie contextual: la foto no identifica por sí sola 12V+, ACC, IGN ni START; validar con diagrama y método no invasivo.
- [ ] Verificar inserción idempotente del integrador y presentación responsive.

### MAN-PDF-MEDIA-M4-M7-003
- [ ] Integrar diagrama original PDF consolidado p.73 img003 (69,768 bytes; SHA-256 `136db1811ae1fa26c4f9bd5e94303a331ed1355e7d4910b91987d35d02687681`).
- [ ] Conservar la leyenda «No es necesario cortar ningún cable» y limitarla al circuito representado.


### MAN-PDF-MEDIA-M4-M7-004
- [ ] Ejecutar integrador M4/M7 y validar tamaño/SHA de ambos recursos.
- [ ] Confirmar las dos nuevas referencias de imagen en M7 sin duplicados.
- [ ] Confirmar HTML5/Pages y ausencia de enlaces rotos.
- [ ] Revisar ambas figuras y pies en móvil/escritorio.


### MAN-PDF-MEDIA-M4-M7-004 — corrección de publicación
- [x] Diagnosticar fallo: PNG generados no estaban incluidos en `git add`.
- [ ] Repetir workflow y confirmar que M7 y los dos assets se publican en el mismo commit.
- [ ] Confirmar Pages build/deploy SUCCESS.


### MAN-PDF-MEDIA-M4-M7-004 — publicación directa
- [x] Confirmar staging correcto: commit local incluyó ambos PNG y cambios HTML.
- [ ] Repetir workflow con push directo fast-forward, sin pull/rebase sobre artefactos no rastreados.
- [ ] Confirmar commit remoto y Pages deploy.


### MAN-PDF-MEDIA-M4-M7-004 — validación de push
- [x] Identificar y retirar las dos llamadas a `git pull --rebase` que impedían publicar commits de integración.
- [ ] Repetir extracción/integración y confirmar push remoto fast-forward.

### MAN-PDF-HISTORICAL-UNIQUE-IMAGE-001 — integración
- [x] Integrador copia el PNG histórico II p.25 con tamaño/SHA validados.
- [x] Figura incluida en M7 junto al bloque 12V+/ACC/IGN/START.
- [x] Pie evita inferir señales por la imagen y exige diagrama/método no invasivo.
- [ ] Revisar presentación móvil/escritorio y lectura del pie.

### MAN-PDF-MEDIA-M4-M7-003 — integración
- [x] Integrador copia el PNG PDF p.73 con tamaño/SHA validados.
- [x] Figura incluida en el bloque de señal Shock y conserva la leyenda «No es necesario cortar ningún cable».
- [ ] Revisar legibilidad del diagrama en móvil/escritorio.


### MAN-DOCX-NONSTANDARD-MEDIA-001
- [x] Convertir y revisar visualmente los 10 medios no estándar sin alterar originales.
- [x] Registrar nueve decisiones de duplicación/no publicación.
- [ ] Confirmar si `Manual_Borrador_parte_II__hdphoto1.wdp` está referenciado en OOXML y determinar su destino.
- [ ] Ejecutar prueba final de referencias una vez resuelto el WDP pendiente.


### MAN-DOCX-NONSTANDARD-MEDIA-001 — relaciones OOXML
- [ ] Run actualizado termina SUCCESS y publica `docx-nonstandard-reference-audit`.
- [ ] Revisar estado REFERENCED/ORPHAN_NO_RELATION de `Manual Borrador_parte II.docx` hdphoto1.wdp.


### Migración de medios DOCX no estándar
- [ ] Verificar que el artefacto incluya los 11 medios que reporta la auditoría OOXML, sin omisiones.
- [ ] Confirmar conversión visual de WDP/WMF/EMF y correspondencia con el contexto original.
- [ ] Comprobar que cada recurso útil esté representado en el módulo correcto o tenga una exclusión documentada.


### MAN-HISTORICAL-PDF-CROSSCHECK-002 — verificación documental
- [x] Artefacto histórico corregido contiene 37 medios únicos.
- [x] Contrastar los 37 medios con 166 assets actuales; 36 coincidencias SHA-256 y un recurso único ya integrado en M7.
- [x] Confirmar referencias de imagen de M1–M12 y registrar las decisiones en auditoría.
- [x] Run de extracción 47693991502 SUCCESS.
- [ ] Resolver contexto OOXML de las cuatro relaciones WDP pendientes antes de cerrar el lote DOCX.
- [ ] En fase posterior, revisar visualmente orden, pies, escala y responsive de las figuras; esta prueba no reemplaza la migración.

### MAN-DOCX-NONSTANDARD-OOXML-002 — verificación de medios
- [x] Confirmar 11/11 relaciones WDP/WMF/EMF con estado REFERENCED.
- [x] Confirmar 11/11 archivos presentes en el artefacto corregido.
- [x] Confirmar duplicado binario Parte II hdphoto2 / Parte I hdphoto1 mediante SHA-256.
- [ ] Recuperar contexto y destino de rId13, rId23, rId25 y rId27.
- [ ] Verificar si el relé gris y las imágenes de relés/prueba eléctrica requieren integración adicional.


### MAN-OOXML-CONTEXT-001 — prueba de trazabilidad
- [ ] Workflow SUCCESS con TSV OOXML ampliado.
- [ ] El TSV registra usos y párrafo de contexto para las 11 relaciones.
- [ ] Confirmar que rId13/rId23/rId25/rId27 quedan asociados a párrafos y texto legible.
- [ ] Validar que el informe no clasifique como huérfano un recurso con relación presente y uso en el XML.


### MAN-DASHCAM-PUSH-002 — concurrencia de publicación
- [x] Confirmar que el run 47695257183 falló por rebase automático en CHANGESLOG.md.
- [x] Verificar que el integrador ya no ejecuta pull/rebase.
- [ ] Repetir el workflow desde el HEAD actualizado y confirmar push fast-forward de M12.
- [ ] Confirmar que no se alteró main.


### MAN-DOCX-WDP-M7-003 — ejecución de integrador
- [ ] Confirmar conversión de los tres WDP a PNG y hash de origen.
- [ ] Confirmar referencias y pies en M7, sin duplicados.
- [ ] Verificar lectura en móvil/escritorio y Pages build.
- [ ] Revisar técnicamente en fase editorial el uso de brillo del probador como referencia de voltaje.


### MAN-WDP-WORKFLOW-YAML-001 — sintaxis y compilación
- [x] Corregir trigger YAML con salto de línea real.
- [x] Añadir el integrador WDP a py_compile.
- [ ] Confirmar run SUCCESS y conversión de medios.


### MAN-WDP-M7-004 — verificación de publicación
- [ ] Confirmar que el HEAD remoto contiene las tres referencias WDP en M7.
- [ ] Confirmar que los tres PNG existen y no están vacíos.
- [ ] Confirmar que los pies y textos alternativos están presentes.


### MAN-WDP-M7-005 — staging y publicación
- [ ] Confirmar staging de M7 y los tres PNG en el commit del integrador.
- [ ] Confirmar referencias y tamaños remotos después del push.


### MAN-DOCX-WDP-M7-006 — validación de publicación
- [x] Confirmar tres PNG publicados en assets/images.
- [x] Confirmar las tres referencias en modulo7.html.
- [x] Confirmar workflow de extracción SUCCESS.
- [ ] Confirmar Pages build 47697588816.
- [ ] Revisar legibilidad de marcados de relé y comportamiento responsive.


### MAN-PARIDAD-PARTE-I-001 — término de glosario M10
- [ ] Confirmar visualización del término 19 en el glosario M10.
- [ ] Revisar que no duplique «Datos de Orden de Trabajo».
- [ ] Confirmar el ajuste de la lista numerada y navegación responsive.
- [ ] Mantener sin publicar una tabla GV50Lau separada hasta validación del modelo.


### MAN-PARTE-III-CABLES-001 — ejecución del integrador M4
- [ ] Confirmar workflow SUCCESS y publicación de image41/image42.
- [ ] Confirmar que M4 muestra calibre 16, calibre 22 y la advertencia de sustitución.
- [ ] Revisar imágenes y pies en móvil y escritorio.


### MAN-PARTE-III-CABLES-002 — reintento de publicación
- [ ] Confirmar push fast-forward del commit con M4 y dos PNG.
- [ ] Confirmar registro actualizado de checkpoint y tareas.


### MAN-MIGRACION-WDP-M4-M12-007 — validación del lote integrado
- [x] Workflow de extracción 47698792160 SUCCESS.
- [x] Verificar artefacto con las 11 relaciones OOXML y 11 archivos fuente no estándar.
- [x] Verificar referencias y assets WDP en M7.
- [x] Verificar texto, advertencia y dos imágenes de calibre/empalmes en M4.
- [x] Confirmar commit de integración Dashcam M12.
- [ ] Confirmar Pages build/deploy posterior a los commits M12/WDP/M4.
- [ ] Revisar legibilidad y responsive de las figuras nuevas en Beta móvil y escritorio.
- [ ] Continuar paridad semántica de las fuentes restantes antes de auditoría visual global.


### MAN-PARIDAD-PARTE-VI-001 — viabilidad del bloqueo remoto en M4
- [ ] Confirmar que la sección distingue ubicación GPS y bloqueo remoto.
- [ ] Revisar que vehículos eléctricos/alta tensión no reciben instrucciones de intervención.
- [ ] Verificar que los criterios se leen correctamente en 360/390/768/1366 px.
- [ ] Confirmar navegación, encabezados y ausencia de desbordamiento.


### MAN-PARIDAD-PARTE-VII-001 — periféricos y uniones
- [ ] Revisar en Beta la ubicación y figuras de micrófono/parlante en M2.
- [ ] Confirmar que las referencias de pines de audio y buzzer mantienen advertencia de verificación por modelo/revisión.
- [ ] Resolver técnicamente la discrepancia de empalme tipo «cola de rata».
- [ ] Continuar triage de los candidatos restantes de Parte VII.


### MAN-A11Y-M7-M12-001 — listas y encabezados
- [ ] Confirmar axe-core sin violaciones de lista en M7.
- [ ] Confirmar axe-core sin salto de encabezado en M12.
- [ ] Revisar visualmente las figuras dentro de listas en M7 para asegurar que no alteran el diseño.
- [ ] Revisar resultados incomplete de iframes y contraste.



### MAN-PARTE-VII-PARKING-AREA-CLEANUP-001 — limpieza del área de estacionamiento
- [ ] Confirmar que M4 §4.4.5 indica revisar el área donde estuvo estacionado el vehículo y retirar restos de cable de la instalación.
- [ ] Comprobar que el punto no duplica la lista de residuos dentro del vehículo ni altera el resto del apartado.
- [ ] Revisar legibilidad en móvil y escritorio durante la Beta del módulo M4.


### MAN-PARTE-VII-GPS-STARTUP-001 — puesta en marcha del dispositivo
- [ ] Confirmar que M4 indique asegurar el conector y esperar el inicio/comunicación antes de continuar con las pruebas.
- [ ] Verificar que los indicadores LED se remitan a la documentación del modelo y servicio, sin secuencia universal.
- [ ] Confirmar que no se recomiende desconectar la batería.
- [ ] Revisar legibilidad en móvil y escritorio.


### MAN-PDF-BLOCK-ACTIVE-LOCK-001 — confirmación de bloqueo activo
- [ ] Confirmar que M8 indique consultar con Monitoreo si existe una solicitud vigente de bloqueo emitida por un usuario autorizado o tercero autorizado según el servicio.
- [ ] Verificar que la referencia a una entidad financiera sea condicional al contrato.
- [ ] Confirmar que no se instruya a desactivar/puentear el bloqueo ni a modificar relés/fusibles durante el triage.
- [ ] Revisar legibilidad de la tabla en móvil y escritorio.


### MAN-PARTE-VII-FUSE-FORMATS-001 — formatos físicos de fusibles
- [ ] Confirmar que M7 enumere Micro2, Micro3, Low Profile Mini, Mini Blade/ATM, ATO/ATC, Maxi Blade y PAL.
- [ ] Verificar que se indique confirmar formato, amperaje y especificación en la documentación OEM.
- [ ] Confirmar que no se utilice el color para inferir el circuito ni se sugiera intercambiar formatos.
- [ ] Revisar legibilidad en móvil y escritorio.


### MAN-PARTE-VII-FUSE-TEST-001 — comprobación de fusibles
- [ ] Confirmar que la inspección visual no se presenta como única prueba concluyente.
- [ ] Verificar que el probador/multímetro se use según instrucciones del instrumento y OEM.
- [ ] Confirmar que la continuidad solo se pruebe con el circuito desenergizado.
- [ ] Confirmar que se sustituya por el mismo formato y capacidad; sin puentes ni mayor amperaje.
- [ ] Revisar legibilidad en móvil y escritorio.


### MAN-PARTE-III-M6-DISASSEMBLY-001 — desmontaje y reensamble
- [ ] Confirmar que M6 indique revisar tapas y tornillos alrededor de manijas, portavasos y accesorios.
- [ ] Confirmar que la orientación y posición original de piezas, clips y tornillos pueda documentarse mediante fotografías cuando sea necesario.
- [ ] Verificar que la advertencia sobre lubricantes genéricos se mantenga y no recomiende aerosoles de forma universal.
- [ ] Revisar legibilidad de M6 §6.2 y §6.5 en móvil y escritorio.


- [ ] MAN-PARTE-III-M6-DISASSEMBLY-001: revisar M6 §§6.2 y 6.5 en móvil/escritorio; comprobar lectura de instrucciones de fijaciones, orientación y fotografías de referencia.


### MAN-PARTE-III-M3-TACHOMETER-001 — indicador de voltaje
- [ ] Confirmar que la mención al tacómetro está condicionada a que el vehículo disponga de indicador de voltaje.
- [ ] Confirmar que la lectura se presenta como referencia y se mantiene la comprobación con multímetro.
- [ ] Revisar legibilidad de la sección M3 en móvil y escritorio.


- [ ] MAN-PARTE-III-M3-TACHOMETER-001: comprobar en móvil/escritorio la lectura del apartado de voltaje y verificar que el tacómetro se presenta como opción dependiente del vehículo.


### MAN-PARIDAD-PARTE-III-001 — cierre textual y seguimiento visual
- [ ] Revisar en navegador móvil y escritorio M3 (indicador de voltaje), M6 (desmontaje) y M4/M7 (cobertura de arnés y relé).
- [ ] Confirmar que la lectura del tacómetro siga condicionada a que el vehículo disponga de indicador y se confirme con multímetro.
- [ ] Confirmar que no se use el brillo del probador como medición de voltaje.
- [ ] Confirmar que no se recomiende lubricante genérico para clips.
- [ ] Revisar las 13 figuras fuente de Parte III pendientes de coincidencia perceptual y su ubicación contextual.


### MAN-PARTE-III-MEDIA-001 — cotejo de imágenes fuente
- [ ] Confirmar integridad SHA-256 de cada medio extraído de Parte III.
- [ ] Comparar las 13 figuras sin coincidencia perceptual cercana con los recursos existentes de M1–M12.
- [ ] Confirmar que las imágenes originales no se recorten, recreen ni sustituyan.
- [ ] Revisar orden, proporción, alineación y ubicación contextual en escritorio y móvil.


### MAN-PARTE-III-MEDIA-001 — revisión de imágenes originales
- [ ] Verificar las 5 figuras nuevas de M3 (baterías, voltímetro y toma 12/24 V).
- [ ] Verificar las 3 figuras de M2 (arnés GV300 y GV58LAU) y sus advertencias de variante.
- [ ] Verificar las 3 fotografías de relé/arnés GV58LAU en M7.
- [ ] Confirmar que imagen 22 e imagen 26 no se dupliquen porque ya existe cobertura visual equivalente.
- [ ] Revisar en móvil y escritorio proporciones, orden, pies y legibilidad.


### MAN-PARTE-III-MEDIA-001 — figuras integradas
- [ ] Confirmar las dos figuras de baterías serie/paralelo en M3 y sus pies.
- [ ] Confirmar indicador de voltaje y toma de corriente 12/24 V en M3.
- [ ] Confirmar arnés GV300 y vistas de arnés GV58LAU en M2.
- [ ] Confirmar las tres vistas de relé/arnés GV58LAU en M7 y su advertencia de especificidad.
- [ ] Revisar que las figuras equivalentes de coaxial/fibra y guantes no se dupliquen.
- [ ] Revisar proporción, orden, carga y legibilidad en móvil y escritorio.


### MAN-DOCX-NONSTANDARD-OOXML-003 — verificación de cierre técnico
- [x] Confirmar la relación `rId13` con el contexto «Relay 12v o 24V».
- [x] Confirmar que `m7_rele_carcasa_sellada.png` existe y está referenciada en M7.
- [x] Confirmar que `hdphoto2.wdp` (`rId16`) es duplicado del icono de advertencia.
- [x] Confirmar presencia y referencias de los tres WDP únicos aprobados en M7.
- [ ] Revisar visualmente proporción, legibilidad y ubicación de las figuras en móvil y escritorio.


### MAN-PARTE-IV-IGNITION-CUT-001 — ubicación y figuras del corte de ignición
- [x] Confirmar que M7 conserve la distancia mínima de 20 cm desde el conector más cercano.
- [x] Confirmar que las ubicaciones alternativas de la fusilera, clúster, radio y módulo de clima estén contextualizadas.
- [x] Verificar la figura original de separación del corte y su relación con el procedimiento.
- [x] Verificar la figura original del ejemplo Ford Escape 2013–2019 y su pie contextual.
- [ ] Comprobar proporción, orden, legibilidad y ausencia de recorte en móvil y escritorio.


### MAN-PARTE-IV-MOTO-RELAY-001 — configuración de pulso negativo
- [ ] Confirmar que la mención de 87a sin uso esté limitada al diagrama específico.
- [ ] Confirmar que no se indique cortar el conductor original en la configuración ilustrada.
- [ ] Verificar que la referencia negativa desde batería esté condicionada al esquema exacto.
- [ ] Revisar legibilidad, orden y pie de figura en móvil y escritorio.


### MAN-PARIDAD-PARTE-IV-001 — triage de contenido
- [x] Revisar 20 candidatos POSIBLE_OMISION de Parte IV.
- [x] Verificar que los bloques excluidos/bloqueados no se conviertan en instrucciones universales.
- [ ] Revisar la paridad textual de los candidatos REVISAR_PARAFRASIS y PROBABLEMENTE_PRESENTE.


### MAN-PARTE-IV-CUT-SAFETY-001 — aislamiento de extremos
- [ ] Confirmar que la precaución esté condicionada a un procedimiento autorizado.
- [ ] Verificar que los extremos se mantengan separados y aislados.
- [ ] Confirmar la indicación de restaurar continuidad con un conector/terminal aprobado si el conductor no corresponde.
- [ ] Revisar presentación en móvil y escritorio.


### MAN-PARTE-IV-CUT-ENDS-001 — identificación de extremos
- [ ] Inspeccionar image35.png y confirmar su contexto visual.
- [ ] Confirmar integridad SHA-256 y dimensiones del original.
- [ ] Verificar que M7 identifique ambos extremos solo con instrumento y diagrama del vehículo.
- [ ] Confirmar que no se publique el pinout 30/87a sin validación específica.
- [ ] Revisar proporción y legibilidad móvil/escritorio.


- [ ] MAN-PARTE-IV-CUT-ENDS-001: confirmar en navegador real la carga de image35 en M7, proporción 1280:572, legibilidad del pie y adaptación en 360/390/768/1440 px.


### MAN-PARIDAD-PARTE-V-001 — imagen image28
- [x] Confirmar que image28 corresponde al arnés Yamaha WR155.
- [x] Confirmar equivalencia visual con `m7_moto_kill_switch_arnes.png`; no duplicar.
- [ ] Revisar en navegador móvil/escritorio el recurso existente y su pie contextual.




## MAN-PARTE-VI-MEDIA-001 — figuras y recursos de Parte VI
- [ ] Verificar figuras nuevas de M2/M4/M7 frente al contexto de origen.
- [ ] Confirmar proporción, orden, posición junto al texto y ausencia de recortes en 360/390/768/1366 px.
- [ ] Confirmar que recursos reutilizados entre partes no se publiquen duplicados.
- [ ] Verificar que diagramas de relé/CDI, señales de apertura, antenas y micrófono no sugieran pinouts o conexiones universales.


## M7 — Parte V, medios originales
- [ ] Confirmar en navegador que las figuras Push Start, bomba, ignición, BCM, bloqueo de arranque y motocicletas conservan orden, proporción y pies.
- [ ] Resolver image5 (marca de agua ManualsLib) y documentar la decisión de publicación.
- [ ] Verificar que image17 no se presente como asignación de fusibles de un modelo no identificado.
- [ ] Escanear image29 desde un dispositivo móvil y confirmar apertura del video de motocicletas; la decodificación estática ya coincide con el enlace M7.



## MAN-PARTE-V-MEDIA-RECONCILE-001 — retiro de imágenes con marca de agua
- [ ] Confirmar que M7 ya no carga image5/ManualsLib ni image6/RustyAutos.
- [ ] Confirmar que las dos URLs de assets devuelven 404 tras publicación.
- [ ] Verificar que image7 se mantiene con alt/pie de ejemplo Kia y advertencia de variante desconocida.
- [ ] Revisar la sección de bomba en 360/390/768/1366 px para confirmar que no queda espacio vacío ni salto de composición.


### MAN-M7-QR-VIDEO-EMBED-001 — reproductores en lugar de QR (2026-12-07)
- [ ] Confirmar que M7 no referencia ni muestra imágenes `*_video_qr.png`.
- [ ] Confirmar seis reproductores en las cinco posiciones fuente más el reproductor Sleep Mode existente, con cuatro IDs únicos.
- [ ] Pulsar Play y verificar reproducción real de bomba tradicional, bomba tipo ignición, alimentación temporizada y métodos de apagado en motocicletas.
- [ ] Confirmar los videos repetidos en ambos contextos (Sleep Mode/alimentación temporizada y Yamaha WR155/métodos de apagado) sin alterar sus destinos.
- [ ] Verificar enlaces alternativos de YouTube cuando el reproductor no cargue.
- [ ] Revisar proporción 16:9, orden, márgenes y ausencia de desbordamiento en 360/390/768/1366 px.
- Nota: este requisito supersede el criterio anterior de conservar los QR como imágenes; los archivos originales permanecen en el repositorio, pero no se muestran en el manual.


## MAN-QA-VISUAL-FUNCIONAL-001 — auditoría integral de fidelidad visual y funcional (2026-12-07)
- [ ] Comparar las siete partes DOCX y el PDF consolidado con M1–M10; registrar por página/sección/figura.
- [ ] Mantener M11 (GPS Tracker ST) y M12 (Dashcam) identificados como manuales complementarios.
- [ ] Alinear la jerarquía M3: 12 subtemas del panel lateral frente a un único acordeón.
- [ ] Verificar subtemas y tema activo en el panel lateral de todos los módulos.
- [ ] Entrar a cada módulo sin fragmento y confirmar apertura contextual del primer tema; probar enlaces profundos y avance automático.
- [ ] Desplazarse manualmente y confirmar que el tema resaltado sigue al contenido visible.
- [ ] Comparar Check Engine, EPC, Lock y Unlock con Word/PDF: iconos individuales, escala y posición.
- [ ] Comparar triángulos amarillos de nota/importante y rojos de advertencia; confirmar tamaño y contexto.
- [ ] Verificar infografías y formularios/órdenes: tamaño editorial, proporción, legibilidad y posición fuente.
- [ ] Para cada imagen Word, revisar marco, recorte, relleno, orientación y posición; no aprobar solo el raster extraído.
- [ ] Revisar figuras compuestas y secuencias para que no se separen ni agrupen distinto a la fuente.
- [ ] Revisar Orden de Instalación y Orden de Trabajo como documentos distintos y completos.
- [ ] Verificar transiciones/animaciones y `prefers-reduced-motion` sin interrumpir lectura.
- [ ] Probar cuatro videos únicos M7 con audio/video reales y enlaces alternativos.
- [ ] Inspeccionar 360/390/768/1024/1366 px; sin desbordes, superposiciones ni imágenes deformadas.
- [ ] Clasificar las 34 incidencias del run 47846422017 y separar defectos propios de avisos externos de YouTube.
- Nota: el workflow responsive terminó FAILURE (149 ejecuciones, 34 incidencias); axe-core y navegación/teclado terminaron SUCCESS. La auditoría visual manual sigue ABIERTA.

- [ ] Comparar el orden de las figuras Ford Territory 2025 F29, RY02 y fotografía de fusilera entre PDF, DOCX y M7; no reordenar hasta confirmar la fuente primaria.

- [ ] Confirmar escala y posición en móvil/escritorio de la infografía Parte II image15 / M3 identificación del vehículo; conservar la composición completa.
- [ ] Confirmar escala y posición de las figuras Parte IV image34 y image36 en M7; image36 debe permanecer como una sola composición de tres vistas.

- [ ] Verificar que el triángulo amarillo de M7 se muestre como icono compacto junto a su texto, no como figura de ancho completo.
- [ ] Verificar Check Engine como icono de tablero (Parte V image14) y no como figura de 260 px.
- [ ] Confirmar que Lock/Unlock se mantengan como dos iconos independientes y no aparezca la cuadrícula extraída de image13.

- [ ] Confirmar que las imágenes fuente con marcas de agua de Parte V no se muestran en M7 y que no se reinsertan sin alternativa autorizada.
- [ ] Verificar que diagramas/pinouts retenidos de Parte VI sigan bloqueados hasta validación OEM; registrar por separado exclusiones intencionales y omisiones reales.

- [ ] Confirmar estado inicial de acordeones en M1–M12: 66 botones, ninguno activo en HTML; validar apertura contextual sin hash y con hash.
- [ ] Revisar `README.txt`: no debe presentar todas las tareas históricas como completadas mientras el registro maestro tenga pendientes.

- [ ] Cerrar la revisión visual de los 13 medios de Parte III sin coincidencia perceptual cercana; confirmar si son equivalentes, faltantes o exclusiones justificadas.
- [ ] Verificar los recursos gráficos de Parte VII y documentar el estado del único bloque retenido por privacidad.
- [ ] Confirmar las dos validaciones técnicas pendientes de Parte I sin inferir modelo o comportamiento.


## MAN-QA-VISUAL-FUNCIONAL-002 — estructura de portada y navegación
- [ ] Confirmar que la portada sea la página inicial independiente y que la tabla de contenido del PDF no aparezca como página duplicada en el manual web.
- [ ] Confirmar que el panel lateral de portada incluya la introducción breve y el enlace a la introducción completa.
- [ ] Confirmar que la introducción completa aparezca al inicio de M1, inmediatamente después de la portada.
- [ ] Confirmar que el panel lateral genere su propia navegación por módulos/subtemas y que el elemento activo siga la sección visible al desplazarse manualmente.
- [ ] Confirmar que el glosario permanezca al final de cada módulo; no tratar esta ubicación como defecto.
- [ ] Repetir comprobaciones de navegación, estado activo y apertura/cierre del panel en móvil y escritorio.
- [ ] M1: comprobar la legibilidad de la tabla del glosario y su desplazamiento horizontal a 360/390/768/1440 px.
- [ ] M1: verificar que los apartados de conocimientos y glosario mantienen su orden y contenido íntegro al abrir/cerrar los acordeones.
- [ ] M2: comparar visualmente las figuras de modelos, etiquetas GV300, arneses GV58LAU/GV75W y tablas de pines con las fuentes; revisar orden, recorte, proporción y legibilidad en 360/390/768/1440 px.
- [ ] M2: comprobar que las advertencias específicas de GV58LAU y GV75W sean visibles, legibles y estén junto al modelo correspondiente; no ejecutar conexiones eléctricas como parte de la prueba visual.


## MAN-QA-VISUAL-FUNCIONAL-002 — Módulo 3: recepción y preparación
- [ ] Comparar en navegador las figuras fuente de aproximación al cliente, formulario de OT, testigos, inspección interior/exterior, baterías, voltaje y relé; registrar recortes, proporción, orden y legibilidad.
- [ ] Confirmar que las figuras de identificación del vehículo, aseguramiento del área e inspección visual interior se muestran completas y legibles en 360/390/768/1440 px.
- [ ] Comprobar el orden de los apartados de recepción: aproximación, identidad, aseguramiento del área, inspección y encendido; registrar si existe repetición de saludo.
- [ ] Verificar que las advertencias sobre no desconectar la batería y el procedimiento Smart Key se lean correctamente; no ejecutar pruebas eléctricas como parte de la revisión visual.

- [ ] M3: decidir si la fotografía fuente de baterías reales en serie/paralelo (Parte III, imagen 14) debe acompañar a los esquemas web; registrar la aprobación de su omisión o incorporación.
- [ ] M3: cotejar las imágenes fuente 18 y 19 del probador de línea con la decisión técnica registrada en QA-VIS-012.


## MAN-QA-VISUAL-FUNCIONAL-002 — Módulo 4: arnés, empalmes y periféricos
- [ ] Comparar visualmente las figuras fuente de empalme Wester Short, empalmes tipo T, terminales remachables, relé para motocicleta, micrófono y parlante con sus recursos web.
- [ ] Verificar que la imagen de calibres conserve legibles las referencias cable café 16 y calibre 22, y que no se recorte ninguna flecha o rótulo.
- [ ] Verificar las figuras de puntos de conexión, recorrido del arnés y empalmes escalonados en móvil/escritorio.
- [ ] Confirmar legibilidad de la lista de verificación final, evidencia fotográfica y criterios de aceptación en 360/390/768/1440 px.


## MAN-QA-VISUAL-FUNCIONAL-002 — Módulo 5: herramientas y seguridad
- [ ] Comparar individualmente las imágenes fuente de desarmadores, multímetro, probador de línea, cúter, pelacables, remachadora y otros materiales con sus recursos web.
- [ ] Distinguir fotografías, ilustraciones didácticas e iconos de advertencia; verificar que ningún icono se presente como fotografía o figura técnica.
- [ ] Revisar legibilidad de las advertencias del multímetro y probador de línea, especialmente las restricciones para CAN/LIN, airbags y módulos electrónicos.
- [ ] Comprobar en móvil/escritorio la presentación de listas de herramientas, imágenes y advertencias en 360/390/768/1440 px.


## MAN-QA-VISUAL-FUNCIONAL-002 — Módulo 6: desmontaje y desinstalación
- [ ] Comparar las figuras de Trim Tools, localización del GPS por botón de pánico, reinstalación y almacenamiento con las fuentes; comprobar si falta la figura de localización de PDF p. 104.
- [ ] Verificar que el procedimiento de desinstalación muestre claramente identificación de unidad/accesorios, restauración de circuitos, pruebas, OT, fotos y notificación a monitoreo.
- [ ] Comprobar que la reactivación indique el umbral temporal, la condición de unidad REC y las autorizaciones correspondientes una vez validadas.
- [ ] Revisar legibilidad de advertencias y listas de verificación en 360/390/768/1440 px.


## MAN-QA-VISUAL-FUNCIONAL-002 — Módulo 7: señales, relés e inmovilización
- [ ] Cotejar texto, diagramas y configuraciones de relés con las páginas y apartados fuente correspondientes; distinguir esquema ilustrativo de aplicación validada por vehículo.
- [ ] Comparar las fotografías de relés/arneses GV58LAU y las configuraciones particulares con la secuencia, recorte, proporción y contexto de la fuente.
- [ ] Revisar el orden y la composición de los ejemplos Ford Territory 2025 (RY02, F29 y fotografía de fusilera); no reordenar hasta confirmar la fuente primaria.
- [ ] Verificar Push Start, bomba de combustible, ignición, BCM y bloqueo de arranque: cada imagen debe conservar su contexto y no sugerir conexiones universales.
- [ ] Revisar Lock/Unlock: mantener los iconos individuales donde corresponda y determinar si la figura compuesta `m7_bloqueo_seguros_iconos.png` repetida dos veces en 7.2.2 es intencional o duplicada.
- [ ] Confirmar que Check Engine se presente como icono compacto y que los triángulos/avisos sean iconos junto al texto, no figuras ampliadas.
- [ ] Revisar las figuras de motocicletas y Kill Switch, conservando secuencia, proporción, pie y contexto del modelo.
- [ ] Probar seis instancias de video y cuatro IDs únicos; confirmar reproducción real de audio/video, enlaces alternativos y proporción 16:9.
- [ ] Revisar acordeones, panel lateral y navegación activa en 360/390/768/1024/1366/1440 px.
- [ ] No modificar código ni recursos durante la auditoría; registrar evidencia y hallazgos únicamente en el informe único.

## Criterio estructural aclarado por el responsable (2026-12-07)
- [ ] Glosario al final de cada módulo: ubicación correcta, no es incidencia.
- [ ] Introducción breve en el panel lateral de portada y contenido completo al inicio de M1, después de la portada.
- [ ] La tabla de contenido del PDF no se reproduce como página web; la sustituye la navegación propia del panel lateral.
- [ ] El panel lateral mantiene navegación independiente y sincroniza el tema activo con el contenido visible.

- [ ] Confirmar en M7 las cuatro parejas de recursos gráficos repetidos (`moto_rele_pulso_negativo.webp`, `m7_rele_interfaz_senal_positiva.png`, `m7_bloqueo_seguros_iconos.png`, `m7_advertencia_circuito.png`) contra la secuencia y contexto fuente; conservar repeticiones intencionales.
- [ ] Verificar que las 53 referencias de imagen que actualmente resuelven localmente sigan cargando correctamente en navegador; la comprobación estática de rutas no valida descarga/renderizado real.


## MAN-QA-VISUAL-FUNCIONAL-002 — M1, verificación pendiente para Beta/navegador real
- [ ] M1: comprobar tabla 1.2.10 en 320/360/390/430/768/1024/1440 px; verificar scroll horizontal interno, encabezados, foco del contenedor y legibilidad sin overflow global.
- [ ] M1: comprobar glosario 1.4 en 320/360/390/430/768/1024/1440 px; verificar ancho de columnas, cortes de palabras, altura de filas y ausencia de recorte.
- [ ] M1: verificar apertura/cierre de los cuatro acordeones, enlaces profundos, retorno al inicio y sincronización del panel lateral al hacer scroll manual.
- [ ] M1: revisar en navegador real la posición, tamaño y alineación de los dos iconos de triángulo; cotejar su color con la consecuencia técnica de cada aviso.
- [ ] M1: confirmar que el aviso de fusibles no se interprete como obligación universal hasta que QA-VIS-024 tenga resolución técnica documentada.


## M1 — actualización de clasificación y evidencia fuente (2026-12-07)
- [ ] En fase autorizada, cambiar el triángulo del aviso «Importante: la ubicación no es universal» a warning_icon1.png (rojo), porque omitir la consulta del diagrama antes de intervenir puede causar daño eléctrico. No modificar durante auditoría.
- [ ] Validar técnicamente la instrucción «Use siempre Add-a-Fuse» antes de definir si corresponde nota amarilla, advertencia roja o reformulación del bloque.
- [ ] M3: localizar «Verificación del Sistema de Baterías» y comparar las cuatro figuras PDF p.33 / Word Parte III p.4 (dos diagramas serie/paralelo y dos fotografías), verificando orden, tamaño, proporción, recorte, pies y presentación en 360/390/768/1440 px.
- [ ] Módulo de diagnóstico: cotejar Word Parte VII p.56 y pp.57–58 «Diagnóstico del sistema de carga y del alternador» con el módulo web de destino; resolver la diferencia de versión respecto del PDF consolidado.


## M1 — resultado de navegación automatizada (2026-12-07)
- [x] Enlace profundo M1 conserva hash y expande el acordeón destino (run 47858867300, artifact 16076068382, report.md PASS).
- [x] Navegación M1: Enter abre acordeón, Espacio cierra, retorno al índice funciona y no se registran excepciones JS en los escenarios ensayados.
- [x] Autoavance: abre el siguiente panel al llegar al final, no por clic ni al desplazarse hacia arriba; no abre paneles en cascada y conserva foco/hash.
- [ ] Abrir/cerrar manualmente cada uno de los cuatro acordeones de M1 y revisar sus estados en todos los viewports.
- [ ] Verificar que el panel lateral siga la sección visible durante desplazamiento manual (QA-VIS-001); el informe automatizado no cubre esta condición.
- **Resultado automatizado general:** 230/230 PASS. No equivale a aprobación visual/responsive completa ni a cierre de M1.


## Resultados del QA responsive transversal — run 47858867300
- [x] M1: verificados HTTP 200 y ausencia de overflow global, imágenes rotas, alt ausente y errores JS en 320/360/390/430/768/850/1024/1440 px.
- [x] M1: confirmados iconos warning de 34×34 px en los ocho viewports.
- [ ] M1: corregir en fase autorizada la tabla 1.2.10; a 320 px mide 238 px y a 390 px 308 px, sin scroll interno, pero con palabras partidas y filas excesivamente altas. El aviso de desplazamiento se muestra sin overflow.
- [ ] M4/M7/M11: revisar las señales del reporte QA-VIS-046 contra PDF/Word antes de aceptar o descartar los 34 avisos del script.
- **Resultado del job responsive:** FAIL, 149 ejecuciones y 34 incidencias; no hay errores de consola. Las incidencias se concentran en M4, M7 y M11; M1 no genera fallos en el reporte general, aunque QA-VIS-033 sigue confirmado por legibilidad.


## M1 — accesibilidad automatizada
- [x] axe-core en Chromium a 390 y 1366 px: HTTP 200 y cero violaciones, cero incomplete (run 47858867300, job 146767195828, artifact 16077167032).
- [ ] Completar revisión manual de lector de pantalla, navegación real con teclado y contenido alternativo; el PASS de axe-core no cubre por sí solo estas comprobaciones.


## QA-VIS-048 — cotejo visual de M1 1.3 y 1.4
- [x] Comparación PDF p.7 / Word Parte I p.8 con web M1 390/1440: siete competencias en el mismo orden general; QA-VIS-002 conserva los detalles de contenido que deben restituirse.
- [x] Comparación PDF p.8 / Word Parte I p.9 con tabla web: doce definiciones fuente, estructura convertida a tabla de dos columnas y términos adicionales; QA-VIS-003 conserva las diferencias de definición/terminología.
- [ ] Restituir contenido fuente en fase autorizada y volver a validar legibilidad de glosario a 320/360/390/430/768/1024/1440 px.


## QA-VIS-049 — cotejo visual de presaberes M1
- [x] PDF p.6 / Word Parte I p.7 comparados con web 390/1440: estructura de cuatro apartados y orden general conservados.
- [ ] Resolver QA-VIS-004: validar la terminología «Triangulación» / «Trilateración» y conservar la referencia fuente a latitud, longitud y altitud.
- [ ] Revisar el alcance de los bloques adicionales «Constelaciones GNSS» sin sustituir el contenido fuente.


## QA-VIS-050 — M1 1.2.1–1.2.10, comprobación visual y seguimiento
- [x] Inspeccionar captura Chromium M1 390 px desde 1.2.1 hasta 1.2.10; consultar captura 1440 px para la presentación de escritorio.
- [x] Cotejar renders PDF pp.32–33 y Word Parte III/VI/VII: separar material conceptual de M1 de procedimientos de preinstalación, arnés, fusibles, relés y diagnóstico.
- [x] Confirmar que no corresponde declarar omitidas en M1 las figuras de baterías, fusibles, relés y arnés que pertenecen a etapas/procedimientos distintos.
- [ ] Cuando se auditen los módulos de destino, comprobar la presencia y paridad de las figuras fuente: orden, proporción, resolución, recorte, pie y contexto semántico.
- [ ] Resolver QA-VIS-024 con validación técnica independiente antes de aprobar o reformular «Use siempre Add-a-Fuse».
- [ ] Corregir en fase autorizada QA-VIS-033: tabla 1.2.10 debe ser legible a 320–430 px; no debe mostrar indicación de desplazamiento si no existe scroll horizontal funcional.
- **Resultado:** QA-VIS-050 completa la comparación observacional. No equivale a aprobación Beta de M1 ni cierra los hallazgos pendientes.


## QA-VIS-051 — introducción general M1
- [x] PDF p.5 y Word Parte I p.6 comparados con capturas web Chromium 390/1440 px.
- [x] Cuatro párrafos y secuencia conservados; no se observan figuras fuente en esa página.
- [ ] Revisar fragmentación de palabras con guiones al final de línea en otros viewports y evaluar legibilidad con revisión visual/manual.
- [ ] Mantener cualquier corrección tipográfica o responsive fuera de la fase de auditoría, hasta autorización de implementación.
- **Resultado:** hallazgo visual registrado; no equivale a corrección ni cierre de M1.


- [x] Ampliar la revisión visual de QA-VIS-051 a 320/360/390/430/768/1024/1440 px; el patrón de fragmentación con guion aparece en todos, más notorio en 320/360 px.


## QA-VIS-052 — fuente HTML de referencia visual del PDF
- [x] Identificada `documentos/fuentes/manual/manual.html` y sus 115 PNG de página.
- [x] Verificada la estructura combinada: imagen de página más texto HTML posicionado; algunas páginas tienen fondo PNG blanco y texto extraído en HTML.
- [x] Método de inspección alternativo documentado para fallos de render PDF/Word: extraer PNG por base64 y revisar la capa de texto del pageN-div.
- [ ] Utilizar esta referencia en el cotejo visual continuo de M1 y los módulos siguientes cuando corresponda, registrando discrepancias sin editar código.


## QA-VIS-053 — diferencia de jerarquía entre HTML fuente y web M1
- [x] Fuente HTML p.6: 1.1–1.4; web: 1.1.1–1.1.4 (mismos ejes temáticos, distinto nivel jerárquico).
- [x] Fuente HTML p.7: siete competencias bajo 2.1; web: competencias en 1.3.
- [x] Fuente HTML p.8: glosario «3. Términos y conceptos claves»; web: 1.4.
- [ ] Resolver prevalencia de numeración comparando PDF y Word vigentes; no realizar correcciones durante la auditoría.
- [x] Páginas 5–8 sin imágenes de contenido; p.9 con cuatro GPS de Parte II.


- [x] Control de fuente QA-VIS-053: confirmar que las dos rutas del PDF consolidado son el mismo archivo (SHA idéntico); no contarlas como dos versiones.
- [ ] No validar la numeración del HTML convertido frente a PDF/Word hasta que la evidencia visual de esos renders muestre explícitamente la numeración. Mantener como observación abierta, sin cambios productivos.


## QA-VIS-054 — seguimiento complementario M1 1.2.8–1.2.10
- [x] Revisar la capa de texto de la fuente HTML p.5–9 y confirmar que 1.2.8–1.2.10 no tienen equivalentes directos ni figuras dedicadas en páginas fuente 5–8; p.9 inicia Parte II.
- [x] Confirmar en el HTML web que 1.2.8/1.2.9 son texto/listas y 1.2.10 es tabla de tres columnas con aviso contextual.
- [ ] En navegador real, probar el scroll horizontal interno de 1.2.10 a 320/360/390/430/768/1024/1440 px y verificar foco/teclado; QA-VIS-033 sigue abierto.
- [ ] Resolver por validación técnica la clasificación del aviso Add-a-Fuse (QA-VIS-024) y aplicar en fase autorizada la clasificación roja ya registrada para el aviso de ubicación (QA-VIS-044).
- **Nota:** esta ampliación fue inspección estática dirigida; no equivale a una nueva captura ni a una prueba interactiva.


## Estado de auditoría visual por módulo — 2026-12-07
- [x] M1: auditoría visual comparativa cerrada y hallazgos consolidados en QA-VIS-055.
- [ ] M2: continuar comparación visual de secciones, recursos y posición renderizada; QA-VIS-056 es un avance parcial, no cierre.
- **Separación de estados:** las incidencias M1 y las verificaciones Beta pendientes permanecen en sus listas individuales. No bloquean el cierre de la auditoría visual M1 ni el inicio de M2. No se ejecutaron correcciones ni pruebas de procedimientos eléctricos.


## M2 — QA-VIS-057, figuras de periféricos
- [x] Inspeccionar visualmente las fuentes manual055–057 y manual084–090.
- [x] Comparar con el inventario de imágenes del HTML M2: los cuatro recursos de botón de pánico están presentes, con diferencia de orden en los tres primeros.
- [x] Registrar ausencia de referencias gráficas para antena externa, micrófono, parlante, buzzer y sensores de temperatura/nivel de combustible.
- [x] Obtener y revisar capturas renderizadas M2 en móvil y escritorio; verificar posición, escala, flujo de texto y responsive (QA-VIS-070).
- **Nota:** auditoría observacional; no insertar ni reordenar imágenes durante esta etapa.


## M2 — QA-VIS-058, refinamiento de recursos GV300/GV58
- [x] Confirmar que las vistas de etiquetas GV300W/GV300LAU están presentes en dos recursos web independientes; retirar la sospecha provisional de omisión.
- [x] Identificar que los recursos de arnés GV300/GV58 corresponden a figuras de la fuente de ensamble de arnés (p.40), aunque se ubican en el bloque de modelos de M2.
- [x] Registrar el recurso GV58 con portafusible 5A como diferencia de contexto/procedencia pendiente junto a la precaución fuente de ausencia de fusible aéreo.
- [ ] Obtener captura renderizada M2 para confirmar posición, escala y responsive.


## M2 — QA-VIS-059, jerarquía y tablas de pines
- [x] Comparar la estructura de la fuente p.9 con los acordeones 2.1/2.2 y las listas de capacidades web.
- [x] Verificar que los pines 1–16 GV300 están enumerados en el HTML web; registrar el cambio de tablas fuente a listas/diagramas.
- [x] Registrar la conversión de tablas fuente GV300/GV58/GV75W a listas y recursos gráficos web.
- [ ] Revisar en captura Chromium M2 la legibilidad, proporción, espaciado y adaptación responsive de listas/diagramas.


## M2 — QA-VIS-060, cotejo detallado de periféricos
- [x] Inspeccionar visualmente manual084–manual090: antena, micrófono, pinout MICP/AGND, ubicaciones, parlante, conexión, buzzer y sensores.
- [x] Comparar asignación fuente del micrófono (rojo→pin 1 MICP; dorado→pin 2 AGND) con texto M2 y registrar su ausencia.
- [x] Comparar detalles de antena, preparación/alimentación del parlante y requisito del módulo de temperatura.
- [x] Rastrear CAN/BCM añadido en sensor de combustible; la búsqueda no encontró esas expresiones en el pasaje fuente de sensores. Referencias separadas de CAN y BCM existen en otros contextos.
- [x] Registrar figuras y triángulos amarillos visibles en las páginas fuente que no están referenciados en los bloques 2.3.2–2.3.6.
- [x] Revisar presentación y responsive en capturas Chromium M2 a 390, 768 y 1366 px (QA-VIS-070).


## M2 — QA-VIS-061/062, botón de pánico y modelos/pines
- [x] Comparar sección de botón de pánico con fuente pp.55–57; registrar condensaciones y adición de referencia naranja no expresada en esa sección.
- [x] Verificar diferencia GV300 pin 10: fuente morado/línea blanca; web morado/línea negra.
- [x] Verificar omisión en GV300 pin 6 de chasis/borne negativo de batería.
- [x] Comparar precaución GV58: versiones sin conector, ausencia de fusible aéreo y secuencia de conexión negativa.
- [x] Comparar procedimiento de conector GV75W; documentar discrepancia entre empalme directo indicado por fuente y desaconsejado por web, pendiente de validación.
- [ ] Validar con responsable técnico/ficha OEM las discrepancias que afectan instrucciones de conexión; esta validación pertenece a la fase técnica posterior y no bloquea el registro de auditoría.


## M2 — QA-VIS-063, marcadores de precaución
- [x] Comparar triángulos amarillos de páginas fuente 12–13 con el recurso y la regla CSS de M2.
- [x] Registrar tamaño CSS fijo 34×34 y diferencia de composición del aviso.
- [x] Comprobar visualmente escala, alineación y adaptación móvil/escritorio en capturas Chromium (QA-VIS-070).


## M2 — QA-VIS-064, configuración de instalación estándar
- [x] Buscar las indicaciones del bloque en todo el HTML fuente convertido; no se localizaron coincidencias.
- [x] Contrastar el bloque con las extracciones DOCX de las siete partes; QA-VIS-069 delimita la coincidencia parcial de Parte IV, párrafo 155.


## M2 — QA-VIS-065, micrófono y parlante
- [x] Comparar asignación de micrófono (rojo→MICP pin 1; dorado→AGND pin 2) y registrar que M2 no la conserva como referencia específica.
- [x] Comparar preparación/aislamiento de uniones, ubicación discreta y condiciones de confidencialidad del micrófono.
- [x] Contrastar el texto de autorización del servicio con la norma editorial: titular del contrato/persona contratante indicada; no ampliar por iniciativa propia a terceros ni añadir requisitos legales.
- [x] Confirmar las cuatro asignaciones del parlante (rojo/positivo, negro/GND, blanco/pin 9, azul/pin 10) y los criterios de ubicación.
- [x] Revisar posición y presentación en Chromium; la ausencia de figuras fuente en M2 se confirma en QA-VIS-070 y permanece registrada en QA-VIS-057/060.


## M2 — QA-VIS-066, figuras de parlante, buzzer y sensores
- [x] Inspeccionar PNG fuente p.14–15 e identificar ilustración de ubicación del parlante y fotografías de buzzer, conjunto de temperatura y sensor de nivel.
- [x] Inspeccionar HTML de M2 2.3.4–2.3.6; no se encontraron referencias de imagen dentro de los bloques.
- [x] Restituir las figuras originales en su contexto y verificar proporción/ubicación responsive; 14 figuras en seis galerías y QA M2 PASS en ocho viewports (C05/C06).


## M2 — QA-VIS-067, buzzer y sensores
- [x] Comparar conductores y referencia de salida del buzzer con fuente p.15.
- [x] Confirmar módulo adicional/configuración del sensor de temperatura; fuente no define pinout en este apartado.
- [x] Confirmar compatibilidad descrita para sensores de combustible (GV300W/GV310LAU), baja frecuencia y variabilidad de instalación.
- [x] Validar visualmente bloques y figuras en 390, 768 y 1366 px; figuras fuente ausentes permanecen registradas (QA-VIS-070).


## M2 — QA-VIS-068, figuras de identificación de modelos
- [x] Comparar página fuente 9 con recursos web de modelos; registrar inversión del orden CalAmp/GMT100.
- [x] Confirmar correspondencia de GV300W, GV310LAU, GV58LAU y GV75W de fuente p.10 con recursos web.
- [x] Revisar tamaño, alineación y responsive de las figuras en capturas Chromium móvil/escritorio (QA-VIS-070).


## M2 — QA-VIS-069, verificación DOCX del bloque de configuración estándar
- [x] Revisar las extracciones textuales de las siete partes DOCX originales.
- [x] Confirmar ausencia de las instrucciones generales de medir antes de cortar, corte diagonal de conductores no utilizados y longitud de reserva.
- [x] Delimitar coincidencia parcial de Parte IV, párrafo 155, al cable del botón de pánico.
- [x] Comparación visual renderizada móvil/escritorio completada con fuente HTML/PDF y web M2; Word Parte I páginas 10–15 también renderizadas (QA-VIS-070).


## M2 — QA-VIS-070, inspección visual renderizada completa
- [x] Renderizar fuente HTML/PDF índices 9–13, 55–57 y 84–90; verificar 918×1188 px y carga de imágenes de fondo.
- [x] Renderizar Word Parte I páginas 10–15 correspondientes a párrafos 199–285; salida 1102×1426 px.
- [x] Capturar manual web M2 a 390×844, 768×1024 y 1366×900 con cuatro acordeones expandidos.
- [x] Verificar 21 imágenes cargadas, cero rotas, cero alt ausentes, cero overflow y cero errores JS/consola.
- [x] Comparar modelos, pines, botón de pánico y periféricos; actualizar trazabilidad sin duplicar QA-VIS-057/059/061/066/068.
- [x] Registrar solapamiento del botón sticky «Contenido» con encabezado 2.3.6 en móvil/tablet.
- [x] Corregir el solapamiento sticky del encabezado 2.3.6 mediante MAN-CORR-C08; Chromium PASS con gap 31–32 px en 320/360/390/430/768/850.
- [ ] Revisar diferencias visuales restantes registradas, fuera del alcance de C08.


## M3 — QA-VIS-071, evidencia visual renderizada
- [x] Renderizar fuente HTML/PDF pp.20–35 (16 páginas) y Word Parte II, párrafos 155–259 (páginas Word 6–15).
- [x] Capturar manual web M3 en 360, 390, 768 y 1366 px, con acordeón principal expandido.
- [x] Verificar 38 imágenes cargadas, cero rotas, cero alt ausentes, tres alt vacíos decorativos, cero overflow y cero errores JS/consola.
- [x] Revisar sección de baterías: las dos fotografías reales están en imagen compuesta; cerrar QA-VIS-013 y mantener diferencia de orden QA-VIS-042.
- [x] Registrar solapamiento sticky y tarjetas estrechas en móvil (QA-VIS-071).
- [ ] Resolver técnicamente secuencia Smart Key/voltaje con responsable/fabricante (QA-VIS-011/012).
- [ ] Verificar si las imágenes de ráchet, llaves métricas, palanca y relé pertenecen a M3 o a M4/M5.
- [ ] Corregir responsive y orden editorial en una fase autorizada posterior.


## M3 — cierre de evidencia visual QA-VIS-072
- [x] Fuente HTML/PDF pp.20–35 y Word Parte II párrs.155–259 renderizados.
- [x] Manual web M3 capturado a 360, 390, 768 y 1366 px; 38 imágenes cargadas, 0 rotas, 0 alt ausentes, 3 alt vacíos decorativos, 0 overflow y 0 errores.
- [x] Verificar que las fotos de baterías sí están presentes en la imagen compuesta; cerrar QA-VIS-013.
- [x] Verificar cobertura cruzada de herramientas y cable coaxial/fibra óptica en M5.
- [x] Registrar la posible ausencia del relé general 12/24 V y mantener QA-VIS-011/012/042 abiertos según corresponda.
- [ ] Resolver diferencias de secuencia, Smart Key, voltaje y orden de figuras en fase autorizada.

## M4 — preparación de auditoría visual
- [ ] Renderizar HTML/PDF páginas fuente 10–12, 35–50 y 84–90; confirmar páginas exactas y correspondencia.
- [ ] Renderizar Word Parte III párrs.194–236 y Parte IV párrs.21–138.
- [ ] Capturar manual web M4 a 360, 390, 768 y 1366 px.
- [ ] Comparar arnés, calibres, puntos de conexión, empalmes, encintado, terminales y periféricos.
- [ ] Revalidar QA-VIS-014–016; revisar imágenes, responsive y pruebas.


## M4 — cierre de evidencia visual QA-VIS-073
- [x] Renderizar HTML/PDF índices 10–12, 35–50 y 84–90 (26 páginas) y Word Parte III párrs.194–236 / Parte IV párrs.21–138 (14 páginas).
- [x] Capturar M4 web en 360, 390, 768 y 1366 px, con cinco acordeones expandidos.
- [x] Verificar 24 imágenes cargadas, cero rotas, cero alt ausentes, cuatro alt vacíos decorativos, cero overflow y cero errores JS/consola.
- [x] Revalidar QA-VIS-014–016: contradicción soldadura/micrófono, sección 4.5 sin imágenes ni pinouts/ubicaciones y «Norma Técnica» Western Union sin referencia.
- [x] Registrar solapamiento sticky y mantener relé general 12/24 V como posible brecha de medio.
- [ ] Corregir hallazgos en una fase autorizada y con validación técnica.

## M5 — preparación de auditoría visual
- [ ] Renderizar fuente HTML/PDF pp.14–20 y Word Parte II párrs.1–151.
- [ ] Capturar manual web M5 a 360, 390, 768 y 1366 px.
- [ ] Revalidar QA-VIS-016/017/018: medidas de herramientas, método de voltaje y duplicación coaxial/fibra óptica/desmontaje.
- [ ] Comparar todas las herramientas, imágenes y medidas con la fuente; revisar ubicación canónica de contenido compartido con M4/M6.


## M5 — cierre de evidencia visual QA-VIS-074
- [x] Renderizar HTML/PDF pp.14–20 y Word Parte II párrs.1–151.
- [x] Capturar M5 web en 360, 390, 768 y 1366 px, con cuatro acordeones expandidos.
- [x] Verificar 33 imágenes cargadas, cero rotas, cero alt ausentes, cinco alt vacíos decorativos, cero overflow y cero errores JS/consola.
- [x] Registrar medidas de herramientas y referencia Ford Escape no respaldadas por fuente (QA-VIS-016).
- [x] Confirmar que la guía de brillo del probador coincide con la fuente p.15 y contradice M3 (QA-VIS-017).
- [x] Revalidar QA-VIS-018: contenidos M4/M5/M6 complementarios, no duplicados sustantivos.
- [ ] Resolver medidas añadidas y discrepancia de voltaje en fase autorizada.

## M6 — preparación de auditoría visual
- [ ] Renderizar HTML/PDF pp.100–108 y Word Parte VII párrs.555–721.
- [ ] Capturar manual web M6 a 360, 390, 768 y 1366 px.
- [ ] Revalidar QA-VIS-019/020/021: método de localización por botón de pánico, figura, umbral de un mes, condiciones REC y contenido adicional.
- [ ] Comparar desmontaje, restauración de circuitos, pruebas, documentación y reactivación.


## M6 — cierre de evidencia visual QA-VIS-075
- [x] Renderizar HTML/PDF pp.100–108 y Word Parte VII párrs.555–721.
- [x] Capturar web a 360/390/768/1366 px con siete acordeones expandidos.
- [x] Verificar 2 imágenes, 0 rotas, 0 alt ausentes, 1 alt vacío decorativo, 0 overflow y 0 errores.
- [x] Confirmar omisión del método/figura del botón de pánico y del umbral de un mes/condición REC (QA-VIS-019/020).
- [x] Cerrar QA-VIS-021: el procedimiento de desmontaje/almacenamiento tiene respaldo en PDF pp.25–28.
- [ ] Corregir QA-VIS-019/020 en fase autorizada.

## M7 — preparación
- [ ] Renderizar páginas fuente de relés, señales, corte de ignición, bomba, BCM y motocicletas.
- [ ] Renderizar Word Parte III/IV/V/VI en rangos técnicos.
- [ ] Capturar web M7 a 360/390/768/1366 px y revisar imágenes/videos.


## M7 — cierre de evidencia visual QA-VIS-076
- [x] Renderizar 33 páginas HTML/PDF y 39 páginas Word de Partes III/IV/V/VI.
- [x] Capturar M7 web a 360/390/768/1366 px con cinco acordeones expandidos.
- [x] Verificar 53 imágenes, cero rotas, cero alt ausentes, un alt vacío decorativo, cero overflow y cero errores.
- [x] Registrar seis iframes (cuatro IDs únicos); capturas negras con enlaces alternativos, reproducción pendiente de verificación real.
- [x] Confirmar imágenes de relé general 12/24 V en M7 y cerrar la brecha heredada QA-VIS-072.
- [ ] Corregir solapamiento sticky y espacios verticales excesivos de galerías.

## M8 — preparación
- [ ] Renderizar páginas fuente 109–115 como contexto y capturar M8 web en cuatro viewports.
- [ ] Verificar trazabilidad de los procedimientos de diagnóstico, reclamos y revisión técnica.
- [ ] Contrastar referencias cruzadas con M4, M5, M6 y M7.


## M8 — cierre de evidencia visual QA-VIS-077
- [x] Renderizar PDF/HTML índices109–115 y capturar web a 360/390/768/1366 px.
- [x] Verificar cuatro acordeones, tres tablas, tres iconos decorativos, cero imágenes rotas, cero alt ausentes, cero overflow y cero errores.
- [x] Confirmar que la tabla principal tiene scroll horizontal con aviso visible en móvil.
- [x] Cotejar el capítulo X «Revisión por falla» y verificar límites de triage.
- [ ] Corregir el solapamiento sticky en móvil/tablet.

## M9 — QA-VIS-078 (cerrado)
- [x] Renderizar fuente PDF/HTML contextual y Word Parte VI/Parte VII.
- [x] Renderizar web M9 en cuatro viewports y expandir los cinco acordeones.
- [x] Confirmar 9.2 incompleto y sin desarrollo en Word consultado.
- [x] Verificar lista de modelos, desinstalación y reactivación.
- [x] Registrar omisión parcial del método del botón de pánico y solapamiento complementario M6/M9.

## M10 — QA-VIS-079 (cerrado)
- [x] Renderizar índices PDF/HTML contextuales 66–73 y 94–98.
- [x] Renderizar M10 web a 360/390/768/1366 px y expandir cinco acordeones.
- [x] Confirmar ausencia de imágenes y cero errores/overflow.
- [x] Registrar falta de fuente directa para fabricantes, glosario y control documental.

## M11 — QA-VIS-080 (cerrado)
- [x] Renderizar GPS Tracker ST.pdf y GPS Tracker ST.docx.
- [x] Renderizar M11 en 360/390/768/1366 px y expandir tres acordeones.
- [x] Verificar pinout, independencia, imágenes, orden de trabajo y pruebas con monitoreo.
- [x] Registrar diagrama incompleto en la etiqueta del pin 87a, secuencia literal \\n y superposición sticky.

## M12 — preparación
- [ ] Renderizar Dashcam_JC371_Manual_v2.pdf y .docx.
- [ ] Comparar 19 acordeones, 29 imágenes, diagramas, cableado, instalación y pruebas.
- [ ] Renderizar M12 en cuatro viewports con todos los acordeones expandidos.

## M12 — resultados de auditoría visual automatizada QA-VIS-088 (2026-12-07)
- [x] Renderizar Dashcam_JC371_Manual_v2.pdf (15 páginas) y .docx (16 páginas convertidas).
- [x] Comparar las 19 secciones/acordeones, las 29 referencias de imagen (28 archivos WebP únicos), tablas, diagramas, cableado, instalación y pruebas frente a las fuentes.
- [x] Renderizar M12 en 360/390/768/1366 px con los 19 acordeones expandidos.
- [x] Confirmar carga de las 29 referencias, cero imágenes rotas, cero alt ausentes/vacíos y cero overflow horizontal.
- [ ] Verificar ampliación manual de imágenes, navegación con teclado y axe; no se consideran ejecutadas por el render visual.
- [ ] Confirmar ubicación y montaje en entorno real autorizado; no se declara validada por esta auditoría.
- **Hallazgos:** QA-VIS-081–087 en la auditoría única. La aceptación Beta física sigue pendiente y no bloquea el cierre de la auditoría observacional.
- **Evidencia:** run 47946450268, artifact 16116716375 (SHA-256 8cf1462c565f5428f786b152caf6ab5869191cb1670870ce635a00a93c400f46).

## M12 — reejecución de QA tras corregir el nombre de capturas (2026-12-07)
- [x] Corregir el prefijo de archivos de evidencia para identificar M12 y no M11.
- [x] Reejecutar workflow: run 47948110709, job 147078795375, SUCCESS.
- [x] Confirmar cuatro capturas web M12 y cero fallos detectados.
- **Artefacto:** 16116703377, `qa-visual-render-m12-dashcam-2`, SHA-256 43b9ffb68e5672e690fac6a5cd4d4a3918e83d4f2b1931bae10734bcad12e2b1.
- La ampliación manual de imágenes, teclado/axe y aceptación en dispositivo físico continúan pendientes.

## M12 — ubicación de montaje pendiente de decisión técnica (2026-12-07)
- [ ] No validar ni marcar como aceptada una ubicación final mientras persista la contradicción fuente QA-VIS-090.
- [ ] Obtener decisión técnica/OEM sobre parte inferior central frente a parte superior central detrás del retrovisor.
- [ ] Después de resolverla, verificar instalación real, visibilidad de cámaras y ausencia de obstrucción del retrovisor/cámara 2 en el vehículo autorizado.


## M2 — MAN-CORR-C06, verificación focalizada posterior a la corrección textual
- [x] Cotejar el pie de la figura de temperatura con Parte VII DOCX ¶118–120: el requisito es «requiere un módulo adicional».
- [x] Corregir la leyenda para que no contradiga el párrafo de 2.3.6.
- [ ] Ejecutar job Chromium focalizado en 320/360/390/430/768/850/1024/1440 px; comprobar cuatro acordeones, seis galerías, 14 figuras, carga/alt, overflow, consistencia del pie y errores JS/consola.
- **Evidencia:** workflow QA visual del commit que incorpora `scripts/qa/m2-peripherals.cjs`; resultado pendiente al crear este registro.
- **Alcance:** el QA visual global previo terminó FAIL con 99 incidencias en 149 ejecuciones y no permite atribuirlas a M2 desde el log resumido. El job focalizado aporta aislamiento; no reemplaza la revisión visual ni declara PASS antes de su ejecución.

## M2 — MAN-CORR-C07, trazabilidad de configuración estándar
- [x] Revisar las siete partes DOCX y el HTML fuente convertido.
- [x] Delimitar coincidencias parciales: Parte IV ¶155 (solo botón de pánico), Parte I ¶318 (aislar conductores no utilizados), Parte III ¶213/220 (dimensionar longitud suficiente/adicional para el recorrido y conexiones definidas).
- [x] Registrar las tres instrucciones sin respaldo directo en `Auditoria_MAN-CORR-C07.md`.
- [x] Conservar el bloque sin cambios; no se recibió aprobación técnica.
- [ ] Obtener fuente técnica o aprobación escrita antes de modificar las instrucciones.


## M2 — cierre MAN-CORR-C06 (2026-12-08)
- [x] Corregir pie de figura de temperatura para coincidir con el requisito de módulo adicional (Parte VII ¶118–120).
- [x] QA Chromium focalizado 320/360/390/430/768/850/1024/1440: 8/8 PASS, 0 incidencias.
- [x] Cuatro acordeones expandidos; seis galerías; 14 figuras; 14 imágenes cargadas y con alt; cero overflow; cero errores JS/consola.
- [x] HTML5 run 47980716720 SUCCESS; navegación/teclado 230/230 PASS.
- [x] axe M2 0 violaciones en 390/1366; revisión manual de nodos incomplete color-contrast: 5.47:1 y 14.82:1.
- **Evidencia:** run 47980716636, artifact 16132575942.

## M2 — MAN-CORR-C08, offset del encabezado 2.3.6
- [x] Confirmar causa: el encabezado 2.3.6 no tenía ID y no recibía el scroll-margin-top móvil aplicado a objetivos identificados.
- [x] Añadir ID único y offset específico de 4.5rem dentro del breakpoint ≤850 px.
- [ ] Verificar con Chromium que el gap entre encabezado y botón sticky sea ≥8 px en seis anchos móviles/tablet.
- **Respaldo CSS previo:** blob 377129f57d2c64446cc270e485e0dae5cb69dfd4.
- **Respaldo HTML previo:** blob 6b6ba36df8fa01ee4ec57d58b8f8d9c665364c98.


## M2 — MAN-CORR-C08, verificación geométrica del encabezado 2.3.6
- [x] QA Chromium PASS en 8/8 viewports; cero incidencias.
- [x] Gap del encabezado frente al botón sticky: 31–32 px en 320/360/390/430/768/850 px.
- [x] Control móvil oculto en 1024/1440 px.
- **Evidencia:** run 47981590596, artifact 16132737052.

## M1–M12 — MAN-CORR-C09, auditoría del offset sticky común
- [x] Identificar encabezados sin ID en M3/M4/M7/M8/M9/M11 y contrastar con hallazgos Beta QA-VIS-071/073/076/077/078/080.
- [x] Confirmar causa CSS común: scroll-margin-top no alcanza h2/h3/h4 sin ID.
- [ ] Extender el offset responsive a todos los encabezados h2/h3/h4 dentro de main.
- [ ] Verificar geometría Chromium de todos los encabezados afectados en 390/768 px; conservar C08 M2 PASS.


## M1–M12 — MAN-CORR-C09, implementación del offset sticky común
- [x] Extender scroll-margin-top de 4.5rem a h2/h3/h4 dentro de main en el breakpoint móvil/tablet.
- [x] Conservar el ID de M2 y retirar la regla CSS específica redundante.
- [x] Añadir prueba Chromium que recorre encabezados de M3/M4/M7/M8/M9/M11 a 390/768 px.
- [ ] Obtener resultado Chromium; todos los encabezados deben mantener gap ≥8 px frente al botón sticky.


## MAN-CORR-C09 — resultado parcial y repetición de QA
- [x] Recorrer 284 encabezados de M3/M4/M7/M8/M9/M11 en 390/768 px; todos con gap mínimo 31 px.
- [x] Identificar dos avisos `compute-pressure` procedentes de reproductores YouTube en M7, ajenos a la página principal.
- [x] Ajustar el reporte para conservarlos como avisos externos documentados; los demás errores siguen siendo bloqueantes.
- [ ] Repetir Chromium y confirmar PASS sin incidencias de la página principal.


## M11 — MAN-CORR-C10, ST-907
- [x] Comparar pinout web con la capa de texto de GPS Tracker ST.pdf p.1 y extracción DOCX.
- [x] Complementar alt y pie de figura para identificar pin 87a como cable azul; la fuente no especifica su uso en ese punto.
- [x] Corregir la secuencia literal `\n` entre el párrafo y la figura.
- [ ] Confirmar con ficha OEM/responsable técnico si pin 87a debe permanecer sin uso; no modificar esa instrucción sin aprobación.
- [ ] Ejecutar QA Chromium M11 y HTML5 posterior al cambio.


## MAN-CORR-C09 — ampliación de prueba de títulos principales
- [x] Detectar h1 M11 superpuesto: botón sticky top 8/bottom 56 px, h1 top 16/bottom 72 px.
- [x] Incluir h1 de header y main en el offset responsive de 4.5rem.
- [x] Ampliar prueba a M1–M12 y encabezados h1/h2/h3/h4 en 390/768 px.
- [x] Hacer que QA visual M11 falle ante focus.overlap=true y activar workflow ante cambios CSS.
- [ ] Ejecutar QA ampliado; todos los títulos deben quedar ≥8 px debajo del botón.


## MAN-CORR-C09 — cierre de offset sticky h1–h4 (2026-12-08)
- [x] QA Chromium M1–M12 en 390/768 px: 24 páginas, 448 encabezados, 0 incidencias, 0 avisos externos.
- [x] Gap mínimo 31 px en todos los encabezados h1/h2/h3/h4 frente al botón sticky.
- [x] Render M11: focus.overlap=false en 360/390/768/1366; tres imágenes cargadas, cero rotas/alt ausentes, cero overflow y errores.
- [x] HTML5 PASS; CSS conformance PASS; navegación 230/230 PASS; QA M2 focalizado PASS.
- **Evidencia sticky:** artifact 16133677196. **Evidencia M11:** artifact 16134895107.

## MAN-CORR-C10 — cierre descriptivo/HTML ST-907
- [x] Alt y figcaption identifican pin 87a como cable azul conforme a GPS Tracker ST.pdf p.1.
- [x] Literal `\n` eliminado.
- [x] QA M11 4/4 viewports PASS; tres imágenes cargadas, cero rotas, cero alt ausentes, cero overflow, cero errores JS/consola.
- [x] QA sticky verifica fila 87a Azul y ausencia del literal.
- [ ] BLK-006: confirmar técnicamente si pin87a debe permanecer sin uso. No cambiar la advertencia hasta aprobación.


## M12 — MAN-CORR-C11, correcciones estructurales y visuales
- [x] Reubicar encabezados 01–06 junto a sus secciones y colocar tabla de parámetros bajo 03 / Información de operación.
- [x] Diferenciar patrones LED rojo, verde, azul y blanco según PDF p.3.
- [x] Retirar duplicación de marcadores en pasos 1–3; conservar numeración de fotografías.
- [x] Agrupar fotos de pasos 1 y 3 en pares horizontales en tablet/escritorio y verticales en móvil.
- [x] Eliminar captura celular duplicada y texto OCR; reagrupar equipo + captura con marco y alt/captions; limitar captura a 340 px.
- [x] Reubicar encabezado 4.7 después de 4.6.
- [ ] Ejecutar QA Chromium 390/768/1366 y revisar capturas.


## MAN-CORR-C11 — diagnóstico de primera ejecución
- [x] Orden de secciones/tabla, secuencia 4.6/4.7, duplicados, pares, figura celular, límite 340 px, imágenes/alt y overflow PASS en 390/768/1366.
- [x] Identificar error del selector QA: aria-label en el div contenedor, no en table; corregido el selector sin modificar contenido.
- [ ] Repetir Chromium y confirmar tabla LED Rojo/Verde/Azul/Blanco.


## MAN-CORR-C11 — legibilidad de tabla LED móvil
- [x] Detectar compresión de las cuatro columnas en captura móvil.
- [x] Añadir ancho mínimo de 760 px al table dentro de contenedor desplazable.
- [ ] Confirmar scroll interno en 390/768 px y ancho legible en escritorio; sin overflow del documento.


## MAN-CORR-C11 — accesibilidad de M12
- [x] Cambiar títulos principales 01–06 a h2 y conservar 4.1/4.7 como h3.
- [x] Aumentar contraste del pie de figura del marco telefónico.
- [x] Marcar patrones LED como decorativos (aria-hidden) y dejar color/estado en celdas semánticas.
- [x] Oscurecer verde LED para mejorar contraste.
- [ ] Repetir axe-core y Chromium con scroll de tabla LED.
