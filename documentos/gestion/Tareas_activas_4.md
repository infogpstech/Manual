# Tareas activas — continuación 4

Continúa Tareas_activas.md, Tareas_activas_2.md y Tareas_activas_3.md. Esta continuación evita superar el límite normativo de 10,000 caracteres.

## MAN-UX-AUD-014 — inventario estructural M1–M10
- Conteo estático de encabezados, acordeones, imágenes y atributos alt en los diez módulos.
- M3: 22 imágenes, 2 sin alt; M4: 16, 5 sin alt; M7: 7, 1 sin alt.
- M6, M8, M9 y M10 presentan estructura relativamente escasa y requieren cotejo de cobertura (no expansión automática).
- Conteos son preliminares; el parser de imágenes de M1 produjo conteo incompleto.
- Sin cambios a módulos.

## MAN-UX-AUD-015 — enlaces de retorno
- 16 enlaces con hash `#intro_manual_borrador_i` no encontrado: M2 (3), M3 (1), M4 (4), M5 (4), M7 (1), M8 (1), M9 (2).
- navegación.js intercepta TOC, pero no estos links.
- Verificación estática no detectó archivos relativos ausentes en árbol; falta browser/network test.
- Acción: reemplazar por destino existente y verificar.

## MAN-UX-AUD-016 — responsive CSS
- Tablas: falta wrapper/overflow explícito global; revisar una por una.
- Acordeones: revisar wrapping y overflow de títulos largos.
- Figuras: validar float/secuencia y orden de lectura.
- reduced-motion: JS smooth-scroll no consulta preferencia de forma explícita.
- Contraste, teclado, lector de pantalla, scroll y viewport real pendientes.
- No se modificó CSS ni JS.

## Continuidad de auditoría
- Auditar el manual como una sola fuente continua, sin asignar módulos por nombres de fragmentos.
- Cotejar el restante de Parte II–VI y figuras, formularios, tablas y referencias; completar matriz global.
- Resolver contradicciones técnicas con fuente OEM/validación interna; no inventar ni editar procedimientos riesgosos.
- Corregir links/alt/estructura editorial únicamente después de confirmar destino/imagen y respaldo.
- Auditoría real de Android, navegador escritorio, zoom, lector de pantalla y WCAG sigue pendiente por ausencia de entorno de prueba.


## MAN-UX-AUD-017 — accesibilidad de imágenes
- Ocho imágenes técnicas/documentales carecen de alt (M3:2, M4:5, M7:1); inspeccionar antes de describir. Diez iconos de warning con alt vacío se consideran decorativos si redundantes al texto. IDs duplicados no detectados en módulos. Conteo M1 anterior descartado como incompleto.


## MAN-UX-AUD-018 — reduced motion
- `navigation.js` y `main.js` usan `scrollIntoView` smooth explícito; no consultan `prefers-reduced-motion`. Añadir lógica y verificar normal/reducido. No se modificó JS.


## MAN-UX-AUD-019 — accordion/panel
- Comprobación textual aproximada: 29 acordeones en M1–M10, no se detectó asociación control/panel cuestionable. Confirmar DOM y comportamiento con browser real. Sin cambios.


## MAN-UX-AUD-020 — jerarquía headings
- Auditoría estática h1–h6 detecta sidebar h2 antes del h1 principal, saltos de niveles (M2/M3/M4/M7 h1→h3; M5/M8 h1→h4), uso h5 en M7 y texto de contenido embebido en heading M3. Normalizar, separar sidebar/landmark y comprobar lector de pantalla. No se modificó HTML.


## MAN-UX-AUD-021 — granularidad TOC
- El TOC lateral se construye a partir de accordion; M3 reúne recepción/inspección/comunicación en una única entrada. Evaluar anchors selectivos por subtema, sin sobrecargar ni fragmentar el manual. No se modificó JS/HTML.


## MAN-UX-AUD-022 — ARIA accordion
- Paneles sin ID detectados: M6 3/3; M7 3/5; M10 3/3. `main.js` no asigna `aria-controls` si falta ID. Añadir IDs y validar. Sin cambios HTML/JS.


## MAN-UX-AUD-023 — tablas
- M1 (4 columnas) y M8 (2 columnas) presentan encabezados y cuerpo semánticos; CSS no tiene wrapper/estrategia de overflow. Probar móvil/zoom y ajustar. Sin cambios.


## MAN-UX-AUD-024 — consolidación de matriz
- La matriz repite rangos 367–464, 465–481, 806–829, 830–855 y 856–880 en bloques de ampliación. Separar una vista consolidada del historial, preservando registros. No se modificó la matriz.


## MAN-UX-AUD-025 — acceso a fuente
- DOCX II–VI devuelve texto vacío por acceso binario; búsqueda Library no recuperó originals. Cotejo previo basado en extractos/recortes. Recuperar fuente accesible y revisar página/figura/tabla antes de declarar auditoría exhaustiva cerrada. No se modificó contenido.


## MAN-UX-AUD-026/027 — modal móvil y movimiento
- Panel móvil visualmente modal (backdrop/trap), pero sin semántica de diálogo declarada; revisar role/modal, anuncio y foco en cierre por overlay.
- Confirmado: JS smooth-scroll explícito no respeta actualmente reduced-motion de CSS; corregir helper de scroll tras completar audit/verificar respaldo.
- No se hicieron cambios de código. Pruebas reales de lector de pantalla y browser siguen pendientes.


## MAN-UX-AUD-028 — skip link
- En M1–M10 no se detectó enlace para saltar directamente al contenido principal. Añadir uno consistente con foco visible y destino al `<main>`; probar teclado/lector. Sin cambios.


## MAN-UX-AUD-029 — consistencia del botón lateral
- `navigation.js` modifica textContent del botón en páginas de módulos, lo que reemplaza markup/icono; portada mantiene SVG. Estado aria-expanded inicial/desktop requiere revisar sincronización.
- Proponer icono persistente y actualización de label/estado sin destruir markup. Sin cambios.


## MAN-UX-AUD-030 — disposición automática de imágenes
- `image-layout.js` manipula contenedores directos de panel/text-block; agrupa consecutivos en secuencia y aplica floats alternos a imágenes aisladas.
- No se comprobó defectuoso, pero requiere validación de orden visual/lectura y comportamiento responsive. Sin cambios.


## MAN-UX-AUD-031 — asegurar el área de trabajo antes de inspección
- Fuente auxiliar: `Modulo 1.pdf`, página impresa 25, sección 3 e infografía.
- M3 omite el paso y cinco verificaciones: estacionamiento correcto, apertura completa de puertas, área sin tránsito de personas, ausencia de trabajos simultáneos (reparación/lavado/accesorios) y capacidad de encendido.
- Fuente primaria recuperada: Manual Borrador.pdf, página impresa 25, sección 3 e infografía de cinco pasos. DOCX Parte III sigue sin acceso textual directo, pero el PDF fuente permite verificar los cinco controles.
- M3 contiene una preparación general del área, pero no explicita los cinco controles completos. Incorporarlos dentro de «3. Recepción del Vehículo» bajo «Preparación y aseguramiento del área de trabajo»: estacionamiento correcto, apertura completa de puertas, lugar sin tránsito de personas, inactividad de reparaciones/lavado/instalación de accesorios y capacidad de encendido.
- La infografía del PDF p.25 no está publicada en M3; su recuperación visual queda pendiente de autorización y carga binaria verificable. No sustituirla por una imagen distinta.
- Estado: implementación textual completada; infografía fuente Parte II image16 recuperada pero pendiente de publicación; QA real pendiente.


## MAN-UX-AUD-032 — completar inspección visual interior y evidencia fotográfica
- Fuente primaria: Manual Borrador.pdf, página impresa 26, sección 4 e infografía; contexto de secuencia contrastado con páginas 24–32.
- M3 omite el control previo de ocho componentes del habitáculo, el registro de pertenencias visibles del cliente y la obligación de documentar anomalías/daños/faltantes en la orden con evidencia fotográfica.
- Alcance: insertar una sección principal 5 «Protocolo de Inspección Visual Interior del Vehículo» después de «Aproximación Inicial con el Cliente» y antes del procedimiento estándar; incluir los ocho componentes, pertenencias y registro fotográfico. Mantener separada la revisión física interior posterior.
- La sección nueva recupera el ordinal 5 omitido. Por ello, los encabezados existentes que MAN-UX-EDT-147 había renumerado a 5–8 deben volver a 6–9, con sus data-toc-label alineados. La comparación de fuente completa demuestra que el 5 no debía eliminarse, sino incorporarse.
- No publicar la infografía fuente image17 sin confirmación de derechos y un flujo de carga binaria verificable; el contenido textual se implementa sin duplicar recursos.
- Estado: implementación y recurso gráfico de inspección interior referenciado en M3; identidad binaria con Parte II image17 pendiente de confirmar; QA real pendiente.


## MAN-UX-AUD-033 — completar inspección física exterior
- Fuente primaria: Manual Borrador.pdf, página impresa 31, sección 10.2 e infografía.
- M3 ya contiene las vistas frontal/trasera y una descripción general de carrocería, faros, retrovisores, insignias y llantas. Faltan criterios explícitos de parabrisas delantero/trasero, VIN, defensas, guardafangos, copas, esquinas, paneles con rayones/golpes y luces de freno/reversa.
- Alcance: ampliar la lista existente en la sección 8, junto a las imágenes exteriores, sin duplicar la descripción general. Registrar los detalles en la orden de trabajo.
- Estado: implementación y revisión estática completadas; QA responsive/teclado real pendiente.


## MAN-UX-AUD-034 — recuperar protocolo de higiene y limpieza
- Fuente primaria: Manual Borrador.pdf, página impresa 37, apartado 4.4 «Higiene y Limpieza Durante y Después de la Instalación».
- M4 ya tiene un checklist parcial en «Verificación Post Instalación» → «5. Herramientas y limpieza», pero omite las reglas de higiene durante el trabajo, protección de superficies, organización de herramientas, manejo de residuos y el protocolo completo de limpieza antes de la entrega.
- Destino: ampliar el bloque existente en M4, que ya es el punto de control previo a devolver el vehículo. Mantener el checklist actual y añadir las medidas fuente durante la instalación y al finalizar.
- Estado: implementación y revisión estática completadas; QA responsive/teclado real pendiente.


## MAN-UX-AUD-035 — consolidación pendiente de estilos del título de portada
- Auditoría: assets/css/style.css contiene reglas repetidas para `.cover-copy h1` y `.cover-copy .portal-subtitle` en los bloques base, móvil y MAN-UX-010.
- El resultado de cascada actual es: H1 centrado, tamaño desktop `clamp(2rem,5vw,3.3rem)`, line-height 1.12, letter-spacing -.025em; móvil `clamp(1.85rem,8vw,2.65rem)`. Subtítulo centrado, tamaño `clamp(1rem,1.5vw,1.15rem)`, line-height 1.65 y max-width 48ch. El HTML conserva el salto de línea «Manual de capacitación / Técnica».
- Alcance: consolidar solo estas reglas, conservar exactamente el resultado calculado, el comportamiento móvil y la estructura de dos líneas. No alterar la composición de portada ni otros estilos.
- Estado: consolidación CSS y QA comparativa completadas; QA del sitio publicado pendiente.


## MAN-UX-AUD-036 — restituir comunicación de fallas eléctricas al responsable
- **Estado:** implementación y revisión estática completadas; QA responsive/teclado global pendiente.
- Fuente primaria: Manual Borrador.pdf, página impresa 28, advertencia de «Verificación de Funciones Eléctricas».
- M3 indica revisar los componentes eléctricos y registrarlos en la orden, pero omite reportar las anomalías al cliente, a un superior o al encargado.
- La ilustración funcional del habitáculo está presente en M3. El texto «Importante» asociado a esa verificación es el punto de inserción; no se crea una imagen ni se duplica la advertencia general de inspección interior.
- Alcance: ampliar una sola frase para incluir el reporte de anomalías al responsable y su registro en la orden de trabajo, manteniendo la ubicación y el resto del contenido.
- Estado: auditada y respaldada; implementación pendiente.


## MAN-UX-AUD-037 — corregir numeración de inspección interior
- Fuente primaria: `Manual Borrador.pdf`, página impresa 30, secciones 9.1 «Condiciones Generales del Interior» y 9.2 «Revisión de Herramientas».
- M3 pasa de «I. Condiciones Generales del Interior» a «III. Revisión de Herramientas», sin subsección II. La fuente confirma que se trata del segundo subapartado; la numeración romana correcta en M3 es «II».
- Alcance: cambiar únicamente el ordinal III→II, conservando el texto del encabezado, su ubicación y la estructura existente.
- Estado: implementación y revisión estática completadas; QA responsive/teclado real pendiente.


## MAN-UX-AUD-038 — normalizar secuencia de prevención de accidentes en M5
- Hallazgo: el acordeón «8.1. Prevención de Cortocircuito y Manejo de Herramientas» aparece después de «9. Prevención de Accidentes».
- Decisión tras revisar ambos bloques: el contenido 8.1 desarrolla prevención de cortocircuitos, manejo seguro de herramientas, identificación de cables sensibles y técnicas de desmontaje; es una ampliación directa de «9. Prevención de Accidentes», no de las medidas personales/vehiculares del apartado 8. Además, el cierre del apartado 9 indica expresamente que se preste atención a la siguiente sección.
- Alcance: conservar el orden y renombrar el subapartado a «9.1. Prevención de Cortocircuito y Manejo de Herramientas». Mantener ID y contenido; comprobar índice automático y enlaces.
- Estado: implementación y revisión estática completadas; QA responsive/teclado real pendiente.


## Revisión cruzada M4–M10 — 2026-12-01
- Reconfirmados los hallazgos de contenido, estructura y accesibilidad ya documentados para M4, M6, M7, M8, M9 y M10.
- No se creó un nuevo ID porque los problemas encontrados ya tienen registro previo; evitar duplicados.
- DOCX Partes II–VII continúan sin extracción textual verificable por GitHub; el cotejo completo sigue condicionado a recuperar una fuente legible/aprobada.
- Sin cambios HTML/CSS/JS.

- **Resultado:** ordinal corregido de III a II, según PDF p.30 §9.2; comparación inversa PASS; 0 IDs duplicados; HTML balanceado; Code Review favorable.
- **Commit funcional:** `9b35ddf60b0ed8e7668c35fe9daf96b7cf61d463`.

- **Resultado:** se recupera el reporte de anomalías al cliente/superior/encargado y el registro en la orden; comparación inversa PASS; Code Review estático favorable.
- **Commit funcional:** `a7c27eb4aca5be5fa9ee2c3921654737acce461a`.

- **Resultado MAN-UX-AUD-032:** nueva sección 5 insertada con ocho componentes, pertenencias visibles y evidencia fotográfica. Secuencia principal 1–9 restaurada; comparación inversa PASS; Code Review favorable.
- **Commit funcional:** `2c09b2017ddecc950294b3242c3007425c124196`.
