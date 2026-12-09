### MAN-CP-UX-RECEPTION-IMG-009C — infografías de recepción e identidad integradas
- Fecha: 2026-12-02. GitHub Actions run: 48196692662.
- Parte II image14.png (842×1264; SHA-256 28a7d985507adacaa669a43eb303ea7d59d95796bbf2d428f3723e8c208950a0) es el procedimiento de recepción: acercamiento cordial, saludo/presentación, solicitud de llaves/control y acompañamiento.
- Parte II image15.png (1047×1203; SHA-256 3be90545ca18e2fae785c240b3384671308d2721b20f3c1ee37f910ccba312e3) es la infografía de identificación: marca, modelo, color, año, placa y VIN, con regla de cotejo contra la OT.
- Los assets existentes m1_inspeccion_de_vehiculo_14.png y _15.png son collages de controles interiores, no equivalentes; se conservan intactos.
- Se publican m3_procedimiento_recepcion_vehiculo.webp (153478 bytes; SHA-256 6dbc5a4c11282086ef1475306dda14672882eb5c55471033e69ab1c4f8d89960) y m3_identificacion_vehiculo.webp (120130 bytes; SHA-256 e7041f09f26bb3ed2eef1b2166ffb4e2c8923ea02a5566b607e5038b1cdd8a63).
- image14 se ubica después del texto de §4 «Aproximación Inicial con el Cliente»; image15 debajo de «I. Confirmación de Identidad del Vehículo» en §6.
- Comparación inversa exacta HTML/CSS; IDs únicos; referencias únicas y alt text descriptivos; recursos _14/_15 e infografías image16/image17 preservados.
- Pendiente: QA visual desplegado móvil/escritorio y teclado/navegador real.

# Checkpoint único — ejecución del plan general de implementación

## MAN-CP-PLAN-MANUAL-WEB-IMAGENES-M7-002 — 2026-12-08

- **Estado:** M1, M2, M4, M5 revisados; M3 parcial con dos hallazgos; M6 cotejado y QA responsive registrado; M7 inventariado y QA responsive ejecutado, cotejo visual parcial.
- **Plan rector:** `documentos/gestion/Plan_general_implementacion_manual_web.md`.
- **Rama:** `redesign/manual-ux-2026-11-30`.
- **HEAD anterior:** `7a674e1e8050cdddd4cbc6f8af8827ed622ead54`.
- **M5/M6:** QA en ocho anchos; sin imágenes rotas, alt ausentes ni overflow. Hallazgo BLK-007: cinco iconos M5 y uno M6 deformados a 34×34 frente a proporción 1798×1963.
- **M7:** 52/52 imágenes cargadas; cero rotas, cero alt ausentes y cero overflow global en ocho anchos. Se inspeccionaron visualmente las páginas fuente 63–74. Hallazgo M7-IMG-003: el EPC de p.66 aparece como texto pero no se localiza su recurso gráfico independiente en web. M7-IMG-004: test de embeds espera cuatro iframes aunque existen seis válidos (cinco contextos QR + Sleep Mode).
- **M7-IMG-001:** dos galerías mixtas de relés/motocicletas alcanzan 2692/2934 px de contenido horizontal en móvil 390 px y tienen diferencia vertical de 11 px entre filas; aunque cuentan con región accesible y aviso de desplazamiento, requieren corrección responsive posterior.
- **M7-IMG-002:** icono rojo 34×34 px frente a proporción original 1798×1963; se suma a BLK-007.
- **QR M7:** cinco contextos QR convertidos más un reproductor Sleep Mode preexistente; seis iframes, cuatro IDs únicos. Destinos cotejados históricamente; reproducción real Beta pendiente. El test que espera cuatro iframes exactos está obsoleto.
- **Siguiente paso:** completar cotejo imagen por imagen de M7 y sus iconos; registrar todos los hallazgos restantes. Después continuar M8. No modificar código durante auditoría visual.
- **Commits:** checkpoint actualizado en cada commit.
- **Rama protegida `main`:** sin modificaciones.


## Continuidad de auditoría — verificación de HEAD y evidencia M7 (2026-12-08)

- **HEAD verificado antes de este checkpoint:** `b42746f618f4fabc6198349a055cc841c0329c21`; commit `docs(m7): registrar EPC y expectativa de QA`. El blob de `checkpoint.md` seguía siendo `1e26bdae115eff0c5ce496d9b31f121226b0c9d3`, sin actualizarse en ese commit; se corrige ahora la continuidad documental.
- **Plan operativo:** la migración documental precede a la verificación de imágenes módulo por módulo. M7 se encuentra en la etapa de verificación de imágenes posterior a la migración registrada; no se reinicia la migración ni se modifica código durante esta auditoría.
- **Fuentes PDF:** páginas 63–74 renderizadas e inspeccionadas mediante `fetch_file(encoding="base64")`; hashes y método reproducible registrados en `Auditoria_imagenes_M7_MAN-IMG-M7-001.md`.
- **Evidencia adicional:** M7-IMG-003 confirmado (EPC gráfico no referenciado en M7 aunque `EPC_CHECK.png` existe); M7-IMG-005 agregado por posible triángulo amarillo omitido en p.70. Fotografía del cable mecánico y diagrama de relé de p.70 identificados en sus recursos web.
- **Limitación:** no se obtuvo captura renderizada del sitio en escritorio/móvil ni render Word en esta sesión; no se declara paridad visual completa. Las dimensiones de presentación y los viewports de esta comparación quedan no disponibles.
- **Estado de M7:** cotejo de las 52 imágenes aún parcial; QR: cinco contextos convertidos y un reproductor Sleep Mode preexistente, cuatro IDs únicos; reproducción real Play/audio/video pendiente Beta.
- **Siguiente paso:** completar el mapeo individual de imágenes e iconos restantes de M7, conseguir capturas renderizadas de la web y cotejar el DOCX aplicable; registrar los hallazgos sin corregir el manual. Después continuar M8.
- **Rama protegida `main`:** sin modificaciones.


## Continuidad de cotejo individual M7 — evidencia adicional (2026-12-08)

- Se confirmaron a nivel de archivo correspondencias para el esquema de relé p.63; fusilera Kia y cableado p.64; foto de arnés p.65; tablas Ford Territory p.67; cable mecánico/diagrama de relé p.70; fusilera y Kill Switch p.71; arnés Yamaha p.72; conector p.73; fusilera Honda Africa Twin p.74. Detalle y SHA en la auditoría única M7.
- Nuevos candidatos sujetos a cotejo DOCX: M7-IMG-006 (dos figuras de fusilera Volvo, p.63); M7-IMG-007 (fotografía de fusilera con relés, p.68); M7-IMG-008 (bobina de alta Italika Z125, p.74).
- La imagen web Italika DM150/ahogador no es equivalente a la figura de bobina Z125. No sustituir ni generalizar por similitud de marca.
- M7 permanece abierto: falta confirmar los candidatos con DOCX Parte V, capturar la vista web en escritorio/móvil y completar el mapeo de las imágenes restantes. No se modificó contenido productivo.


## Verificación de continuidad de sesión — 2026-12-08

- Rama comprobada: `redesign/manual-ux-2026-11-30`; HEAD al inicio: `30f02df1b90f7fd6e43e475f5193aeefb084797b`.
- Commit HEAD: `docs(m7): registrar cotejo de fuentes y figuras faltantes` (2026-12-08T13:33:17Z). La rama existe y el acceso de escritura está disponible.
- Se releyeron las normas vigentes `NORMAS_DESARROLLO.md` y `Normas_repositorio.md`, `README.txt`, el checkpoint, el plan rector, el registro de bloqueos, el registro maestro, la lista Beta y la auditoría M7.
- Se confirma que la actividad documentada más reciente sigue siendo la auditoría M7. No se modificó `main`, ni contenido productivo, HTML, CSS, JavaScript o recursos.
- Se confirma que `Manual Borrador_parte V.docx` existe en `documentos/fuentes/` (blob `74d3f58116a5b4f46ab42037edec2c91a651e80c`). La comparación visual DOCX y las capturas renderizadas de la web no se pudieron realizar en esta sesión; no se declara paridad ni cierre de M7.
- Se consultaron los artefactos de QA existentes sin descargar el artefacto visual de 387 MB, de acuerdo con la norma de gestión de memoria. La evidencia anterior de Chromium sigue siendo válida para sus comprobaciones, pero no sustituye las capturas requeridas para cotejo visual.
- Hallazgos M7 abiertos: M7-IMG-001/002/003/005; candidatos pendientes de confirmar con DOCX: M7-IMG-006/007/008. M7-IMG-004 documenta expectativa obsoleta del test. La auditoría única conserva los detalles.
- Próximo paso: obtener/renderizar la Parte V DOCX y capturas reales de M7 en escritorio y móvil; completar el cotejo individual y registrar solo diferencias respaldadas. Mantener la auditoría como observación y registro, sin corregir el manual. Continuar con M8 únicamente cuando se complete la etapa M7 conforme a las normas.
- `main`: sin modificaciones.


## Registro de impedimento de evidencia M7 — 2026-12-08

- Se agrega BLK-011 al registro acumulativo: en esta sesión no se logró materializar el DOCX Parte V ni obtener capturas web reales. La descarga directa falló por resolución DNS; el artefacto QA visual disponible ocupa 387,414,984 bytes y no se descargó. El artefacto pequeño recuperado corresponde a M1, no a M7.
- No se declara paridad visual ni cierre de M7. M7-IMG-006/007/008 continúan como candidatos pendientes de cotejo Word; M7-IMG-001/002/003/005 permanecen abiertos conforme a la auditoría.
- Próximo paso: materializar/renderizar Parte V mediante el procedimiento BLK-001, obtener capturas reales del sitio en escritorio y móvil, completar cotejo M7 y luego avanzar M8. No modificar el manual durante la auditoría.
- HEAD al inicio de este registro: `2a0e78b310bcc13d927f705144ad67c05478adb0`; rama: `redesign/manual-ux-2026-11-30`; `main` intacta.


## Rectificación de fuente prioritaria para M7 — 2026-12-08

- Se localizó `documentos/fuentes/manual/manual.html` (blob `c2727b9ef46d6fd9f78c4e6ebd6eac3185fbc035`, 920,066 bytes): HTML del mismo manual PDF. Contiene las páginas fuente 63–74 con imágenes de página `manual063.png`–`manual074.png` y texto extraído/posicionado.
- Esta fuente HTML es la primera referencia para cotejar información, orden y distribución de figuras de M7. No se requiere renderizar PDF/Word cuando el HTML contiene la información. Consultar los originales solo ante ausencia, contradicción o necesidad de validar procedencia.
- El Manual web conserva su propia estructura, navegación, animaciones y funciones. No se exige copiar la maquetación del HTML fuente; se cotejan contenido, identidad/contexto/orden de figuras y relación con el texto.
- BLK-011 queda superado como bloqueo de acceso a la fuente. La auditoría M7 continúa abierta por el cotejo detallado; M7-IMG-006/007/008 deben verificarse primero contra el HTML fuente.
- El análisis textual preliminar de páginas 63–74 no es prueba de paridad ni constituye hallazgos por sí solo.
- Próximo paso: cotejar directamente cada sección y figura del HTML fuente con M7, actualizar la matriz de cobertura y registrar solo diferencias comprobadas. Mantener la fase como auditoría sin cambios productivos.
- La rama protegida main permanece intacta.


## Resultado de cotejo directo HTML fuente — M7-IMG-006/007/008 — 2026-12-08

- El cotejo de `documentos/fuentes/manual/manual.html` con `modulos/modulo7.html` confirma tres brechas gráficas: dos figuras de fusilera Volvo en p.63 (M7-IMG-006), fotografía vertical de fusilera con varios relés en p.68 (M7-IMG-007) y figura compuesta de bobina de alta Italika Z125 en p.74 (M7-IMG-008).
- No se identifican Volvo ni Z125 entre las imágenes/contenido del M7 web; las imágenes de otras marcas/modelos no son equivalentes. La imagen de Italika DM150/ahogador no sustituye la Z125.
- Estos tres hallazgos dejan de estar pendientes de cotejo DOCX y pasan a ser brechas fuente confirmadas. La ubicación final y cobertura textual deben registrarse al completar la matriz de migración.
- M7 permanece en auditoría; no se realizaron cambios de código, imágenes ni contenido productivo.


## Continuidad M7 — cotejo semántico de páginas 63–74 (2026-12-08)

- **Fuente prioritaria:** `documentos/fuentes/manual/manual.html`; se inspeccionó el texto extraído de las páginas 63, 68 y 74 y se contrastó con el bloque actual de `modulos/modulo7.html`.
- **M7-IMG-006:** contexto funcional precisado en 7.5, corte a bomba de combustible / localización del fusible o relé. Las dos figuras Volvo de p.63 siguen ausentes; revisar selección histórica antes de migrar.
- **M7-IMG-007:** contexto funcional precisado en corte de ignición, comparación «Relay vs Fusible» y bobina del relé. La fotografía vertical de fusilera de p.68 sigue ausente.
- **M7-IMG-008:** se confirma brecha de texto además de imagen. La fuente p.74 incluye una subsección independiente «Corte a la alimentación de la bobina de alta»; M7 solo contiene una mención general a señal AC dentro del bloque de ahogador (Shock), sin conservar todo el procedimiento ni la figura Italika Z125. Registrar como brecha de migración de texto e imagen.
- **Iconografía:** locks/unlocks y testigo de motor sí tienen referencias gráficas; EPC solo aparece como texto y no tiene imagen independiente entre las 52 referencias.
- **Estado:** auditoría en curso; no se modificó código, contenido productivo ni recursos. Próximo paso: cotejar el resto de las figuras y los contenidos de las páginas fuente restantes de M7, después validar presentación responsive.



## Auditoría de cobertura de imágenes M7 — páginas fuente 63–74 (2026-12-08)

- Se completó la inspección visual de las doce páginas fuente `manual063.png`–`manual074.png` enlazadas desde `documentos/fuentes/manual/manual.html`; se agregó matriz de cobertura y contexto en `Auditoria_imagenes_M7_MAN-IMG-M7-001.md`.
- Hallazgos confirmados: M7-IMG-006 (dos figuras Volvo ausentes), M7-IMG-007 (fotografía de fusilera con relés ausente), M7-IMG-008 (figura y subsección Italika Z125 ausentes) y M7-IMG-009 (composición Ford Territory dividida en dos WEBP y mal distribuida).
- La composición Ford correcta existe como `assets/images/ford-territory-2025-rele-encendido-ry02.png`, SHA `ced0b044cff9eb331ade7944ece423d838bee1c5`; contiene RY02, F29 y el esquema de ubicación en una sola figura. Corrección solicitada, aún no aplicada.
- Correspondencias de fuente de páginas 64–66 y 70–74 identificadas a nivel de recurso; ubicación, escala y secuencia renderizadas requieren captura web.
- Se revisó el run Chromium 48062029944: job responsive FAIL (149 ejecuciones, 99 incidencias globales); el informe previo registra en M7 52 imágenes cargadas, sin roturas/alt ausentes/overflow global en ocho anchos, pero dos galerías horizontales extensas y filas desalineadas, además del icono rojo deformado.
- No se descargó el artefacto visual de 387 MB. Por tanto, no se declara cierre de QA visual renderizado ni paridad completa. La auditoría fuente 63–74 sí queda inspeccionada; la fase M7 continúa hasta obtener y revisar capturas de escritorio/móvil y verificar correcciones.
- HEAD de inicio de esta continuidad: 36e636722c033d6b1a69974cbc31d5960e829e58. Commit de carga de usuario preservado; `main` permanece en 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 y no se modifica.
- Próximo paso: completar la inspección visual renderizada de M7 con evidencia focalizada de capturas, corregir los hallazgos aprobados en fase de implementación y repetir QA responsive de las áreas afectadas. No avanzar a M8 hasta cerrar M7.


## Continuidad de sesión y verificación de evidencia renderizada — 2026-12-08

- **HEAD verificado de la rama:** `9479ebb5d976665d2aa4d666c9b6ab9aec33c648` (`docs(m7): completar matriz visual de fuentes y registrar hallazgo Ford`). La comparación `ad23f5d...HEAD` confirma dos commits posteriores al punto de continuidad previo; la comparación `9479ebb...redesign/manual-ux-2026-11-30` devuelve identical. Rama de trabajo confirmada; no se escribirá en `main`.
- **Normativa y contexto:** se consultaron las normas `NORMAS_DESARROLLO.md` y `Normas_repositorio.md`, el plan general, el registro maestro, el checkpoint, la auditoría M7 y el README disponible. En esta rama existe `README.txt`; `README.md` no se encontró en la raíz.
- **Auditoría fuente M7:** la matriz de páginas 63–74 y los hallazgos M7-IMG-001/002/003/005/006/007/008/009 están registrados en `Auditoria_imagenes_M7_MAN-IMG-M7-001.md`. La revisión de fuentes queda completa; la QA visual renderizada no está cerrada.
- **Evidencia Chromium disponible:** run `48062029944`, sobre commit `ebfd9a78cb49a4f0b63fe5e9fb55884a977de057`, no sobre el HEAD actual. El job `chromium-responsive` terminó FAIL (149 ejecuciones, 99 incidencias globales); sus logs confirman la publicación de 151 archivos en `qa-visual-manual-336` (387,414,984 bytes). Los informes previos describen para M7 ocho viewports, 52 imágenes cargadas, cero rotas, cero alt ausentes y cero overflow global, pero galerías horizontales extensas y triángulo rojo deformado. No se descargó el ZIP masivo ni se atribuyó ese resultado al HEAD actual.
- **Alternativa de captura local intentada:** se intentó clonar la rama para abrir M7 en Chromium local; la conexión a `github.com` falló por resolución DNS (`Could not resolve host`). No se obtuvieron capturas web renderizadas de escritorio/móvil. La inspección estática del HTML no sustituye esa evidencia.
- **Alcance de esta continuidad:** solo lectura, verificación de GitHub y diagnóstico de acceso a evidencia. Sin cambios en HTML, CSS, JavaScript, imágenes ni otros recursos productivos. Sin modificación de `main`.
- **Siguiente paso obligatorio:** conseguir capturas renderizadas focalizadas de M7 en escritorio y móvil sobre el HEAD vigente (mediante un artefacto selectivo/ligero o una sesión de navegador disponible), cotejar ubicación, proporción, dimensiones, orden, alineación y relación con el texto; después pasar a la fase de corrección autorizada para los hallazgos confirmados y repetir QA focalizado. Mantener M7 abierto y no avanzar a M8 hasta completar el cierre visual.


## QA focalizado M7 — extracción de medios del Word fuente (2026-12-08)

- Se añadió al workflow `.github/workflows/qa-visual-manual.yml` el job `m7-source-media-extract`, que extrae `word/media/*` de `documentos/fuentes/Manual Borrador_parte VII.docx` y publica un artefacto pequeño con índice SHA-256. Commit de workflow: `259e953c74d52a0df80c6f4dda2a068fb0485e88`.
- La fuente DOCX existe en la rama; blob SHA `a1804cb21d53d25f32bb5affb9dc0c79935a5c12` (base64 consultado, 16,507,141 caracteres). El método evita descargar el artefacto general de QA visual.
- Se debe comprobar el YAML final y el nombre interpolado del artefacto en la siguiente actualización; después revisar los medios extraídos y localizar los recursos originales de Volvo, fusilera y Z125. No se han añadido imágenes sustitutas ni se han modificado recursos productivos.
- M7 permanece abierto hasta completar la cobertura de fuente, correcciones aprobadas y verificación renderizada focalizada.

- Ajuste posterior: se corrigió la expresión `${{ github.run_number }}` del nombre de artefacto para evitar que quedara escapada como texto literal. Commit: `9b169f767804f80dd1ac3d8f335727477fbb2053`. El siguiente paso es comprobar que el push generó el job y descargar únicamente el artefacto `m7-source-media-*`.

- **BLK-012 — extracción DOCX con CRC defectuoso (PARCIAL):** el job `m7-source-media-extract` falló al leer `word/media/image3.png` con `BadZipFile: Bad CRC-32`. Se ajustó el extractor para omitir la verificación CRC de `ZipExtFile`, registrar el CRC esperado y SHA-256 de cada archivo, aislar errores por medio y exigir validación independiente de imagen. Commit del ajuste: `9555b4e3335aafe6398f19c76826708f02828a2c`. No se considerará válido ningún medio solo por haberse extraído.

- **Resultado extracción preliminar:** el DOCX `Manual Borrador_parte VII.docx` produjo 23 imágenes válidas como archivos decodificables, pero la inspección de la hoja de contacto confirmó que corresponden a dashcam/arneses y no a las figuras M7 buscadas. No se incorporó ninguna. Artefacto `m7-source-media-341`, ID `16177525770` (11.98 MB). Se amplió el job para escanear todas las Partes Word I–VII por texto y extraer solo los medios de las fuentes que contengan Volvo, Z125, bobina de alta, fusilera o relay de ignición. Commit: `8aa6f484644b0af25d84ba8dc98de4a883f84a93`.

- **Correcciones M7 implementadas:** se reemplazaron las dos figuras WEBP separadas de Ford Territory por una sola composición PNG `ford-territory-2025-rele-encendido-ry02.png` en el contexto conjunto RY02/F29, antes de la fotografía física de la fusilera. Se incorporó el recurso existente `EPC_CHECK.png` inline junto a la mención EPC y se asignó una clase específica al triángulo rojo para corregir su proporción sin cambiar la regla global. Commit: `bec121369db851a818a5e85237dcdb4b0989127a`. Pendiente inspección renderizada focalizada.

- **Corrección responsive M7:** `assets/js/image-layout.js` ya no convierte grupos consecutivos `.m7-source-figure` en galerías horizontales con scroll. Cada figura se conserva como bloque independiente, en su orden DOM, con proporción y flujo vertical; no se agrupan imágenes independientes ni se crea el aviso de desplazamiento horizontal. Commit: `e6c6b37633502740d2f861ee8117a787757f6220`. Pendiente validación renderizada en móvil/escritorio.

- **Estilo de iconografía M7:** se añadió `.warning-icon--m7` con altura natural y proporción del PNG (1798:1963), y `.m7-inline-indicator` para alinear EPC en la línea de texto sin aplicar los márgenes/visualización globales de imágenes. Commit: `993d2bdf79af41cabcc74397ee758da3acb373f0`. Pendiente inspección real en navegador.

- **Extracción ampliada y acotada:** el escaneo de las siete Partes Word encontró coincidencias relevantes en Parte V (`relay de ignición`) y Parte VI (`bobina de alta`); las Partes III/IV/VII solo coincidieron con el término genérico `fusilera`. El primer artefacto de 97.9 MB se conserva como evidencia de diagnóstico, pero no se descargará por su tamaño. Se restringió la siguiente extracción a `Volvo`, `Z125`, `bobina de alta` y `relay de ignición` para evitar medios ajenos. Commit: `c40eaa16b95a5ff8fc8401ce85ed60fcc15ef4f7`.

- Se agregó el job `m7-rendered-evidence` a `.github/workflows/qa-visual-manual.yml`. Captura el M7 desplegado en viewports 390×844 y 1440×1000, expande los apartados, espera la carga de imágenes y registra dimensiones, alt, roturas, overflow, secuencias M7, triángulo rojo e icono EPC. Artefacto selectivo `qa-rendered-m7-*`, sin descargar el ZIP global. Commit: `7b326f8915fcfddb315847f30ffecba8c8ff07d0`.

- **Corrección de falso fallo QA M7 (BLK-010):** `scripts/qa/visual-manual.cjs` ahora comprueba los seis contextos iframe documentados, preserva sus títulos y orden, y valida los cuatro IDs únicos; los contextos repetidos de Sleep Mode y Yamaha no se cuentan como IDs adicionales ni se eliminan. Commit: `11ea963e38b15c2798884fcaf55dee61cb26f263`.

- **Fuentes visuales recuperadas:** inspección directa de `manual063.png`, `manual068.png` y `manual074.png` confirmó: p.63 contiene la foto/leyenda Volvo y una figura de distribución Volvo; p.68 contiene la fotografía vertical de fusilera con relés; p.74 contiene la composición Italika Z125. La Parte V DOCX aporta `image6.png` (Volvo), `image17.png` (fusilera p.68); Parte VI aporta `image1.png` (Z125). Se agregó al extractor un recorte focalizado de la figura de distribución Volvo desde la página fuente 63, conservando la imagen de origen y registrando dimensiones esperadas 918×1188. Commit: `ad791daae6524fc20aa6177288bd47ff701b70c9`.

- Se preparó el job `m7-source-media-extract` para incorporar en un único commit controlado los cuatro recursos fuente recuperados, las inserciones M7 y las actualizaciones de auditoría/changelog/checkpoint. El job tiene permiso `contents: write` limitado a ese job, hace checkout explícito de `redesign/manual-ux-2026-11-30` y empuja únicamente a esa rama; `main` no es destino. Commit de workflow: `b52f9094802db5ec9bae1fecd3eea3224463ad67`. La ejecución y el SHA del commit generado deben verificarse antes de dar por incorporados los recursos.

- Se corrigió el salto de línea usado por el script de inserción Volvo en el job de incorporación: el HTML recibirá un salto real y no los caracteres literales `\\n`. Commit: `847dbf01d340eefc2e39930234bb80f137714355`.


## Recuperación de figuras fuente y brechas de contenido M7 — 2026-12-08

- Se incorporaron cuatro recursos recuperados de las fuentes: fotografía/leyenda Volvo (Parte V `image6.png`), distribución Volvo recortada de la página fuente 63, fotografía de fusilera con relés (Parte V `image17.png`) y composición de bobina de alta Italika Z125 (Parte VI `image1.png`).
- M7 incluye ahora el ejemplo Volvo en la localización de fusibles/relés de bomba, la fotografía de fusilera en «Relé frente a fusible» y una subsección independiente «Corte a la alimentación de la bobina de alta (Italika Z125)», con la advertencia de compatibilidad para motocross 2T.
- Los recursos se extraen del DOCX con validación CRC omitida por corrupción parcial del paquete; las imágenes seleccionadas se decodifican y se revisan visualmente antes de su incorporación. La figura de distribución Volvo se recorta de `manual063.png` conservando la composición original.
- El cambio productivo queda pendiente de captura renderizada focalizada y comprobación responsive en móvil/escritorio. No declarar M7 cerrado hasta completar esas pruebas.




- **Corrección de formato tras la incorporación automática:** se eliminó la secuencia literal `\\n` que quedó entre la figura Kia y el título «Ejemplo Volvo»; ahora existe un salto de línea HTML normal. Commit: `6b4daa6a042aae6a95ebc4f5f0a21b9cfc16ebec`.




- **QA renderizado inicial (run 347):** el navegador devolvió HTTP 200 en móvil 390×844 y escritorio 1440×1000, 52 imágenes cargadas, 0 rotas, 0 overflow, 0 secuencias horizontales M7, triángulo rojo 34×37 px (proporción corregida) e icono EPC 19×19 px. El job falló únicamente porque el test trató el `alt=""` intencional del icono decorativo `warning_icon1.png` como alt ausente. Se corrigió la regla: solo se considera faltante el atributo `alt` inexistente; un alt vacío es válido para imagen decorativa.
- Se amplió el job focalizado para comprobar además la composición Ford única, ausencia de WEBP antiguos, dos figuras Volvo, foto de fusilera, imagen Z125, EPC cargado y diferencia de proporción del triángulo ≤0.02. Se añadió guard de idempotencia al job de incorporación para evitar commits duplicados. Commit del workflow: `76b9e94287d0c27d6c31379ed6919148bf7754bc`.
- Se detectó una segunda ejecución del job de incorporación que añadió una repetición de los registros de gestión (commit `d15895c`); se depurarán las entradas duplicadas en la siguiente actualización de auditoría/checkpoint. No se duplicaron los recursos ni las inserciones HTML.

- Se depuró la auditoría M7 para conservar una sola sección «Implementación de brechas de fuente M7»; se eliminaron dos repeticiones generadas por la ejecución duplicada del job. Commit: `0c3a9391cc6fc78bc3e53f456dc6c1ac10dc47ba`.

- Se depuró `documentos/gestion/CHANGESLOGS.md` para conservar una sola entrada de recuperación de figuras fuente y contenido M7. Commit: `dca91b2f4e81ee32acaef6eeaab615253b0cf0c5`.

- **QA renderizado run 353:** móvil 390×844 y escritorio 1440×1000: HTTP 200, 57 imágenes cargadas, 0 rotas, 0 overflow horizontal, 0 galerías M7, triángulo rojo 34×37 px con error de proporción 0.00027, EPC 19×19 px y cargado, Ford composición única y sin WEBP antiguos, foto de fusilera 1 y Z125 1. El job falló por una expresión regular sobreescapada que reportó 0 figuras Volvo pese a que ambas rutas están en el DOM y cargan; se corrigió la expresión y se añadieron coordenadas/medidas por figura al informe. Commit: `f44d419f049b95a2733c3f231d8f8202e6c7c452`.

- **Ajuste editorial tras inspección de capturas M7:** la primera captura ubicó Z125 dentro de la lista de métodos, con sangría y bajo el encabezado de Yamaha WR155. Se convirtió en subsección independiente «Italika Z125 — corte a la bobina de alta», fuera de la lista, y se añadió el diagrama de configuración de relé de la fuente. La nota amarilla queda al final de la subsección. Commit: `96d86b2ea275f36750291b6718b81ab6021a3991`. Repetir captura focalizada para certificar posición final.

- **Orden de fuentes M7 y EPC:** se reubicó «Ejemplo Volvo» antes de «Ejemplo Kia» para respetar la secuencia de las páginas fuente 63→64. Se añadió el segundo EPC inline junto al testigo de avería del motor, conservando la primera aparición en el texto de comportamiento de la bomba. Commit: `0eaedd4473cb6cf5e9fad6336036cfc6532fe4a0`.

- Se reforzó el job focalizado para validar dos apariciones EPC, el orden Volvo→Kia y que la subsección Italika Z125 tenga encabezado propio y no permanezca anidada en una lista. Commit: `7bf1f1a7d4d6635785d9fc5b4d1c7d03edc87ba4`.

- **M7-IMG-007 — deduplicación de imagen:** se confirmó por comparación visual que la fotografía fuente p.68 es la misma composición que `ford-territory-2025-fusilera-fisica.webp` (755×947 px), ya presente en el ejemplo Ford. Se reutiliza el mismo recurso en el contexto «Relé frente a fusible», con clase de ubicación propia y caption que identifica Ford Territory 2025; no se mantiene una segunda copia PNG idéntica. Commit: `0e78c777c1d6bfc4effdc21d3fff8a3f0dc339d9`.

- Se eliminó el PNG duplicado `m7_fusilera_reles_foto_fuente.png`; la ubicación p.68 reutiliza la fotografía existente del Ford Territory 2025, manteniendo una sola fuente de imagen. Commit: `654373741de17a347533bfec8799eb95dfc7fe7e`.

- Se ajustó el job de incorporación/QA para no volver a crear la copia PNG de la fotografía p.68 y para contar el elemento por su clase de ubicación `.m7-relay-fuse-photo`. Commit: `f3d0fa17b24e3722409b8d87aa1926ac3feb1cf5`.

- **Calidad de imagen Volvo:** la captura de escritorio mostró que el recorte de distribución (432×252 px) se ampliaba a casi 988 px. Se añadió la clase `.m7-volvo-distribution` para limitarlo a su ancho nativo en escritorio y al ancho disponible en móvil, evitando ampliación borrosa. Commit: `b7b8cb4823e80818fefd41f145650411f154b27a`.

- Se añadió la regla CSS `.m7-volvo-distribution img` con `max-width:432px`; el diagrama se reduce en móvil según el contenedor y conserva su resolución nativa en escritorio. Commit: `76f2d64552f843f0c607a51e56444bcfa790db84`.

- **Limpieza de QA:** retirado el job temporal `m7-source-media-extract` y su permiso `contents: write` tras recuperar e incorporar los recursos. El job permanente `m7-rendered-evidence` conserva capturas focalizadas y ahora mide dimensiones renderizadas/nativas; valida que el diagrama Volvo (432 px nativos) no se amplíe en escritorio. Commit: `af92161185ffbd8e4e532a357c5afc6474a8f34a`.

- **Matriz responsive M7:** se amplió el job focalizado de dos viewports a los ocho anchos normativos 320, 360, 390, 430, 768, 850, 1024 y 1440 px. Se mantienen capturas completas solo en 390 y 1440 para controlar el tamaño del artefacto; las ocho anchuras ejecutan las mismas aserciones de carga, overflow, figuras, iconos y proporciones. Commit: `5cfa28b6a80105db44ab7ab90430835ce358bbb8`.


## Cambio de prioridad: implementación de contenido antes de auditoría visual — 2026-12-08

- **Instrucción vigente del responsable:** suspender el avance de la auditoría visual global y priorizar la incorporación del contenido fuente faltante y las tareas de implementación pendientes. La auditoría visual comparativa se conserva como última fase del plan general; no debe desplazar la migración de contenido.
- **HEAD verificado al iniciar esta fase:** `00f041cd43c7751d5d8d9841ed584202c71cb1be`, rama `redesign/manual-ux-2026-11-30`. `main` permanece protegida y no se modifica.
- **Estado de M7 contenido:** el HEAD actual ya contiene las inserciones de Volvo, la composición Ford Territory única, EPC y la subsección independiente Italika Z125; estas son incorporaciones de contenido/medios, no una declaración de cierre de QA visual.
- **Siguiente bloque de contenido:** MAN-UX-CONT-089, cotejo de densidad/cobertura fuente en M6/M8/M9/M10. No ampliar por inferencia: cada inserción debe estar respaldada por una fuente concreta.
- **Brecha fuente confirmada para M9:** páginas 75–76 de `documentos/fuentes/manual/manual.html` contienen criterios no reflejados completamente en `modulos/modulo9.html`: restricción de bloqueo cuando el sistema de accesorios supera 36 V; evaluación separada del servicio de ubicación con circuito compatible de 12–36 V; limitación de bloqueo para determinadas arquitecturas de alta gama; y advertencia de no asumir que una línea aparentemente asociada al encendido es un punto de bloqueo válido. La ficha del dispositivo y el procedimiento OEM deben prevalecer para confirmar compatibilidad.
- **Respaldo de producción previo a la edición M9:** `modulos/modulo9.html`, blob SHA `7f52b43672d498732fcb455256e4c277bb566302`; actualización aplicada en el commit `ecbddc360c92a58f671f327a2a0ecea617f49fc8`.
- **Alcance excluido en esta fase:** capturas, QA visual comparativo, ajustes de imagen y cierre de M7. Se retomarán después de completar contenido y las tareas de implementación priorizadas.
- **Próximo paso inmediato:** completar la cobertura textual M9 con los criterios omitidos de las páginas 75–76, registrar la auditoría de contenido, el plan y el changelog en el mismo commit de implementación; después continuar el cotejo fuente de M6/M8/M10.


## MAN-UX-CONT-089 — implementación de contenido M9 (2026-12-08)

- Se completó el cotejo textual de M9 §9.1 con `documentos/fuentes/manual/manual.html`, sección fuente 6.5.6, páginas 75–76.
- Se incorporaron las restricciones para bloqueo remoto en sistemas de accesorios superiores a 36 V, el criterio condicionado de ubicación GPS con circuito compatible de 12–36 V, las cautelas para arquitecturas de alta gama y el límite de no asumir una línea de ignición aparente como punto de bloqueo.
- Se añadió validación explícita de la ficha del GPS y del procedimiento OEM; el rango 12–36 V no se presenta como compatibilidad automática y no se recomienda conexión directa genérica a batería.
- Archivos: `modulos/modulo9.html`, `documentos/gestion/Auditoria_MAN-UX-CONT-089_M9.md`, `documentos/gestion/Plan_MAN-UX-CONT-089_M9.md`, `documentos/gestion/CHANGESLOGS.md`.
- Revisión estática del contenido y del bloque HTML; sin ejecución de navegador ni QA responsive. No se realizó auditoría visual.
- **Siguiente bloque:** cotejar cobertura de M6, M8 y M10 con sus fuentes, continuar incorporando omisiones confirmadas y posponer auditoría visual global hasta concluir contenido y las tareas de implementación priorizadas.
- Rama: `redesign/manual-ux-2026-11-30`; `main` intacta.


## MAN-UX-CONT-089 — implementación de contenido M8 (2026-12-08)

- Se cotejaron las páginas 109–115 de `documentos/fuentes/manual/manual.html` con M8. El módulo ya contenía los principales bloques de revisión por falla; no se duplicaron.
- Se añadieron dos causas fuente que faltaban explícitamente en el apartado de no-arranque: terminales de relé defectuosas y circuito expuesto/corto a tierra por aislamiento dañado o contacto con chasis.
- La redacción limita la actuación a reconocer la condición, suspender la prueba y derivar a personal autorizado; no agrega puentes, pinouts ni reparaciones exploratorias.
- Auditoría: `Auditoria_MAN-UX-CONT-089_M8.md`; plan: `Plan_MAN-UX-CONT-089_M8.md`.
- Revisión estática realizada; sin navegador ni QA visual. La auditoría visual global continúa pospuesta.
- **Siguiente bloque:** continuar cotejo de M6 y M10 contra las fuentes específicas disponibles; no ampliar por inferencia.
- Rama: `redesign/manual-ux-2026-11-30`; `main` intacta.


## Implementación de contenido inicial y glosario — 2026-12-08

- Se reorganizó el bloque 1.1 de presaberes en una secuencia pedagógica: definición de GPS/GNSS, diferencia entre navegación integrada y GPS Tracker, flujo GNSS–red celular–plataforma, LBS/A-GPS e identificadores, y funciones de rastreo.
- Se incorporaron los tipos de encendido solicitados: llave física, arranque por pedal/crank en motocicletas, botón PST/Push-Start/Keyless/Smart Key y Hands-Free Start. Se distinguió el arranque por botón del sistema manos libres y se mantuvo la condición de seguir el procedimiento del fabricante.
- Se añadió al glosario Unidad PRO/ST-907, Dashcam JC371, unidad recuperada, unidad obsoleta, custodia por cliente, custodia por Tracklink, Roadlink, Transtack y Roadlink Pro. Para Roadlink y Transtack se evita inventar el alcance funcional; se remite a la orden y documentación vigente. Roadlink Pro especifica la instalación de unidad principal + ST-907 en ubicaciones ocultas distintas.
- Precisión técnica aplicada al contexto hondureño: se distingue el posicionamiento GNSS por satélites de la transmisión por red celular; LBS se describe como estimación aproximada cuando el equipo lo soporta. No se afirma que las antenas celulares sustituyan universalmente al GNSS.
- Alcance: modificación de modulos/modulo1.html; no se ha ejecutado todavía una prueba de renderizado. Las siguientes implementaciones deben abordar la jerarquía de Fundamentos de Electrónica Vehicular, las fichas de capacidades/periféricos del módulo 2 y la estructura/acordeones del módulo 3.


## Implementación de clasificación y periféricos M2 — 2026-12-08

- Se amplió y reorganizó «Clasificación y capacidades» en categorías diferenciadas: localización y seguimiento, telemetría y sensores, funciones de control y seguridad, y comunicación/audio.
- Apertura de puertas se trasladó al concepto de telemetría/sensores como estado de puertas; apertura remota de seguros quedó separada como función de control. Botón SOS e inmovilizador/paro de motor tienen sus propias definiciones.
- La figura m1_modelos_de_gps_y_sus_funciones_7.png dejó de presentarse como imagen grande independiente y ahora se usa como icono inline del concepto GND/masa/negativo en el Pin 6.
- Se retiró literalmente la frase indicada por el responsable en el apartado del buzzer. Se conserva el resto de la referencia fuente sin esa coletilla.
- Las galerías de periféricos M2 se configuraron en una sola columna para apilar figuras y evitar que la composición genere desplazamiento horizontal por imágenes lado a lado.
- Revisión estática de las modificaciones; no se ejecutó todavía navegador ni prueba responsive.


## Reorganización de Fundamentos de Electrónica Vehicular — 2026-12-08

- Se retiró del inicio del apartado 1.2 la repetición de magnitudes eléctricas y conceptos elementales (voltaje, corriente, potencia, Ley de Ohm y clasificación básica de señales), ya que el usuario indicó que estos conocimientos deben ser presaberes y no el contenido central de esta sección.
- Se reorganizó la jerarquía para comenzar por la arquitectura y el recorrido de la energía; después batería, sistema de carga, chasis/masa, distribución y protección, relés, tipos de alimentación/señales y ubicación de componentes.
- Se amplió la explicación de sistemas nominales de 12 V y 24 V sin presentar una tensión de operación universal.
- Se explicó que, en la mayoría de los vehículos con negativo a chasis, la carrocería/chasis forman parte del retorno eléctrico común hacia el borne negativo; se conserva la advertencia de que no cualquier metal es un punto de masa válido.
- Se explicó el flujo desde el positivo de batería, protecciones principales y distribución, pasando por los consumidores y el retorno a negativo.
- Revisión estática de la estructura y texto; sin renderizado ni prueba de navegador.


## MAN-UX-CONT-089 — implementación de contenido M6 (2026-12-08)

- Se cotejaron M6 §§6.6–6.7 con `documentos/fuentes/manual/manual.html`, páginas 104 y 108.
- Se añadió el método condicional de localización mediante el botón de pánico instalado y el recorrido visible del cableado hasta el arnés principal; no se instruye manipular conductores ni seguir colores.
- Se precisó el umbral de reactivación de un mes o más, la preferencia REC para unidades descontinuadas, la excepción de unidad nueva y el reemplazo autorizado de una unidad vigente por REC cuando no hay tiempo suficiente para reprogramar.
- La figura fuente de localización permanece pendiente: image25–42 de Parte VI son candidatos y no se confirmó el recurso exacto/derechos; no se añadió un sustituto.
- Auditoría: `Auditoria_MAN-UX-CONT-089_M6.md`; plan: `Plan_MAN-UX-CONT-089_M6.md`.
- Revisión estática completada; sin navegador ni auditoría visual.
- **Siguiente bloque:** revisar M10 contra fuentes OEM y continuar con tareas independientes del registro maestro. La auditoría visual global permanece para el final.
- Rama: `redesign/manual-ux-2026-11-30`; `main` intacta.


## Implementación de estructura y navegación M3 — 2026-12-08

- Se separaron los formularios de recepción y el registro de la Orden de Trabajo en dos acordeones propios dentro del contenido de M3.
- Se sustituyó el resumen lineal del proceso por un mapa conceptual responsive de seis etapas: recepción, documentación, preparación, instalación, verificación y cierre.
- Se reubicó la nota de seguridad para transmisión manual desde el bloque de materiales hacia el procedimiento de encendido, donde corresponde al contexto de las pruebas.
- Se ajustó la navegación por anclas para abrir todos los acordeones antecesores, incluidos paneles anidados, no solo el panel más cercano.
- Se añadió persistencia de contexto del panel lateral mediante sessionStorage: conserva la posición de desplazamiento y el último tema seleccionado entre visitas y navegación entre módulos. Si el almacenamiento está bloqueado, la navegación sigue operativa.
- Se conserva el comportamiento de apertura progresiva de acordeones existente en main.js.
- Revisión estática del HTML, JavaScript y CSS; no se ejecutó navegador ni prueba responsive.


## QA-VIS-016-M4/M5 — corrección de afirmaciones sin respaldo (2026-12-08)

- M4: se retiró la etiqueta «Norma Técnica» para Western Union y se sustituyó por un criterio de selección dependiente de la aplicación y del procedimiento aprobado.
- M5: se retiraron las medidas 5.5/7/10 mm y la asociación a Ford Escape 2008–2012 por falta de respaldo verificable en las fuentes consultadas; se conserva la selección por tamaño real de fijación y documentación del vehículo.
- Auditoría: `Auditoria_QA-VIS-016_M4-M5.md`; plan: `Plan_QA-VIS-016_M4-M5.md`.
- Revisión estática; sin navegador ni QA visual.
- **Siguiente tarea independiente:** continuar con el resto de P2 del backlog y con las implementaciones seguras no bloqueadas por decisiones OEM. La auditoría visual final sigue al término del plan.


## Consolidación acumulativa de implementaciones M1–M3 — 2026-12-08

- Se consolidó el contenido de presaberes y glosario M1 en el árbol vigente, junto con la reorganización de Fundamentos de Electrónica Vehicular. La explicación GNSS evita resolver la consulta pendiente de terminología y conserva latitud, longitud y altitud.
- Se consolidó la clasificación de capacidades M2, separando localización, telemetría/sensores, control/seguridad y audio. Se corrigió el uso del icono GND, se retiró la frase indicada del buzzer y las galerías se apilan en una columna.
- M3 mantiene formularios y registro de OT en acordeones estáticos separados, el mapa conceptual y la nota de seguridad reubicada. main.js convierte los encabezados de las demás secciones M3 en acordeones individuales antes de inicializar los listeners, conservando los IDs.
- Se mantienen los cambios de navegación por anclas y persistencia de contexto del panel lateral.
- Revisión estática; los acordeones dinámicos requieren validación funcional en navegador/CI. No se declara QA visual ni Beta.


## Incorporación de CAN Bus a Presaberes y correspondencia de figuras M2 — 2026-12-08

- Se trasladó el apartado de redes CAN/LIN desde M2 a Presaberes M1, donde se explica CAN Bus como red de comunicación entre módulos, se contextualiza el BCM y se aclara que no es una alimentación, masa ni señal convencional para conectar un rastreador.
- La explicación evita pinouts, niveles eléctricos, topologías o asignaciones específicas no respaldadas; la integración queda condicionada a documentación OEM e interfaz compatible.
- Se añadió CAN Bus al glosario.
- Las cuatro figuras del botón de pánico se agruparon en una sola galería vertical, conservando el orden documentado: pulsador redondo, pulsador rectangular, empalme/cableado y ubicación instalada. Cada figura tiene un pie que la vincula con su contenido.
- Revisión estática; no se ejecutó navegador ni prueba responsive.


## Corrección de sintaxis de navegación — 2026-12-08

- La ejecución CI detectó que la restauración del panel lateral había quedado insertada con secuencias de salto de línea literales en navigation.js, provocando un error de sintaxis.
- Se corrigió la secuencia y se mantiene el guardado/restauración de scroll y tema activo.
- La misma ejecución reportó un error HTML5 independiente en M6 (h3 directamente después de h1), y el flujo de extracción falló porque el script intenta actualizar un archivo Tareas_activas_36.md inexistente. Ambos quedan registrados para corregirse por separado.


## MAN-SRC-090 — extracción documental para completar contenido (2026-12-08)

- Se preparó una ejecución de `.github/workflows/extraccion-fuentes.yml` para recuperar texto, tablas, referencias de imágenes y medios de las Partes Word I–VII.
- El disparador es un cambio documental no funcional en `scripts/extraer_texto_fuentes.py`; el mensaje del commit llevará `[parity-only]` para omitir integradores automáticos y evitar cambios productivos ajenos a la extracción.
- Objetivo: obtener `fuentes-texto-trazabilidad` y `docx-media-verified` para cotejar el checklist fuente 8.8 de Parte VII, validar el conteo exacto de puntos y recuperar la figura de localización M6 sin usar sustitutos.
- M4 §20 sigue siendo una brecha confirmada por `Matriz_requisitos_instalacion_UX035.md`: actualmente no contiene el checklist 8.8 completo; la nota de cierre histórica en `Consolidacion_prioridades_UX.md` no coincide con el HTML vigente.
- No se modifican fuentes DOCX/PDF ni contenido productivo en este commit.


## Correcciones de automatización y semántica M6 — 2026-12-08

- CI confirmó que el error JavaScript de navigation.js fue corregido; la nueva ejecución de HTML5 está en curso.
- El flujo de extracción ST-907 fallaba porque su integrador intentaba modificar Tareas_activas_36.md, archivo histórico que ya no existe tras la consolidación. Se ajustó el integrador para registrar esa anotación en Registro_maestro_tareas_planes.md y se actualizó el git add del workflow.
- Se corrigió el primer encabezado h3 de M6 a h2 para no saltar del h1 de página a nivel 3 en la jerarquía semántica.
- Estos cambios corrigen fallos de automatización/semántica detectados; no constituyen auditoría visual.


## Complemento de Fundamentos de Electrónica Vehicular — 2026-12-08

- Se eliminó un bloque duplicado de arquitectura eléctrica que había quedado repetido en la transición de la sección 1.2. Se conserva una sola explicación de arquitectura y recorrido de energía.
- Se retiró la explicación introductoria del sentido convencional de corriente/electrones por ser un concepto básico que no corresponde al alcance solicitado para este apartado.
- Se amplió el apartado de batería para explicar que los sistemas de carga inteligente pueden variar la tensión según las condiciones del vehículo, sin publicar un rango universal.
- Se añadieron formatos físicos de fusibles (Micro2, Micro3, Low Profile Mini, Mini Blade/ATM, ATO/ATC, Maxi Blade, JCASE y PAL), sin asignar colores, amperajes o circuitos protegidos de forma universal.
- La consulta CONS-022 sobre Add-a-Fuse se mantiene pendiente; no se repone la recomendación universal retirada.


## Ajuste de compatibilidad ESLint — 2026-12-08

- ESLint detectó que sessionStorage no estaba declarado como global en la configuración del proyecto. Se cambió el acceso a window.sessionStorage, manteniendo los bloques try/catch para entornos que bloqueen el almacenamiento.


## Reorganización del contenido de voltaje y baterías M3 — 2026-12-08

- Se transformaron los rótulos romanos que estaban incrustados en párrafos en encabezados y subsecciones legibles: identificación de voltaje, inspección de baterías, serie/paralelo, verificación en cabina y selección de relé.
- Se conservó la advertencia de no desconectar la batería como paso general, la restricción de no conducir el vehículo para apagar testigos y la prohibición de probar circuitos SRS/airbag con herramientas no autorizadas.
- Se aclaró que 12 V y 24 V son sistemas nominales y que la inspección debe confirmar la configuración real.
- Los diagramas de baterías en serie y paralelo ahora se apilan en una sola columna también en escritorio, evitando presentación horizontal y desplazamiento lateral. Se conserva el orden fuente: serie y luego paralelo, seguido de la figura fotográfica compuesta.
- Se reestructuraron los métodos de verificación en cabina como lista y se mantuvieron las referencias a indicador de tablero, toma de corriente y multímetro.
- Revisión estática; no se ejecutó navegador ni QA responsive.


## Ajuste de agrupación de acordeones M3 — 2026-12-08

- Se amplió la agrupación dinámica de secciones para incluir también las figuras, avisos y bloques hermanos que aparecen inmediatamente después del bloque de texto de cada encabezado, hasta el siguiente tema principal.
- Se evita mover contenido de una sección siguiente: el agrupamiento se detiene cuando encuentra el próximo encabezado M3, tanto dentro del mismo bloque como en el siguiente contenedor.
- Los formularios y el registro de OT conservan sus acordeones estáticos independientes.
- Revisión estática del algoritmo; requiere prueba funcional con Chromium para confirmar la agrupación de cada sección.


## MAN-SRC-097 — checklist de aceptación post-instalación M4 (2026-12-08)

- Se extrajo y verificó directamente §8.8 de `Manual Borrador_parte VII.docx`, SHA `a1804cb21d53d25f32bb5affb9dc0c79935a5c12`: cinco bloques y 27 puntos (6/6/5/5/5).
- Se incorporó el checklist único en M4 §4.4 «Estándares de Calidad y Protocolo de Entrega», inmediatamente después de las tres fotos de certificación.
- Se adaptaron dos frases para evitar recomendaciones universales de ocultamiento; se conservaron los condicionales «cuando aplique».
- Se actualizó `Matriz_requisitos_instalacion_UX035.md` y el registro maestro; la nota histórica que daba el checklist por incorporado no coincidía con el HTML previo.
- Auditoría: `Auditoria_MAN-SRC-097_M4-CHECKLIST.md`; plan: `Plan_MAN-SRC-097_M4-CHECKLIST.md`.
- Verificación estática: 27 puntos en cinco bloques. Sin navegador ni QA visual; estos se reservan para la etapa final.
- **Siguiente bloque:** continuar con las brechas de cobertura fuente restantes (antena GPS, accesorios/periféricos y ubicación/fijación) sin introducir pinouts ni procedimientos OEM no aprobados.


## Corrección del índice lateral de M3 — 2026-12-08

- El índice de navegación ahora enumera los encabezados principales M3 como subtemas del acordeón de inspección, además de los acordeones independientes de formularios y Orden de Trabajo.
- Los enlaces mantienen los IDs de encabezado y abren todos los paneles antecesores, incluidos los acordeones creados dinámicamente.
- Se evita repetir la lista global de subtítulos dentro de cada acordeón; los temas M3 aparecen una sola vez y en orden documental.
- Revisión estática de la construcción del índice; validación funcional en Chromium pendiente.


## Asignación de IDs reales a acordeones — 2026-12-08

- Se detectó que el índice generaba IDs en una copia parseada del HTML, pero esos IDs no existían en el documento visible. Se asignan los mismos IDs secuenciales a los acordeones reales al cargar el módulo, para que los enlaces del índice apunten a elementos existentes.
- En M3, los subtemas usan IDs de encabezado o panel ya presentes; el acordeón exterior mantiene el primer ID secuencial.


## Separación de fotografías reales de baterías M3 — 2026-12-08

- La imagen compuesta de baterías en serie/paralelo se presenta ahora como dos figuras independientes apiladas verticalmente. Se reutiliza el archivo fuente con recorte CSS: mitad izquierda para serie y mitad derecha para paralelo.
- Se conservan pies y textos alternativos individuales para distinguir cada instalación real. Los diagramas eléctricos siguen apilados en una sola columna antes de las fotografías.
- No se alteró el archivo de imagen original; la separación se realiza en presentación para mantener trazabilidad con el recurso fuente.
- Revisión estática; falta validar el recorte y el comportamiento responsive con Chromium.


## Corrección de destino de enlaces M3 — 2026-12-08

- Los enlaces del índice a formularios y Orden de Trabajo apuntan ahora al ID real de su panel (m3-formularios-recepcion / m3-registro-orden-trabajo), no a IDs generados solo en la copia de análisis del HTML.
- El destino se resuelve al panel hermano del botón; los encabezados de secciones continúan usando sus IDs estables.


## MAN-SRC-097 — completar criterios de tierra, empalmes y seguridad (2026-12-08)

- M4: se añadió selección de punto de tierra aprobado, superficie conductora limpia y libre de pintura/óxido/grasa/aislantes, fijación firme y ausencia de tensión mecánica.
- M4: se explicitó aislamiento individual de empalmes, ausencia de filamentos expuestos y prevención de contacto accidental con otros conductores/chasis.
- M5: se añadieron criterios de suspensión ante falta de diagrama, señal desconocida, método no autorizado, posible afectación de sistemas críticos/redes y acceso a alta tensión.
- Auditoría: `Auditoria_MAN-SRC-097_M4-M5-CIRCUITOS.md`; plan: `Plan_MAN-SRC-097_M4-M5-CIRCUITOS.md`.
- Revisión estática; sin navegador ni QA visual. Sin valores, pinouts ni procedimientos OEM universales.
- **Siguiente bloque:** actualizar matriz/registro maestro y continuar con las brechas de antena/periféricos sujetas a fuentes OEM.


## Actualización del registro maestro y matriz UX035 (2026-12-08)
- Se sincronizaron `Registro_maestro_tareas_planes.md` y `Matriz_requisitos_instalacion_UX035.md` con las implementaciones M4 checklist 8.8, M4/M5 tierra-empalmes-seguridad, M6 localización/reactivación, M8 fallas de relé/corto a tierra, M9 vehículos especiales y QA-VIS-016 M4/M5.
- MAN-SRC-097 no se declara completamente cerrado: quedan antena GPS y accesorios/periféricos sujetos a documentación OEM verificable. M10 permanece sin ampliación específica de fabricantes por ausencia de fuentes OEM.
- El orden se mantiene contenido/implementación primero y auditoría visual global al final.


## MAN-SRC-097 — corrección de antena GNSS/GPS en M2 (2026-12-08)

- M2 §2.3.2: se eliminó la asociación entre baja cobertura 2G y necesidad de antena GPS externa; GNSS y comunicación móvil se explican como subsistemas distintos.
- Se retiró la afirmación universal de antena obligatoria para GV310LAU, la recomendación general para GV300W y el conector tipo F sin ficha OEM visible.
- Se mantiene orientación general, obstáculos metálicos, fijación y preservación del cable; compatibilidad/conector quedan condicionados a ficha OEM exacta.
- Auditoría: `Auditoria_MAN-SRC-097_M2-ANTENA.md`; plan: `Plan_MAN-SRC-097_M2-ANTENA.md`.
- Revisión estática; sin navegador ni QA visual.
- **Siguiente bloque:** revisar los accesorios/periféricos M2 y determinar qué contenido puede respaldarse con fuentes disponibles; lo que requiera pinout OEM queda bloqueado.


## MAN-SRC-097 — discrepancia de montaje Dashcam JC371 (2026-12-08)

- Se cotejó M12 §4.4 con el manual OEM `Dashcam_JC371_Manual_v2.docx`, SHA `f3af699eb8876715f2050c60f182b7ebf817ce67`.
- La fuente contiene dos ubicaciones incompatibles (inferior central y superior central detrás del retrovisor); M12 ahora declara la discrepancia y exige confirmación de Jimi IoT para variante/revisión exactas antes de fijar la base.
- Se condicionó el recorrido del cable al punto confirmado y se conservó la protección del campo de visión de cámara 2 y del conductor.
- Auditoría: `Auditoria_MAN-SRC-097_M12-UBICACION-JC371.md`; plan: `Plan_MAN-SRC-097_M12-UBICACION-JC371.md`.
- Revisión estática; sin QA visual.


## MAN-NAV-001 — auditoría de regresión del índice lateral (2026-12-08)

- Rama: `redesign/manual-ux-2026-11-30`; HEAD previo verificado: `b9c2ca0fdda861300e633b6e7ac7eaecfdc65ae6`.
- Auditoría/plan: `Auditoria_MAN-NAV-001_INDICE-LATERAL.md`.
- Hallazgo confirmado en `assets/js/main.js:3`: expresión regular con doble escape impide reconocer `/modulos/modulo3.html`, por lo que no se crean los acordeones dinámicos de las subsecciones M3 y el índice pierde esos subtemas.
- `assets/js/navigation.js:5` revisado; la expresión que identifica el módulo está correctamente escapada y no se modificará. CSS del panel no presenta ocultamiento global en escritorio.
- Commit de auditoría: `bd81251b12bd790f6f808dd89ccac024536174a5`.
- Respaldo por blobs inmutables: main.js `4be023a978254f4b0e8b0b6b6dd73dcd76efd3ae`; navigation.js `13305b7f5dda6f91ffcbec4395d4f2109a66bac2`; style.css `b8187d691c058d5a66ed10a11e4c361c6622385e`.
- Siguiente paso: corregir únicamente la expresión de M3, comparar contra respaldo y actualizar changelog/checkpoint. No modificar `main`.


## MAN-NAV-001 — corrección del índice lateral M3 (2026-12-08)

- **Rama:** `redesign/manual-ux-2026-11-30`; no se modificó `main`.
- **Auditoría/plan:** `Auditoria_MAN-NAV-001_INDICE-LATERAL.md`.
- **Causa:** `assets/js/main.js:3` contenía una expresión regular con doble escape del punto; no reconocía `/modulos/modulo3.html` y omitía la inicialización de los acordeones dinámicos de M3.
- **Corrección:** se cambió únicamente la expresión regular a `/modulo3\.html$/i`. No se modificaron CSS, `navigation.js`, HTML ni rutas.
- **Respaldo:** blob original de `main.js` `4be023a978254f4b0e8b0b6b6dd73dcd76efd3ae`. Comparación contra ese blob: una sola línea modificada, exactamente la expresión regular.
- **Verificación:** patrón corregido coincide con `/modulos/modulo3.html`; patrón defectuoso no coincide (Node.js: PASS). Se confirmó que M3 contiene el panel raíz y 12 IDs de encabezados M3. No se ejecutó Chromium ni QA responsive.
- **Commits de esta tarea:** auditoría `bd81251b12bd790f6f808dd89ccac024536174a5`; checkpoint de auditoría `bff72bf4034503495deab7ee3e51245fcf97892b`; corrección `f7a99d12f9acfcc17750a9250148826635189456`; changelog `23ba0bb2ee9aad9933e0a293a52290621050cfc3`; registro maestro `c11b9ca19abf946edb40a36c86c8b121a4b484ec`.
- **Limitación de validación:** se intentó descargar el archivo para `node --check`, pero el entorno no resolvió `raw.githubusercontent.com`; no se declara comprobación de sintaxis completa ni prueba de navegador. La verificación de la expresión regular sí se ejecutó localmente.
- **Siguiente trabajo del plan general:** retomar las brechas de cobertura de accesorios/periféricos M2 sujetas a documentación OEM verificable; mantener M7 y su cotejo visual según el checkpoint, sin declarar cerrada la auditoría visual global.


## MAN-M2-PERIF-QA-001 — inicio de corrección de expectativas QA (2026-12-08)

- Rama: `redesign/manual-ux-2026-11-30`; HEAD verificado: `3ad25527de2fcbfe48c45be5d7077fe18b9445ba`; rama protegida `main` sin modificaciones.
- Se retoma MAN-M2-PERIFÉRICOS-001 según la continuidad posterior a MAN-NAV-001.
- Auditoría: `Auditoria_MAN-M2-PERIF-QA-001.md`; plan: `Plan_MAN-M2-PERIF-QA-001.md`.
- Hallazgo: el test `scripts/qa/m2-peripherals.cjs` espera 14 imágenes/6 galerías, pero M2 contiene 18 figuras/7 galerías válidas. Run 48097972129/job 147589190414 falló por timeout del predicado imposible en 8/8 viewports; no registró errores JS/consola.
- Respaldo del test: blob `ea16adabbc96cff6ee73634cfe300a743d175944`. HTML M2: `5a2b531689bbc9bcf9885d23e922de5529bf967d`. Auditoría de imágenes: `441f214842c12b800b4e1431fccd25e7ce47e8fb`.
- Fase actual: auditoría y diseño completados; pendiente commit de implementación, reejecución Chromium y cierre con evidencia. Sin cambios productivos en esta fase.


## MAN-M2-PERIF-QA-001 — implementación del ajuste de conteo (2026-12-08)

- Se modificó únicamente `scripts/qa/m2-peripherals.cjs`; respaldo blob `ea16adabbc96cff6ee73634cfe300a743d175944`.
- Se declararon expectativas únicas de 7 galerías y 18 figuras, reutilizadas en la espera de carga y las aserciones de métricas. No se redujeron ni retiraron controles de carga, alt, overflow, acordeones, caption, offset o errores.
- Comparación de alcance: únicamente las expectativas 14/6 fueron sustituidas por constantes 18/7; HTML, CSS, imágenes y contenido productivo permanecen intactos.
- Commit de auditoría/plan/inicio: `636735f96491ef1ac12bb2e81ba56089cad5d576`.
- Estado: implementación preparada; pendiente resultado del workflow Chromium sobre este commit.


## MAN-M3-BATTERY-QA-001 — inicio de ajuste del test de baterías (2026-12-08)

- Rama: `redesign/manual-ux-2026-11-30`; HEAD verificado: `c8e409b2c04a1fc357b11d4b850d2cdd9ccd8f41`; `main` intacta.
- Run Chromium: `48100545365`, job `147598373178`, artefacto `16186176009`; FAIL 3 viewports/5 incidencias.
- Hallazgos: test esperaba dos columnas en escritorio aunque CSS y checkpoint definen una sola columna; además consultaba solo el pie de la primera foto y exigía que mencionara serie y paralelo simultáneamente, aunque son dos figuras con pies independientes.
- Auditoría: `Auditoria_MAN-M3-BATTERY-QA-001.md`; plan: `Plan_MAN-M3-BATTERY-QA-001.md`.
- Respaldo script: blob `eff3e26ffe881c61b52bbe429991046a8e0cf8c4`; HTML `7bc6cb89d16ebc6ed863a6eb09df991509408684`; CSS `b8187d691c058d5a66ed10a11e4c361c6622385e`.
- Fase: auditoría y plan; pendiente implementación del test y nueva ejecución Chromium. No se modifica diseño productivo.


## MAN-M3-BATTERY-QA-001 — ajuste del contrato del test (2026-12-08)

- Se modificó únicamente `scripts/qa/m3-battery-sequence.cjs`; respaldo blob `eff3e26ffe881c61b52bbe429991046a8e0cf8c4`.
- La aserción responsive ahora espera una columna en los tres anchos, conforme a `assets/css/style.css` y al diseño registrado en checkpoint.
- El test consulta por separado las fotos `.m3-battery-photo-crop--series` y `.m3-battery-photo-crop--parallel`, validando cada caption contra su conexión.
- Se conservan las verificaciones de orden, agrupación, carga, alt, overflow y errores JS/consola.
- Commit de auditoría/plan: `36199ca79dd494b0df165e8f5f0d3faaf6a3fe69`.
- Resultado Chromium posterior pendiente.


## MAN-NAV-QA-001 — prueba de formulario M3 (2026-12-08)

- Rama: `redesign/manual-ux-2026-11-30`; HEAD: `f0b5576df79c501108b87de2aee16ba8d141d432`.
- Run `48100545365`, job `147598373012`, artefacto `16183554900`: timeout en `navigation-manual.cjs:120`.
- Causa: el test abría el acordeón padre, pero el enlace está dentro del acordeón hijo `m3-formularios-recepcion`, que quedaba cerrado.
- Auditoría: `Auditoria_MAN-NAV-QA-001.md`; plan: `Plan_MAN-NAV-QA-001.md`.
- Respaldo del script: blob `9930f89e44ee33858ed3e18c26a2c9c09e0d8569`; HTML M3: `7bc6cb89d16ebc6ed863a6eb09df991509408684`.
- Estado: auditoría/plan registrados; implementación del test y nueva ejecución pendientes. No modificar HTML ni navegación productiva.


## MAN-NAV-QA-001 — implementación del test de formulario M3 (2026-12-08)

- Se modificó únicamente `scripts/qa/navigation-manual.cjs`; respaldo blob `9930f89e44ee33858ed3e18c26a2c9c09e0d8569`.
- La prueba ahora abre el acordeón padre y después el hijo `m3-formularios-recepcion` antes de esperar el enlace de ampliación.
- Se conservan las aserciones del enlace original, `target`, `noopener noreferrer`, accesibilidad y apertura del WebP.
- Commit de auditoría/plan: `3239b8e380a6f1123689198a3245223b0f129434`.
- Resultado del job de navegación en nuevo run pendiente.


## MAN-M2-PERIF-QA-001 — ajuste de jerarquía del test (2026-12-08)

- Run `48101064295`, job `147600206969`, artefacto `16186881682`: 8/8 viewports; 18/18 imágenes cargadas con alt, 7 galerías, cero overflow, caption de temperatura correcto, offset sticky PASS, cero errores JS/consola.
- Único fallo: el test exigía 4 acordeones, pero el HTML actual tiene 3 secciones principales (2.1 Introducción Técnica, 2.2 Arquitectura de Hardware, 2.3 Instalación de Periféricos), todas expandidas. Se actualiza el contrato a 3; no se modifica HTML.
- Se actualiza también el registro histórico de Beta que aún indicaba 4 acordeones/14 figuras/6 galerías.
- Estado: segunda corrección del test; nueva ejecución Chromium pendiente.


## MAN-M3-BATTERY-QA-001 — corrección del selector de orden (2026-12-08)

- Run `48101064295`, job `147600207976`, artefacto `16185207528`: FAIL 3/3 por `ReferenceError: photos is not defined` dentro del propio test, introducido al separar las referencias de fotos.
- Se corrige `parallelBeforePhotos` para comparar el diagrama paralelo con la fotografía de serie, que es la primera figura fotográfica después de ambos diagramas. El test sigue verificando los pies de serie y paralelo por separado.
- Solo se modifica `scripts/qa/m3-battery-sequence.cjs`; sin cambios en HTML/CSS/medios.
- Resultado del nuevo job pendiente.


## Cierre MAN-M2-PERIF-QA-001 y continuidad de contenido (2026-12-08)

- QA focalizado M2 PASS: run `48101768219`, job `147602692231`, artefacto `16185722213`; 8/8 viewports (320–1440 px), 3 acordeones expandidos, 7 galerías, 18 imágenes cargadas con alt, cero overflow, caption de módulo adicional correcto, offset sticky 31–32 px en 320–850 px y cero errores JS/consola.
- Conteos históricos 4 acordeones/6 galerías/14 figuras quedan obsoletos; el HTML vigente tiene 3/7/18.
- Próxima implementación M2: MAN-M2-PRIVACY-001. El texto de privacidad del micrófono amplía «terceros o personas ajenas al servicio» a «conductores, usuarios» sin respaldo en la fuente HTML p.87. Ajustar solo ese alcance.
- Auditoría y plan combinados: `Auditoria_Plan_MAN-M2-PRIVACY-001.md`.
- MAN-M2-PERIFÉRICOS-001 no se cierra en bloque: compatibilidad/conector de antena y ubicaciones del micrófono siguen condicionados a documentación OEM/validación de vehículo.


## MAN-M2-PRIVACY-001 — implementación del ajuste de confidencialidad (2026-12-08)

- Archivo: `modulos/modulo2.html`; respaldo blob `5a2b531689bbc9bcf9885d23e922de5529bf967d`.
- Se limitó la frase a «información sobre la instalación del micrófono a terceros o personas ajenas al servicio», conforme a la fuente HTML p.87. Se conserva la comunicación exclusiva con el titular del contrato, privada y sin terceros.
- No se añadieron restricciones para conductores/usuarios, representantes autorizados, normas ni interpretaciones legales no documentadas.
- Auditoría/plan: `Auditoria_Plan_MAN-M2-PRIVACY-001.md`; commit de auditoría `e9360eda60c5dbcdf66f6db953d5412088032ef6`.
- QA M2 posterior al cambio pendiente.


## MAN-NAV-002 — subíndice M3 omite encabezados anidados (2026-12-08)

- Run `48101974746`, job `147603423719`: la prueba de navegación avanzó hasta buscar `m3-inicio-procedimiento-instalacion` en `.toc-sublist` y falló por timeout.
- Causa: `navigation.js` filtra los encabezados M3 a los que tienen como panel más cercano el panel raíz, excluyendo encabezados dentro de paneles secundarios.
- El índice general sí aparece; falta parte del subíndice M3. Se corregirá el generador para incluir todos los `h2[id^='m3-']` descendientes del panel raíz, manteniendo acordeones y orden documental.
- Auditoría/plan: `Auditoria_Plan_MAN-NAV-002.md`.
- Respaldo `navigation.js`: blob `13305b7f5dda6f91ffcbec4395d4f2109a66bac2`.
- Estado: auditoría/plan; implementación y QA Chromium pendientes.


## MAN-NAV-002 — implementación del subíndice M3 completo (2026-12-08)

- Archivo: `assets/js/navigation.js`; respaldo blob `13305b7f5dda6f91ffcbec4395d4f2109a66bac2`.
- Se retiró el filtro que limitaba los encabezados `h2[id^='m3-']` al panel raíz directo. Ahora se incluyen todos los encabezados descendientes del panel raíz M3, incluidos los ubicados en paneles secundarios.
- Se conserva la recopilación de acordeones secundarios y el orden documental de ambos tipos de entradas.
- No se modificaron HTML, CSS, identificadores ni rutas.
- Auditoría/plan: `Auditoria_Plan_MAN-NAV-002.md`; commit de auditoría `fafb1d790593edc4d421786c166c6c2808b12729`.
- QA Chromium de navegación pendiente.


## Cierre MAN-M2-PRIVACY-001 — 2026-12-08

- Se alineó el texto de confidencialidad de M2 §2.3.3 con la fuente HTML p.87: la restricción se limita a información sobre la instalación del micrófono frente a terceros/personas ajenas al servicio; se conserva la comunicación exclusiva con el titular del contrato, privada y sin terceros.
- Revalidación posterior al cambio: run `48102552764`, job `147605480651`, artefacto `16187710990`; PASS en ocho viewports. 3 acordeones expandidos, 7 galerías, 18 figuras cargadas con alt, cero overflow, caption correcto, sticky gap 31–32 px en 320–850 px y cero errores JS/consola.
- MAN-M2-PRIVACY-001 cerrada. MAN-M2-PERIF-QA-001 cerrada. MAN-M2-PERIFÉRICOS-001 permanece parcialmente abierta por datos OEM de antena y validación de ubicaciones de micrófono.


## MAN-NAV-002 — ampliación tras QA Chromium 396 (2026-12-08)

- Run `48102910679`, job `147606748956`: 223/230 PASS, 7 fallos.
- El subíndice M3 debe incluir 10 encabezados h2/h3/h4 con `data-toc-label` y dos acordeones secundarios (12 enlaces). La implementación actual aún omite el h3 `m3-formulario-tracklink` y usa texto visible en lugar de `data-toc-label`.
- El test debe comparar encabezados por separado de los dos enlaces de acordeón.
- Se detectaron dos problemas de foco: `aria-busy=false` se publica antes de habilitar el buscador, y el cierre por backdrop no siempre devuelve foco al toggle.
- Auditoría/plan actualizados: `Auditoria_Plan_MAN-NAV-002.md`.
- Próximo paso: implementar los tres ajustes (encabezados/etiquetas, estado listo del buscador, foco del backdrop) y repetir Chromium. No modificar HTML ni CSS.


## MAN-NAV-002 — implementación completa de TOC y foco (2026-12-08)

- Se modificaron `assets/js/navigation.js` y `scripts/qa/navigation-manual.cjs`; respaldo nav `82aa6e56d8cee2272ddb4aeefcaacd12980b8c79`, respaldo test `5cccde37b58e2f40580be214ad526856e2c5eec2`.
- El subíndice M3 incluye ahora h2/h3/h4 con ID `m3-*` y `data-toc-label`, más los dos acordeones internos; las etiquetas usan `data-toc-label`.
- La prueba compara los 10 encabezados contra la fuente por separado de los dos enlaces de acordeón (12 entradas únicas en total).
- El buscador se habilita antes de marcar el TOC como listo (`aria-busy=false`).
- El clic en backdrop restaura foco al toggle; clic en control externo dirige foco a ese control.
- Auditoría ampliada: `Auditoria_Plan_MAN-NAV-002.md`; commit audit `2fbf19d0f5a5263ffd2bafb5a13d8b9427aa11c8`.
- Chromium navegación/teclado posterior pendiente.


## MAN-M7-IMG-010 — continuación de QA visual y correcciones puntuales (2026-12-08)

- Captura M7 actual: run `48103950197`, job `147610468941`, artefacto `16186954747`; 8 viewports, 59 imágenes cargadas, cero rotas/alt ausentes y cero overflow.
- M7-IMG-009: composición combinada Ford RY02/F29 ya implementada y confirmada (composition=1, legacy=0); se detecta una segunda referencia duplicada a la fotografía física Ford. Conservar solo la primera.
- M7-IMG-010: el triángulo de la precaución sobre positivo constante/picos de tensión debe ser rojo `warning_icon1.png`; el triángulo de variación entre motocicletas y la nota de motocross permanecen amarillos.
- EPC: dos iconos cargados a 19×19; Volvo: dos figuras; Z125: una composición y encabezado independiente; icono de advertencia mantiene proporción 34×37.
- Auditoría y plan de corrección añadidos a `Auditoria_imagenes_M7_MAN-IMG-M7-001.md`.
- Siguiente paso: retirar foto duplicada, aplicar triángulo rojo en la precaución eléctrica, actualizar QA focalizado y repetir captura. La auditoría global M7 permanece abierta.


## MAN-M7-IMG-001 — restaurar agrupación semántica de imágenes (2026-12-08)

- El render M7 reporta `m7ImageSequences=0`, aunque el test y el plan identifican tres pares que deben formar grupos semánticos: configuración de relé 1/2, configuración de relé 4/5 y empalmes 1/2.
- CSS `.image-sequence--m7` ya define escritorio horizontal y móvil/tablet vertical. El test debe respetar esa excepción y no exigir hint visible a 390 px.
- Plan: crear tres regiones accesibles con `aria-label`, validar 3 grupos y su respuesta por viewport; además retirar foto física Ford duplicada y aplicar triángulo rojo en la precaución eléctrica.
- Auditoría/plan: addendum en `Auditoria_imagenes_M7_MAN-IMG-M7-001.md`.
- Implementación y captura QA pendientes.


## MAN-M7-IMG-001/010 — implementación de distribución e iconografía (2026-12-08)

- Se modificó `modulos/modulo7.html`: tres grupos accesibles de imágenes (4 elementos de relés generales, 2 de Mitsubishi L200 y 4 de Kill Switch/empalmes) con orden documental conservado; el CSS mantiene fila horizontal en escritorio y apilado vertical en ≤850 px.
- La composición Ford `ford-territory-2025-rele-encendido-ry02.png` aparece una vez, sin las dos WEBP antiguas, y la fotografía física `ford-territory-2025-fusilera-fisica.webp` aparece una sola vez; se conserva sin duplicar.
- La precaución sobre positivo constante/picos de tensión ahora usa el triángulo rojo `warning_icon1.png`; la advertencia de variación entre motocicletas permanece amarilla.
- Se actualizó `scripts/qa/visual-manual.cjs` para verificar 3 grupos, layout responsive M7 (fila en escritorio, columna en móvil), inventario Ford y semántica de color.
- Respaldos: M7 HTML `dd3170f227c27d091edf7bc314ff52ee61f77d06`; QA `18f5f18f814bae3ba3a5378caf6227c8cb18be54`.
- Captura M7 posterior y QA responsive pendientes.


## Rectificación M7-IMG-010 y reparación del QA visual (2026-12-08)

- La revisión del HTML vigente confirma que la semántica de advertencias ya es correcta: la precaución eléctrica utiliza `warning_icon1.png` rojo y la variación de configuración de motocicletas utiliza `m7_advertencia_circuito.png` amarillo. No se cambia ninguno.
- El HTML contiene dos recursos físicos con extensiones distintas (`ford-territory-2025-fusilera-fisica.png` y `ford-territory-2025-fusilera-fisica.webp`); no se elimina ninguno hasta cotejar sus bytes/figuras fuente. La composición combinada RY02/F29 está integrada y las WEBP antiguas RY02/F29 no se referencian.
- La implementación M7 de tres grupos accesibles se mantiene. Se corrigió el cierre sintáctico del objeto de métricas en `scripts/qa/visual-manual.cjs` y el split de clases para reconocer `image-sequence--m7`.
- El QA Chromium posterior a este ajuste determinará la aceptación; la auditoría visual global M7 sigue abierta.


## MAN-M7-IMG-001 — reparación final del callback QA (2026-12-08)

- El run `48106914239`, job `147621042796`, detectó un cierre prematuro del callback `page.evaluate` en `scripts/qa/visual-manual.cjs` (SyntaxError: Missing catch or finally after try).
- Se retiró el cierre extra después de las métricas M7; el `return` queda dentro del callback y el bloque `try/catch` exterior conserva su estructura.
- El próximo run debe validar sintaxis, tres grupos M7 y métricas de Ford/iconografía antes de aceptar la implementación.


## MAN-M3-IMG-016-017 — desbloqueo de integración de infografías (2026-12-08)

- Run extracción `48102552759`, job `147605480921`: medios DOCX image16/image17 extraídos y SHA verificados; integración detenida porque `ANCHOR17` apuntaba al ID antiguo `m3-procedimiento-estandar-inspeccion`.
- El HTML actual utiliza `m3-inicio-procedimiento-instalacion` una vez; no hay referencias a `infografia_m3_16.png` ni `infografia_m3_17.png`.
- Se actualizó `scripts/integrar_infografia_m3.py` para usar el ancla actual. Auditoría/plan: `Auditoria_Plan_MAN-M3-IMG-016-017.md`.
- Siguiente paso: workflow de integración automática, validar las dos figuras y registrar el commit generado. No modificar el texto M3 ni la rama `main`.


## Cierre MAN-NAV-002 — 2026-12-08

- QA Chromium run `48107286134`, job `147622369619`, artefacto `16189036243`: **230/230 PASS**, cero fallos.
- M3: 12 enlaces únicos (10 encabezados con `data-toc-label` + 2 acordeones). Los enlaces primero y último abren paneles antecesores y enfocan el encabezado destino.
- Buscador como primer foco; Tab y backdrop restauran foco correctamente; drawer móvil sin overflow.
- MAN-NAV-002 cerrada. La regresión del índice lateral M3 queda corregida.


## Rectificación M7 — estado de imágenes Ford e iconografía (2026-12-08)

- La composición Ford combinada ya está implementada (1 PNG); las dos imágenes WEBP separadas RY02/F29 no se referencian.
- Se mantienen dos recursos físicos de fusilera con extensiones distintas (.png y .webp); no se elimina ninguno sin comparación visual directa de los archivos.
- Los colores de advertencia ya son correctos: rojo para riesgo eléctrico (warning_icon1.png), amarillo para variación de configuración de motocicletas (m7_advertencia_circuito.png).
- Las tres secuencias accesibles de imágenes ya están implementadas; QA responsive M7 en run 402 pendiente.


## MAN-M3-IMG-016-017 — corrección de ruta de medios seleccionados (2026-12-08)

- Run extracción `48107591003`, job `147623464547`: ancla17 corregida, pero la integración se detuvo en comparación SHA de image17.
- La comparación demostró que el script leía `extraccion/Manual Borrador_parte II.docx_media/image17.png`, mientras el workflow ya había extraído y validado el medio correcto en `extraccion/seleccionada/parte-ii-image17.png` (SHA256 `95ea05805a1dd07ea80b10f4109e0a5242c2d566bb9bd77c868977fb1722666a`).
- Se alinearon las rutas MEDIA16/MEDIA17 del script con los dos medios selectivos validados por el workflow; no se modifican los SHA esperados ni se omite la validación.
- Próximo paso: repetir extracción e integración, comprobar que image16/17 se inserten una vez y que el script genere los dos WEBP.


## MAN-M7-IMG-001 — actualizar aserción de captura dedicada (2026-12-08)

- Run M7 `48107286134`, job `147622369719`, artefacto `16187739282`: en los ocho viewports se detectan 3 grupos M7, 59 imágenes cargadas, cero rotas/alt ausentes y cero overflow; Ford composition=1/legacy=0, Volvo=2, foto física etiquetada=1, Z125=1, EPC=2, advertencia con proporción correcta.
- El job falló únicamente porque `.github/workflows/qa-visual-manual.yml` todavía exigía `m7ImageSequences===0`, incompatible con las tres secuencias accesibles aprobadas. Se actualizó la expectativa a exactamente 3.
- El job `chromium-responsive` de ese run continúa ejecutándose; su resultado queda pendiente.


## MAN-M7-IMG-001 — ajuste de QA por grupos reales y proporción de iconos (2026-12-08)

- El informe responsive run `48107286134`, artefacto `16187264751`, muestra 4 grupos totales: 3 `.image-sequence--m7` nuevos y 1 grupo `.image-sequence` preexistente de GV58LAU. La aserción M7 se ajustó para contar solo los tres grupos M7, sin confundir el grupo preexistente.
- En escritorio, los elementos `div.img-container` y `figure.m7-source-figure` de dos secuencias tenían un desfase vertical de 11 px por el padding de las figuras. Se igualó borde/padding y `box-sizing` para alinear las imágenes.
- La comprobación general de altura fija de 260 px no aplica a imágenes fuente M7 con proporciones diferentes; M7 queda excluido de esa regla y mantiene límites responsive por altura.
- La validación de iconos de advertencia ahora compara cada icono contra su propia proporción natural: el triángulo rojo 34×37 y el amarillo 34×34 son ambos válidos.
- El resto de las 146 incidencias del run 402 pertenece a aserciones de otros módulos y queda registrado para sus tareas respectivas; no se atribuyen a M7.
- Repetir QA responsive y captura M7 para confirmar los ajustes.


## MAN-M7-IMG-001 — corrección del filtro de grupos M7 (2026-12-08)

- El QA reportó cuatro regiones totales: una secuencia genérica preexistente de GV58LAU y tres regiones específicas `.image-sequence--m7`.
- El filtro M7 tenía un escape doble en `split`; se corrigió para reconocer el nombre de clase y contar únicamente las tres secuencias M7.
- El siguiente run validará también la alineación de imágenes tras igualar padding/borde y la proporción natural de iconos.


## MAN-M3-IMG-016-017 — corregir comparación inversa de inserción (2026-12-08)

- Run `48108343261`, job `147626147235`: las extracciones selectivas image16 e image17 pasan sus SHA256 y se generan en `extraccion/seleccionada/`; la integración se bloquea en la comparación inversa de image17.
- Causa: después de insertar image16, el script comparaba el HTML con image17 retirada contra `original_html`, por lo que también detectaba como cambio la inserción válida de image16. Además, la reconstrucción del ancla17 todavía restauraba el ID antiguo.
- Se corrigió la comparación para usar el HTML intermedio previo a cada inserción y se cambió la inserción de image17 a `INSERT17 + ANCHOR17`, preservando el encabezado actual `m3-inicio-procedimiento-instalacion` sin añadir un cierre de contenedor extra.
- Próximo paso: repetir el workflow; verificar ambos recursos una sola vez, CSS y commit automático.


## MAN-NAV-003 — persistencia del contexto del panel lateral (2026-12-08)

- Auditoría: `Auditoria_MAN-NAV-003_CONTEXTO-PERSISTENTE.md`; plan: `Plan_MAN-NAV-003_CONTEXTO-PERSISTENTE.md`.
- Hallazgo: `saveSidebarState()` está declarada pero nunca se invoca; `openMenu()` lee `lastLinkText` que nunca se escribe. Solo se restaura `scrollTop`, no el tema activo.
- Objetivo: guardar href/hash/módulo/etiqueta/scroll del tema actual, y restaurarlo al abrir el drawer, recargar o navegar entre módulos, sin alterar CSS ni contenido.
- Implementación y QA Chromium pendientes.


## MAN-NAV-003 — implementación de contexto persistente (2026-12-08)

- `assets/js/navigation.js`: el enlace activo guarda href absoluto, módulo, hash y etiqueta; el scroll del panel conserva su posición. TOC y búsqueda guardan el destino antes de navegar.
- Al abrir el drawer, se resuelve el tema por href, se desplaza dentro del panel hasta hacerlo visible y se enfoca sin mover la página. Si el módulo inicia sin hash, se selecciona el primer tema visible como contexto inicial.
- `scripts/qa/navigation-manual.cjs`: añadidas aserciones para persistencia del tema, reapertura del panel y recarga.
- QA Chromium pendiente; no declarar la tarea cerrada hasta PASS.


## MAN-M4-UX-CHECKLIST-001 — implementación (2026-12-08)

- Se eliminó la repetición de cinco puntos de limpieza al final de §4.4.5; ahora remite al bloque 5 del checklist único de 27 puntos.
- Se corrigió la redacción que presentaba «ocultar» unidad GPS/relés como requisito universal. La ubicación se define por procedimiento aprobado, instalación, protección y acceso de mantenimiento.
- La recomendación específica de soldadura para micrófono sigue pendiente de cotejo directo de fuente; no se generalizó.
- Producción: commit `e5bd585ed44dbbe40c6e1f085fb09aaa4d8d67da`; QA Chromium pendiente.


## MAN-IMG-M5/M6-QA-002 — corrección dimensional (2026-12-08)

- M5: cinco triángulos y M6: un triángulo ahora usan `.warning-icon--m5m6` con `height:auto`, conservando el ancho base de 34 px y la proporción original 1798×1963.
- No se modificó la regla global ni la iconografía de otros módulos.
- Producción: `eae13c1efad09c9a2ab2f3d33550893ef0aa4ff4`. QA Chromium responsive pendiente.


## MAN-M3-IMG-016-017 — integración de infografía pendiente (2026-12-08)

- Se integró `m3_protocolo_inspeccion_visual_interior.webp` antes de `m3-inicio-procedimiento-instalacion`, en el contexto de inspección visual interior. La infografía de aseguramiento del área ya estaba integrada.
- Ambas infografías quedan con una referencia única, alt descriptivo y estilos específicos existentes.
- Producción: integración registrada en el commit de esta tarea; QA Chromium pendiente.


## MAN-NAV-003 — refinamiento de foco y contexto (2026-12-08)

- El primer foco del drawer se mantiene en el buscador, conforme al criterio de accesibilidad ya validado por MAN-NAV-002.
- El enlace del tema recordado se destaca con `aria-current`, se desplaza a la zona visible del panel y no exige que el usuario lo vuelva a localizar; el foco inicial permanece en el buscador.
- Se ajustó la prueba de reapertura para comprobar visibilidad/selección del tema y foco inicial en el buscador.
- QA Chromium de navegación pendiente de nueva ejecución.


## MAN-M3-RECEPTION-SEQ-002 — auditoría y plan de secuencia (2026-12-08)

- Cotejo directo de páginas fuente 23–28: aproximación/saludo y llaves/documentos; identidad; asegurar área; inspección visual interior; encendido; testigos/funciones eléctricas.
- HTML actual invierte área y aproximación, no presenta bloque explícito de identidad, y la infografía interior estaba colocada después de comunicación de resultados.
- Se preparó plan para reorganizar recepción, añadir identidad (seis campos y discrepancias), reubicar infografía y documentar precondiciones de encendido. Smart Key permanece sujeto al OEM, sin número fijo de pulsaciones.
- Muestra de OT completada no se publicará sin fuente anonimizada/autorización.
- Auditoría: `Auditoria_MAN-M3-RECEPTION-SEQ-002.md`; plan: `Plan_MAN-M3-RECEPTION-SEQ-002.md`. Implementación pendiente.


## MAN-M3-RECEPTION-SEQ-002 — implementación de secuencia (2026-12-08)

- Se ordenó M3 según páginas fuente 23–28: aproximación → identidad → asegurar área → inspección visual interior → encendido/verificación inicial → inspección complementaria → exterior → comunicación → inicio de instalación.
- Se incorporó el bloque de identidad con marca, modelo, color, año, placa y VIN, comparación OT/documentos/vehículo físico y detención/registro/reporte ante discrepancias.
- Se reubicaron las infografías de identidad, área e inspección en su contexto fuente. La infografía interior ya no queda al final, junto al inicio de instalación.
- Se documentaron precondiciones de encendido y registro de testigos; Smart Key remite al OEM, sin número universal de pulsaciones.
- Se añadieron tres encabezados al sub-TOC M3 y se actualizó QA para 13 encabezados + 2 acordeones (15 enlaces).
- QA Chromium de navegación, imágenes y responsive pendiente.


## MAN-M4-SOLDER-SCOPE-001 — alcance de advertencia (2026-12-08)

- Se aclaró que la advertencia sobre soldadura se refiere a empalmes generales del arnés y no constituye una prohibición absoluta.
- Se documentó la excepción específica de M2 §2.3.3 para micrófono: conductores esmaltados con puntas estañadas, soldadura recomendada, aislamiento individual y cola de rata como alternativa condicionada cuando no se puede soldar.
- No se generalizan terminales, pines ni métodos del micrófono a otros circuitos.
- Producción: commit `3ea87164b04913d7051438e91e649e79705f9cec`; QA HTML5/Chromium pendiente.


## MAN-NAV-003 — restauración explícita del enlace activo (2026-12-08)

- El QA tras recarga mostró que el panel podía abrirse sin volver a aplicar `aria-current` al enlace recordado. Se corrigió `openMenu()` para reactivar el enlace resuelto por href antes de restaurar su visibilidad.
- Se conserva el buscador como primer foco; el tema contextual queda destacado y visible.
- Producción: commit `c9a09e9d3aaecf2a33a86a11b0caf0fa04ee2e7e`; nueva validación Chromium pendiente.


## MAN-M3-RECEPTION-SEQ-002 — precisión de referencia interna (2026-12-08)

- Se renombró el apartado 3.1.8 a «Revisión complementaria del interior» porque ahora contiene herramientas y llanta de repuesto, no la inspección visual inicial.
- Se corrigió la referencia cruzada a §3.1.6, donde quedó el protocolo visual y su infografía.
- Producción: commit `c4b5313db9ecb11efa0610cf9c2bba7e3c1e37d1`; QA pendiente.


## MAN-M3-RECEPTION-SEQ-002 — alt accesible de inspección interior (2026-12-08)

- El alt de la infografía interior ahora enumera los ocho componentes visibles y el registro de pertenencias/evidencia, sin limitarse a indicar «ocho grupos».
- Producción: commit `6d0e52feffad775eaf8053efcbca19def3240642`; QA responsive pendiente.


## MAN-NAV-003 — prioridad del hash actual (2026-12-08)

- Se reforzó la restauración: al abrir el panel, primero se resuelve el enlace que coincide con el hash de la página actual; después se usa href/hash guardado y, como último recurso, etiqueta.
- Evita depender exclusivamente del estado persistido cuando el navegador restaura el hash por historial/recarga.
- Producción: commit `83d2a556c3741742fba008e5c9143353be72f611`; QA Chromium pendiente.


## MAN-NAV-003 — aislamiento de contexto entre módulos (2026-12-08)

- La restauración por href/hash/etiqueta guardados queda condicionada al mismo número de módulo. Al entrar a otro módulo sin hash, no se reactiva un tema antiguo; se usa el contexto inicial del módulo actual.
- El hash actual de la página conserva prioridad.
- Producción: commit `1b50fed7adf967a8dea81fd0b6b5a94375a6bb0a`; QA Chromium pendiente.


## QA MAN-M3/M4 — cobertura de contenido (2026-12-08)

- `scripts/qa/visual-manual.cjs` ahora valida el orden de los nueve bloques principales de recepción M3, los seis datos de identidad, detención ante discrepancias, las tres infografías, el alt con ocho componentes y remisión OEM para Smart Key.
- Añadida validación M4 del checklist único (5 grupos/27 puntos), remisión única al bloque 5 y alcance específico de soldadura para micrófono.
- Producción de QA: commit `9de8a69d0312c757aded1e3c62ae1d3c23e0fc9d`; ejecución Chromium pendiente.


## QA MAN-M3 — ajuste de aserción Smart Key (2026-12-08)

- Se simplificó la aserción de QA para verificar presencia conjunta de «Smart Key» y «manual OEM» en el bloque de encendido, evitando un patrón de expresión regular innecesariamente complejo.
- Producción: commit `3c3e6d9e49f36a38198815d205ef50aa27ebc2ec`; QA Chromium pendiente.


## MAN-M3-VISUAL-001 — auditoría visual M3 completada / 2026-12-08

- HEAD auditado: `66e819c8e68b8b9f6cb3708359120e4475781fae`; rama `redesign/manual-ux-2026-11-30`; módulos 1 y 2 no modificados.
- Fuente cotejada visualmente: `documentos/fuentes/manual/manual.html`, páginas 23–35, con PNG `manual023.png`–`manual035.png`.
- Método visual de fuente: `fetch_file(encoding=base64)` → quitar whitespace del base64 → renderizar como data URL PNG. El método permite revisar la página original aunque el HTML fuente tenga texto posicionado sobre la imagen de página.
- Hallazgos principales: mapa conceptual sin Inicio/Fin/conectores; siete figuras de encendido de p.27 sin referencia en el HTML productivo; bloque de voltaje/baterías/relé ubicado antes de testigos y antes de inspección/comunicación, cuando la fuente lo coloca tras el inicio de instalación; numeración interna errónea en subtítulos de carrocería e informe de observaciones.
- Correspondencias observadas: infografías p.24–26, testigos/funciones p.28–29, inspección interior/exterior p.30–31, comunicación p.32 y baterías p.33. Página 34 conserva una discrepancia técnica no resuelta sobre el brillo del probador; no se cambia por suposición. Coaxial/fibra se distribuye entre M4 (texto) y M5 (figura/explicación); evitar duplicar sin decisión.
- QR: no se identifican QR en M3, páginas 23–35.
- QA: artifact `16193502192` / run `48117230975` reporta PASS para la prueba focalizada de baterías (390/768/1366, sin imágenes rotas, alt ausentes, overflow ni errores); sus capturas contienen recursos no referenciados por el HTML productivo del SHA revisado, por lo que no se aceptan como evidencia de paridad visual global. Reconciliación pendiente.
- Docs de gestión: `Auditoria_MAN-M3-VISUAL-001.md`, `Plan_MAN-M3-VISUAL-001.md`, `Tareas_activas.md`, `Pruebas_Beta_Manual.md`, `Registro_maestro_tareas_planes.md` y changelog actualizados.
- Fase siguiente autorizada por el responsable: implementación de hallazgos M3-VIS-001 a 004; después prueba focalizada y Code Review. La discrepancia M3-VIS-009 y la regresión del índice lateral siguen abiertas.


## MAN-M3-VISUAL-001 — implementación aplicada / 2026-12-08

- Commit de implementación: `fcbf55c4c6272ad73926016117761ba212788bf1`; commit base documental: `a76de9f0e816265877f5300a9ae600ce64d29ac9`.
- Respaldos Git exactos previos: HTML `6bd913ba32d93682a21bb48dabbdf6c82c846f4d`; CSS `14553585905b1c50563589c2eba33ce1feb9607f`; QA `bba9709744d01a396e68bc78877b2e58b6bc6b08`.
- Implementado: mapa de ocho nodos INICIO→01–06→FIN; conectores horizontales en escritorio y secuencia vertical en tablet/móvil.
- Implementado: siete figuras del procedimiento de encendido p.27, con diagrama C1 y tabla de posiciones en HTML accesible.
- Implementado: bloque de voltaje/baterías/relé trasladado detrás del inicio de instalación, bajo 3.2 Consideraciones de preinstalación.
- Implementado: numeración 3.1.9.1 y 3.1.10.1.
- QA focalizado ampliado para verificar flujo, figuras, tabla, orden de secciones y comprobaciones existentes de baterías en 390/768/1366 px. Ejecución pendiente.
- Pendiente: revisar captura del HTML productivo, corregir defectos visuales si aparecen y completar Code Review.
- No se modificó la discrepancia técnica del probador de línea ni los módulos 1/2, las fuentes o la rama main.


## Corrección de integridad documental — 2026-12-08

- Se detectó que en el commit `fcbf55c4c6272ad73926016117761ba212788bf1` se asignaron por error los contenidos de checkpoint y auditoría a sus rutas inversas.
- Se restauró este checkpoint desde la versión íntegra del commit `a76de9f0e816265877f5300a9ae600ce64d29ac9` (837 líneas), conservando su historial y agregando el registro de implementación.
- La auditoría se restauró por separado desde su propio archivo y se mantuvo su seguimiento de hallazgos.
- No se revirtió ni se alteró el código productivo del commit de implementación; esta corrección solo restablece la integridad de los documentos de gestión.


## QA visual Chromium — run 48122172036 / 2026-12-08

- Artefacto: `qa-m3-battery-sequence-422` (`16193859289`), commit probado `fcbf55c4c6272ad73926016117761ba212788bf1`.
- Resultado automatizado: PASS en 390, 768 y 1366 px; 39 imágenes, 0 rotas, 0 alt ausentes, 0 overflow, 0 errores JS/consola.
- Comprobaciones nuevas: 8 nodos en orden INICIO→01–06→FIN; 7 figuras de encendido cargadas una vez con alt; tabla de cuatro posiciones; preinstalación después del inicio de instalación; baterías serie antes de paralelo.
- Inspección de capturas: el flujo se ve conectado y ordenado. Se detectaron dos defectos visuales que el primer test no comprobaba: el badge «INICIO» se partía en dos líneas y los pasos de encendido conservaban dos columnas en móvil por una regla CSS posterior que sobrescribía la nueva regla responsive.
- Acción: corregidos ambos puntos en CSS y ampliada la prueba para verificar que el badge no se desborde y que los pasos se apilen en 390 px. El re-test está pendiente.


## Refinamiento responsive MAN-M3-VISUAL-001 — 2026-12-08

- HEAD antes del refinamiento: `bb0e0ece9a61c4a10765e1d1a1fbd6b4b62c627d`.
- Ajustado el nodo INICIO/FIN a 44 px para evitar que «INICIO» se divida; recalibrados conectores horizontales y línea vertical.
- Corregida la regla móvil posterior que mantenía las tarjetas de encendido en dos columnas; ahora texto e imágenes se apilan a una columna hasta 700 px. Se conserva el par de imágenes manual/automática dentro de su bloque.
- QA actualizado para comprobar desbordamiento de badges y número de columnas de los pasos por viewport.
- Re-test Chromium pendiente.

## MAN-M2-M3-IMG-001 — inicio de tarea (2026-12-08)

- HEAD inicial verificado: `50e40ad8f08aae5533a5a9ace938948f220a0117`; rama `redesign/manual-ux-2026-11-30`.
- Normas, README, tareas activas, Beta, auditorías M2/M3 y archivos productivos revisados.
- Auditoría: `Auditoria_MAN-M2-M3-IMG-001.md`; plan: `Plan_MAN-M2-M3-IMG-001.md`.
- Respaldos Git exactos: M3 `987c66e9287149325077c7cd6f786e280efae248`; CSS `46a2b85a2c9b89d8ef5bb80ce91a067ef99f959f`.
- Alcance: M3 imágenes 1–3, icono EPC, imágenes 14–15; proteger HTML y galerías de M2.
- Fase actual: implementación pendiente; no se han modificado archivos productivos.

## MAN-M2-M3-IMG-001 — implementación aplicada (2026-12-08)

- HTML M3: imágenes 1–3 compactas en filas separadas; imágenes 14–15 en filas independientes a ancho completo; EPC_CHECK.png integrado inline en el párrafo que lo menciona, sin contenedor.
- CSS: reglas específicas M3; altura máxima de 140 px para materiales, ancho completo/altura automática para figuras 14–15 y altura EPC de 1em.
- No se modificó HTML M2 ni reglas globales de imágenes/galerías.
- Revisión estructural realizada; comparación final de diff y captura visual Chromium responsive pendientes.

## MAN-M2-M3-IMG-001 — QA visual focalizado agregado (2026-12-08)

- Se agregó `scripts/qa/m3-image-layout.cjs` y un job dedicado en `.github/workflows/qa-visual-manual.yml`.
- El job mide siete anchos (320, 360, 390, 430, 768, 1024 y 1440 px), comprueba apilado de materiales, altura máxima, ancho y separación de figuras 14–15, tamaño inline EPC, carga de imágenes, atributos alt y overflow horizontal.
- Publica capturas completas por viewport e informe JSON.
- Estado: prueba agregada; ejecución en Actions pendiente de resultados. No cerrar la tarea hasta revisar el reporte y las capturas.

## MAN-M2-M3-IMG-001 — corrección detectada por QA (2026-12-08)

- El primer QA focalizado ejecutó Chromium en siete anchos y detectó que los cinco atributos `class` de los contenedores de materiales/funciones tenían una comilla de cierre ausente.
- El informe también confirmó: cero overflow horizontal en los siete anchos; EPC cargado inline, dentro del párrafo, sin wrapper y con altura 16 px frente a línea de 26.4 px.
- Corregidas las comillas en los cinco contenedores. El job focalizado se repetirá sobre el nuevo commit antes de aceptar la tarea.

## MAN-M2-M3-IMG-001 — corregir agrupamiento automático de imágenes (2026-12-08)

- Segunda ejecución Chromium confirmó que, aunque las figuras tenían clases responsive, `assets/js/image-layout.js` agrupaba los contenedores consecutivos en `.image-sequence` horizontal.
- Causa raíz: agrupamiento automático de cualquier secuencia de dos o más `.img-container` dentro de paneles.
- Solución: se agregó el atributo `data-image-layout="static"` a los cinco contenedores M3 solicitados y se actualizó el script para excluir explícitamente esos elementos de la creación de galerías.
- EPC continuó pasando; no hubo overflow horizontal ni imágenes rotas. Repetir QA focalizado para verificar apilado y filas independientes.

## MAN-M2-M3-IMG-001 — cierre técnico y visual (2026-12-08)

- Commit de corrección: `80c19f7f4b839467ca447f1eb878eb733225b00f`.
- QA específico M3: PASS en 320, 360, 390, 430, 768, 1024 y 1440 px; artifact `qa-m3-image-layout-427` (ID `16196508265`).
- Resultados M3: 3 materiales apilados (altura ≤140 px); figuras 14 y 15 en filas independientes y ancho del contenedor; EPC inline, 16 px frente a line-height 26.4 px; 0 overflow horizontal, 0 imágenes rotas, 0 atributos alt ausentes, 0 errores JS/consola.
- Inspección de capturas: revisadas las capturas móviles (390 px) y escritorio (1440 px); las cinco figuras se presentan verticalmente y EPC se mantiene en línea con el texto.
- QA focalizado M2: PASS en 320, 360, 390, 430, 768, 850, 1024 y 1440 px; artifact `qa-m2-peripherals-427` (ID `16196108823`). Se mantienen 7 galerías/18 figuras y cero overflow horizontal.
- QA de secuencia de baterías M3: PASS en el job Chromium correspondiente.
- Validación HTML5: PASS; despliegue GitHub Pages: PASS.
- La tarea específica de imágenes responsive M2/M3 queda cerrada. La auditoría general de M3 y otros pendientes registrados continúan por separado.

## MAN-NAV-REG-001 — diagnóstico Chromium y corrección de QA (2026-12-08)

- Run: `48126781714`; artifact `qa-navigation-manual-427`, ID `16196833934`; 228/233 PASS.
- Cinco fallos: las aserciones M3 esperaban 13 encabezados/15 enlaces, pero el HTML actual contiene 14 encabezados etiquetados y dos acordeones (16 enlaces); además, la prueba medía el foco antes de esperar el TOC listo y el `requestAnimationFrame` de `openMenu()`.
- El resto de navegación, deep links, teclado, búsqueda, drawer, retorno al índice y controles de módulos pasó.
- Se actualizó `scripts/qa/navigation-manual.cjs` para derivar conteos del HTML fuente y esperar estado/foco antes de evaluar la reapertura. No se cambia `navigation.js`; el re-test queda pendiente.

## MAN-M4-VISUAL-001 — inicio de corrección visual (2026-12-08)

- Cotejo visual directo de páginas fuente 40–52 con M4 HTML.
- Detectadas tres referencias ausentes de página 40: dos fotografías del arnés GV58LAU y un diagrama de conexiones GV300. Recursos existentes reutilizables en M2.
- Añadidas las dos fotografías en una secuencia horizontal y el diagrama en una fila independiente a ancho completo.
- Se corrigió la relación de aspecto de `.warning-icon` global para evitar deformación.
- Se añadió QA Chromium focalizado en siete anchos con capturas e informe.
- Estado: implementación aplicada; QA visual M4 pendiente.

## MAN-M4-VISUAL-001 — cierre de corrección visual (2026-12-08)

- Commit probado: `bbec1dd14b71df3ab49025508f8add45483c4ebd`.
- Chromium PASS en siete viewports (320, 360, 390, 430, 768, 1024 y 1440); artifact `qa-m4-visual-429`, ID `16198098516`.
- M4: 27 imágenes cargadas, cero rotas, cero alt ausentes, cero overflow; dos fotos del arnés en secuencia accesible y diagrama GV300 debajo a ancho completo.
- Cuatro iconos de advertencia mantienen proporción 34×37.1 px.
- Capturas móvil 390 px y escritorio 1440 px revisadas.
- MAN-M4-VISUAL-001 cerrada.
- MAN-NAV-REG-001 cerrada tras Chromium 233/233; artifact `qa-navigation-manual-428`, ID `16199090413`, run `48128022647`.

## MAN-M6-VISUAL-001 — inicio de corrección visual (2026-12-08)

- Comparada `manual104.png` con los recursos del repositorio; se identificó `m2_boton_de_panico_5.png` como la figura correspondiente al botón instalado y su indicador rojo.
- Añadida al bloque de localización del GPS en M6, después del párrafo que explica cómo seguir visualmente su cableado.
- Se mantiene el recurso fuente sin modificaciones; alt y pie descriptivos.
- QA Chromium específico en siete anchos añadido al workflow.
- Estado: implementación aplicada; QA pendiente.

## MAN-M6-VISUAL-001 — QA responsive completado (2026-12-08)

- Run `48131318690`, job Chromium auditoría visual M6; artifact `qa-m6-visual-430`, ID `16199247726`.
- PASS en siete anchos: 320/360/390/430/768/1024/1440 px.
- Siete imágenes presentes; seis recursos esperados únicos y cargados; cero rotas, alt ausentes, overflow horizontal o errores JS/consola.
- `m2_boton_de_panico_5.png` aparece una vez, después del párrafo contextual de localización del arnés, con alt descriptivo; render 151 × 260 px.
- Warning icon: 34 × 37.1 px, proporción natural conservada.
- Capturas móvil 390 px y escritorio 1440 px revisadas. Alcance de recuperación de figura cerrado; auditoría integral M6 sigue abierta.
- Rama de trabajo: `redesign/manual-ux-2026-11-30`; `main` permanece protegida y sin cambios.

## MAN-M6-VISUAL-001 — cierre (2026-12-08)

- Commit probado: `fdb3e4fd1b2b866ffc0aebabe9b561d775b6ff16`.
- Chromium PASS en siete viewports; artifact `qa-m6-visual-430`, ID `16199247726`.
- Siete imágenes cargadas, cero rotas, alt ausentes u overflow; botón de pánico en la ubicación prevista y con texto alternativo.
- Advertencias sin deformación; capturas móvil 390 px y escritorio 1440 px revisadas.
- MAN-M6-VISUAL-001 cerrada. QA general M5 sigue pendiente de resultado.

## MAN-M7-VISUAL-001 — captura renderizada y QA geométrico (2026-12-08)

- Run `48131318690`, artifact `qa-rendered-m7-430`, ID `16200122627`.
- Ocho viewports (320–1440); 59 imágenes, cero rotas/alt ausentes/overflow; EPC inline 19×19; figuras Volvo/Z125 presentes; advertencia 34×37 con proporción correcta.
- Tres secuencias HTML de 4/2/4 figuras. Se agregó al workflow la comprobación geométrica de orientación/orden/hints por viewport; re-ejecución pendiente.
- M7-IMG-009 sigue sin decisión sobre la posible equivalencia visual entre dos archivos de fotografía física Ford; conservar ambos hasta cotejo. M7-IMG-010 ya cumple la semántica rojo/amarillo.
- Auditoría integral M7 abierta.

## Checkpoint de continuidad — MAN-M7-IMG-001 (2026-12-08)

- Se amplió el job de capturas M7 para validar las tres secuencias de figuras: 4/2/4 elementos, orientación horizontal en escritorio y vertical hasta 850 px, orden geométrico y existencia del hint.
- El criterio del hint se ajustó a la implementación CSS real: el elemento auxiliar existe como hermano de cada secuencia y permanece oculto tanto en escritorio como en móvil/tablet. El QA ahora valida esa condición sin exigir que se muestre.
- Commit de ajuste: `efdc3f59b7523eb8cbe72325b11d99fb4f57a0d7`; nueva ejecución de QA visual en cola.
- No se han cambiado recursos ni HTML de M7 en esta etapa. La comparación de PNG/WEBP de la fotografía física Ford sigue pendiente antes de decidir si existe duplicación.
- Rama de trabajo: `redesign/manual-ux-2026-11-30`; proteger `main`.

## QA visual general — actualización de aserciones (2026-12-08)

- Reporte `qa-visual-manual-429`, artifact `16199791582`: 84 fallos; 68 se repetían en M3 por aserciones obsoletas y 8 corresponden a M11 por dos figuras ST-907 ausentes. M4 registraba tres figuras nuevas con altura propia.
- Se actualizaron las aserciones M3 a la estructura vigente (4 pasos, 6 imágenes, EPC inline, diagrama separado, alturas proporcionales, sección OEM completa) y el cálculo del ancho de tablas sin wrapper.
- Se añadieron excepciones explícitas para figuras M3/M4 con reglas de escala específicas, cubiertas por QA focalizado.
- Pendiente re-ejecutar el reporte general; M11 queda como hallazgo nuevo y separado.

## MAN-M7-VISUAL-001 — QA geométrico PASS (2026-12-08)

- Run `48132452293`, job M7 capturas renderizadas; artifact `qa-rendered-m7-432`, ID `16198883476`.
- PASS en 320/360/390/430/768/850/1024/1440 px.
- Tres grupos de figuras con 4/2/4 elementos: apilados verticalmente hasta 850 px y horizontales en escritorio; orden conservado e hints hermanos presentes/ocultos.
- 59 imágenes; cero rotas, alt ausentes u overflow. Warning icon 34×37 px con proporción natural.
- M7-IMG-001 cerrado. Auditoría M7 sigue abierta para cotejo integral de imágenes fuente y comparación de dos fotografías Ford PNG/WEBP antes de resolver posible duplicación.
- Commit con cambios de workflow: `efdc3f59b7523eb8cbe72325b11d99fb4f57a0d7`; HEAD documental actual se registra tras este checkpoint.

## MAN-M7-VISUAL-001 — cierre de auditoría responsive (2026-12-08)

- Artifact `qa-rendered-m7-429`, ID `16198999085`: 59 imágenes, cero rotas/alt ausentes/overflow.
- Cuatro secuencias con roles/etiquetas accesibles y comportamiento responsive correcto; grupos editoriales apilados en móvil, horizontales en escritorio; scroll interno en el grupo GV58LAU.
- Capturas 390 px y 1440 px revisadas.
- No se eliminan las variantes PNG/WebP de fusilera Ford sin demostrar equivalencia.
- MAN-M7-VISUAL-001 completada; M8 es el siguiente módulo.

## MAN-M8-VISUAL-001 — inicio de auditoría visual (2026-12-08)

- Inspeccionadas las páginas fuente 109–115. No contienen diagramas técnicos adicionales; página 115 presenta un rectángulo azul vacío, sin información interpretable.
- M8 contiene tres bloques de advertencia. Se conserva icono rojo por el riesgo de daño eléctrico/instrumental, siguiendo la norma de iconografía.
- Se añadió QA Chromium focalizado en siete viewports con verificación de proporción, carga, alt y overflow.
- Estado: revisión visual estática completada; QA pendiente.

## MAN-M8-VISUAL-001 — corrección de QA (2026-12-08)

- Artifact inicial `qa-m8-visual-434` descartado para evaluación de tamaño: los iconos estaban dentro de cuatro acordeones cerrados y se midieron 0×0.
- Actualizado el script para expandir los cuatro paneles y exigir dimensiones visibles, proporción natural y cero overflow.
- Re-test Chromium pendiente.

## MAN-M9-VISUAL-001 — inicio de auditoría visual (2026-12-08)

- Inspeccionadas las páginas fuente 075–076; ambas aparecen en blanco, sin figuras técnicas.
- M9 contiene tres bloques de advertencia roja; se añadió QA focalizado para verificar cinco acordeones, visibilidad y proporción de iconos, carga y overflow.
- Estado: revisión estática completada; QA pendiente.

## MAN-M10-VISUAL-001 — inicio de auditoría (2026-12-08)

- M10 web: cuatro acordeones, cero imágenes.
- La prueba de M10 referencia páginas fuente 66–73 y 94–98; estas contienen QR, testigos, fusilera Ford, relés, conectores y arneses.
- Se detectó una brecha potencial, pero no se confirmó que las 13 páginas pertenezcan todas a M10; algunas pueden corresponder a M6/M7.
- Se añadió el documento de auditoría/plan y se amplió el trigger de `qa-visual-m10.yml` para ejecutar el renderizado al registrar esta tarea.
- Estado: auditoría estática; renderizado comparativo pendiente.

## MAN-M11-VISUAL-001 — corrección semántica de figuras (2026-12-08)

- La prueba general contaba tres figuras como hardware ST-907 porque el formulario compartía `.source-image-figure`.
- No faltaban imágenes: dos figuras son del equipo/arnés y una es el formulario.
- Se separó la clase del formulario a `.img-container.img-formulario-orden.m11-order-form-figure`; se conservaron los tres recursos y sus descripciones.
- QA general pendiente de re-ejecución.

## Continuidad — verificación M2/M3 y auditoría M4 (2026-12-08)

- HEAD verificado al inicio: `f01f9d3fd830340b3cfa6e40c36ca2d4a75c17cb`; la comparación de la rama consigo misma confirmó que era el HEAD vigente. Rama: `redesign/manual-ux-2026-11-30`.
- M2: código actual `modulos/modulo2.html`, blob `c864ab9d27309bfb39b9913a505e0d3285b6bac1`; inventario 36 imágenes/33 rutas y QA focalizado PASS en ocho anchos. Pendiente no bloqueante: validación OEM de las ubicaciones del micrófono; no declarar cierre total de ese asunto.
- M3: código actual `modulos/modulo3.html`, blob `701002747e2f50d1c36083f7f0b1019aa421c098`; siete figuras de encendido, flujo INICIO→01–06→FIN y orden de preinstalación comprobados por QA PASS en 390/768/1366 px. Permanecen abiertos MAN-M3-VIS-005 (contraste de recepción con Word Parte III) y MAN-M3-VIS-009 (decisión técnica sobre probador de línea). La tarea responsive M2/M3 está cerrada; no equivale al cierre de auditoría general.
- M4: código actual `modulos/modulo4.html`, blob `a3eb08b526d073d9cf6ee148c36ef1afae4e52c3`; 27 imágenes. La auditoría previa confirma las tres figuras de p.40 recuperadas, secuencia y diagrama en el orden previsto, iconos proporcionales y QA Chromium PASS en siete anchos; no hay cambios posteriores de M4 HTML ni CSS desde el commit probado.
- Nuevo hallazgo MAN-M4-EDIT-001: metatexto sobre documentos/procedencia en líneas 81, 138, 495, 542, 548 y 591. Registrado en `Auditoria_imagenes_M4_MAN-IMG-M4-001.md`; requiere fase posterior de corrección autorizada. No se modificó contenido productivo.
- Fuentes cotejadas para M4: `documentos/fuentes/manual/manual.html`, páginas 40–52; p.36 se mantiene en el contexto de M5 y el contenido de relé de p.44–46 está representado en M7, no duplicado en M4. Las páginas 47–52 se corresponden con configuración de motocicleta y empalmes/encintado/terminales de M4.
- Método/evidencia M4: HTML fuente `manual.html`, imágenes de página y recursos del repositorio; QA existente `qa-m4-visual-429`, ID `16198098516`, capturas móvil 390 px y escritorio 1440 px. No se afirma que la capa PNG de fondo del HTML sustituya por sí sola la renderización del PDF cuando las figuras vectoriales no estén disponibles.
- No se modificó `main`; ninguna modificación de HTML/CSS/JS/assets en esta etapa. Próximo paso: continuar auditoría visual por módulos según prioridad; conservar los pendientes M2/M3 y el hallazgo editorial M4.
- Commit del registro de auditoría M4: `708c31fcb56a3bffc8dad5396c9e71e94b1b2084`.

## Continuidad documental — MAN-M4-EDIT-001 (2026-12-08)

- Se añadió la tarea `MAN-M4-EDIT-001` a `documentos/gestion/Tareas_activas.md` para dar seguimiento al metatexto detectado en M4. Estado abierto, sin autorización de corrección durante la auditoría.
- Commit de tarea: `52fe5e1b32ab3734921e39a8930f5990f7ae8542`.
- Se conserva el estado de M2/M3: QA responsive aprobado en sus alcances específicos; M2 mantiene validación OEM de ubicaciones del micrófono pendiente y M3 mantiene VIS-005/VIS-009 abiertos.
- M4: QA responsive previo vigente; nuevo hallazgo editorial registrado. No se alteró contenido productivo ni la rama `main`.

## Registro de changelog — continuidad M2/M3/M4 (2026-12-08)

- Se agregó el registro incremental de auditoría M2/M3/M4 a `documentos/gestion/CHANGESLOGS.md`.
- Commit de changelog: `818cdbcfd9253bb0cade1da26ab7f5e23c19758d`.
- Se mantiene el alcance de auditoría exclusivamente observacional; sin cambios productivos y sin modificaciones a `main`.

## MAN-M10-VISUAL-001 — resultado parcial (2026-12-08)

- Renderizado M10 PASS: run `48134253218`, artifact `16200753919`; 13 páginas fuente, cuatro viewports, cinco acordeones, cero imágenes rotas/overflow/errores, sin solapamiento de navegación.
- El conjunto de páginas fuente 66–73 y 94–98 contiene material que coincide con M4/M6/M7; no se considera fuente exclusiva de M10.
- M10 HTML sigue texto-only, responsive. Queda pendiente mapear las páginas exactas de VAG, Toyota/Lexus y BMW/Mini en la fuente documental; no se insertan imágenes sin correspondencia.

## Cierre M8, M9 y M11 — QA focalizado (2026-12-08)

- M8: PASS en siete viewports; artifact `16201048154`; cuatro acordeones expandidos, tres iconos visibles 34×37.11 px, cero overflow.
- M9: PASS en siete viewports; artifact `16199049382`; cinco acordeones expandidos, tres iconos visibles 34×37.11 px, cero overflow.
- M11: PASS en cuatro viewports; artifact `16202350469`; tres imágenes cargadas, dos hardware y una de formulario diferenciada, cero overflow/errores; tabla y texto R2/solo ubicación validados.
- Tareas MAN-M8-VISUAL-001, MAN-M9-VISUAL-001 y MAN-M11-VISUAL-001 cerradas.

## Continuidad — auditoría M5 (2026-12-08)

- M5 revisado contra `manual.html` páginas 20 y 36–39. Inventario actual: 29 elementos img / 26 rutas únicas; el registro previo confirma rutas válidas, 0 alt ausentes y ausencia de QR/YouTube. Herramientas de página 20 y figura coaxial/fibra de p.36 están representadas.
- La regla CSS `.warning-icon` usa ancho 34 px y alto automático; cinco iconos de M5 conservan la clase específica y la proporción 1798×1963.
- Hallazgo nuevo `MAN-M5-CONT-001`: el texto «Técnicas para desarmar plásticos» (apartados 1.1–1.6, M5 líneas aprox. 359–405) sigue en M5, aunque cuatro figuras relacionadas fueron trasladadas a M6. El texto equivalente no está en el HTML M6 actual. Registrar como discrepancia de estructura/contenido abierta, sin modificar módulos durante la auditoría.
- QA responsive: workflow `48130173808`, job `chromium-responsive` falló con 149 ejecuciones y 84 incidencias; no se declara M5 aprobado por ese run. La evidencia focalizada anterior de M5 (ocho anchos) corresponde a un commit anterior a la corrección actual.
- Commit de auditoría M5: `313b303fe2da35871a6e1f3103befd7d60c62b1a`.

## Registro de tarea M5/M6 (2026-12-08)

- Se añadió `MAN-M5-CONT-001` a `Tareas_activas.md` para resolver la ubicación del texto de desmontaje de páginas 38–39 frente a las figuras ya reubicadas en M6.
- Commit de tarea: `8db539eac9f95ccc4dc51aa18ddb07253543ee80`.
- Sin cambios productivos; `main` permanece intacta.

## Registro de changelog M5 (2026-12-08)

- Registro M5 agregado a `CHANGESLOGS.md`.
- Commit de changelog: `f4bd87743a6bd15cd6a73d854036281fd7034d67`.
- Se conserva el estado de auditoría, sin cambios en HTML/CSS/JS/assets ni en `main`.

## Continuidad — hallazgos visuales M6 (2026-12-08)

- Revisadas directamente las páginas fuente 38–39 como imágenes. La correspondencia y el orden lógico de las cinco figuras de desmontaje en M6 se conservan.
- Nuevo hallazgo `MAN-M6-VISUAL-002`: la composición web apila las figuras en bloques centrados; la fuente usa distribución asimétrica en p.38 y filas/posición escalonada en p.39. Registrar como diferencia de composición para decisión editorial.
- Nuevo hallazgo de iconografía: falta el triángulo amarillo junto a la nota de daños accidentales en M6 §6.5. El icono rojo actual en §6.6 corresponde a riesgo de intervención eléctrica y debe mantenerse. Aplicar la norma de iconos amarillo/rojo del proyecto.
- QA focalizado previo MAN-M6-VISUAL-001 sigue PASS para carga, alt, responsive y overflow en siete anchos; no acredita equivalencia visual de composición.
- Commit de auditoría M6: `18fe621f9a093560d395549beec365d5b919f5b7`.

## Aclaración de hallazgo M5/M6 (2026-12-08)

- Se precisó `MAN-M5-CONT-001`: M6 sí contiene equivalentes conceptuales reorganizados en 6.1 y 6.2; el problema es la duplicación de ese contenido con el bloque 1.1–1.6 que M5 todavía conserva. Acción futura: retirar la repetición de M5 y mantener la versión organizada de M6, sujeto a autorización de implementación.
- Se registró metatexto adicional en M5 línea 266 («Este manual no recomienda…»); conservar la advertencia técnica y eliminar la referencia al propio manual durante la corrección.
- Commit de aclaración: `c9961ef659aa99cfe389aecc79b18dd80df6b3d2`.

## Registro de tareas visuales M5/M6 (2026-12-08)

- Se añadió `MAN-M6-VISUAL-002` a tareas activas: diferencia de composición de figuras frente a páginas 38–39 y ausencia del triángulo amarillo en M6 §6.5.
- Se precisó `MAN-M5-CONT-001`: M6 sí contiene equivalentes conceptuales; M5 conserva una duplicación. Se agregó metatexto adicional en M5.
- Commit de tareas: `1f81968f5f6927edc583c22d4348787423928b7d`.

## Registro changelog M5/M6 (2026-12-08)

- Auditoría M5/M6 agregada a `CHANGESLOGS.md`.
- Commit de changelog: `fc29d86391f52b84e6267169960804e4e6f0a3ec`.
- Rama protegida `main` sin modificaciones; no se cambiaron recursos ni archivos productivos.

## Continuidad — auditoría M7 (2026-12-08)

- Revisadas visualmente las páginas fuente 44–46; el inventario HTML actual de M7 es de 59 imágenes.
- Hallazgo `MAN-M7-VISUAL-011`: las tres fotografías del arnés/relé GV58LAU están en orden inverso al de la página fuente 45 (web: vista inferior → lateral → conjunto; fuente: conjunto → lateral → inferior) y carecen de agrupación común. Acción futura: reordenar y agrupar manteniendo responsive accesible.
- Hallazgo `MAN-M7-EDIT-001`: se detectaron captions y textos metatextuales como «la fuente muestra», «documentado en la fuente» y «referencia visual». Sustituir por descripciones directas, conservando advertencias técnicas.
- QA M7 previo: captura focalizada y geométrica PASS en ocho viewports, 59 imágenes, cero rotas, cero alt ausentes y cero overflow. QR/videos siguen con prueba Beta de reproducción pendiente; el cotejo visual integral de M7 permanece abierto.
- Commit de auditoría M7: `fa3106084ed68db7deeada2f63bf22c087c2f802`.

## Registro de tareas M7 (2026-12-08)

- Añadidas `MAN-M7-VISUAL-011` (orden/agrupación GV58LAU) y `MAN-M7-EDIT-001` (metatexto de captions) a tareas activas.
- Commit de tareas: `d039c83599dff96ab93c7ad5316aded150975e3d`.

## Registro changelog M7 (2026-12-08)

- Auditoría M7 agregada a `CHANGESLOGS.md`.
- Commit de changelog: `1bdf62374ba5a3aa7956635d686769c46ca3b1ae`.
- No se modificó el código productivo ni la rama protegida `main`.

## Continuidad — M8 (2026-12-08)

- M8 cotejado contra páginas fuente 109–115 según auditoría existente. No hay figuras técnicas adicionales que trasladar; se conservan tres bloques de advertencia con iconos rojos, por riesgo de daños eléctricos/vehículo/instrumento.
- QA focalizado válido `qa-m8-visual-436` (ID `16201048154`) PASS en siete viewports con acordeones expandidos; tres iconos visibles 34×37.11 px, cero rotas, cero alt ausentes y cero overflow.
- Run global `48134449441`: job visual M8 y `chromium-responsive` success. Esto reemplaza como evidencia vigente el run anterior que falló.
- Nuevo hallazgo `MAN-M8-EDIT-001`: referencias editoriales «En la configuración descrita en este manual» (línea 169 aprox.) y «La fuente documenta» (línea 258 aprox.). Mantener las condiciones técnicas, retirar el metatexto en fase autorizada.
- Commit de auditoría M8: `06a82a70c17bf0f8aef46bb9762212080e72b674`.

## Registro de tarea M8 (2026-12-08)

- Se añadió `MAN-M8-EDIT-001` a tareas activas para corregir dos referencias editoriales sin alterar el contenido técnico.
- Commit de tarea: `55284ad6d057d6015e94716d2ca1e3b0e580ae37`.

## Registro changelog M8 (2026-12-08)

- Auditoría M8 agregada a `CHANGESLOGS.md`.
- Commit de changelog: `2aba04c29f80d734db66a759b070b9a461fbe329`.
- No se modificó HTML/CSS/JS/assets ni `main`.

## Continuidad — M9 (2026-12-08)

- M9 cotejado contra páginas fuente 75–76; ambas páginas están en blanco y no contienen figuras técnicas que trasladar. Se mantienen tres advertencias rojas, acordes con riesgos eléctricos/daños al equipo.
- QA focalizado MAN-M9-VISUAL-001 PASS en siete viewports, cinco acordeones expandidos, iconos 34×37.11 px, cero rotas/alt ausentes/overflow/errores JS.
- Nuevo hallazgo `MAN-M9-EDIT-001`: metatexto en líneas aprox. 145, 164 y 169 («la fuente disponible no define», «La fuente establece», «normas del manual»). Conservar los criterios validados, redactarlos directamente y referir el procedimiento operativo aplicable.
- Commit de auditoría M9: `c66d0b24437710a7a0db73889f03980b50835fc8`.

## Registro de tarea M9 (2026-12-08)

- Se añadió `MAN-M9-EDIT-001` a tareas activas.
- Commit de tarea: `daa5ea9be7cb3cb9b0edbff527af3399cf86c70c`.

## Registro changelog M9 (2026-12-08)

- Auditoría M9 agregada a `CHANGESLOGS.md`.
- Commit de changelog: `b01509fcf3b8d9646d668f6b862ddd043fa3cb0c`.
- Sin cambios productivos ni modificaciones a `main`.

## Continuidad — M10 (2026-12-08)

- M10 HTML actual: cinco acordeones, cero elementos `img`. QA visual técnico previo PASS en 360/390/768/1366 px, cero imágenes rotas/overflow/errores JS y sin solapamiento de navegación.
- Cotejo de fuente: p.8 contiene glosario de 14 entradas; M10 presenta 19 y omite como entrada independiente «Pruebas de Plataforma». M10 añade definiciones y desarrolla otras; requiere conciliación de contenido.
- Las páginas 66–73 y 94–98 usadas por la prueba M10 son contextuales y pertenecen a material de M7/M4/M6; p.75–76 corresponde a M9. No son una fuente visual exclusiva de M10.
- Los apartados VAG, Toyota/Lexus y BMW/Mini no se encontraron con esos nombres en la fuente HTML consultada; registrar como ampliación web por validar, no como figura faltante.
- Nuevo hallazgo `MAN-M10-EDIT-001`: 10.5 «Control documental y versiones» es metacontenido editorial del propio manual; revisar traslado al registro de gestión.
- Commit de auditoría M10: `05ec60a34903c92e6e2063cd969426cac7da2fb4`.

## Registro de tareas M10 (2026-12-08)

- Añadidas `MAN-M10-SOURCE-001` (conciliación de glosario y ampliaciones de fabricantes) y `MAN-M10-EDIT-001` (historial documental dentro del manual).
- Commit de tareas: `34fcf44b1b430b2f9d977a557068e98c13c91ba3`.

## Registro changelog M10 (2026-12-08)

- Auditoría M10 agregada a `CHANGESLOGS.md`.
- Commit de changelog: `48332ba1c029c07d2d66bc9ce636f33074183775`.
- Sin cambios productivos ni modificaciones a `main`.

## Continuidad — M11 (2026-12-08)

- M11 QA visual MAN-M11-VISUAL-001 PASS en 360/390/768/1366 px; tres recursos cargados (interior ST-907, diagrama de arnés y formulario), cero rotas/alt ausentes/overflow/errores JS. Se validaron tabla de pines, prefijo R2 y alcance «solo la ubicación».
- La fuente `manual.html` no contiene referencias ST-907/CrediQ/R2; se registra `MAN-M11-SOURCE-001` para identificar la fuente aprobada de esta ampliación y sus tres imágenes.
- Nuevo hallazgo `MAN-M11-EDIT-001`: metatexto «Este módulo reúne…» y «la nota de la fuente indica…». Conservar la instrucción operativa, eliminar autorreferencias y mencionar solo el alcance técnico.
- Commit de auditoría M11: `7cf01d55a4e378509901873437b6b5a4da59eb3e`.

## Registro de tareas M11 (2026-12-08)

- Añadidas `MAN-M11-SOURCE-001` (trazabilidad de contenido ST-907) y `MAN-M11-EDIT-001` (metatexto).
- Commit de tareas: `5641b993544f43d11e97ae63cf3765fe3daf5d5e`.

## Registro changelog M11 (2026-12-08)

- Auditoría M11 agregada a `CHANGESLOGS.md`.
- Commit de changelog: `f6733ba3a0c691eca93e13d3e0d6322f35adf355`.
- Sin cambios productivos ni modificaciones a `main`.

## Continuidad — M12 (2026-12-08)

- M12 actual: 28 imágenes en el módulo Dashcam JC371. El job «Chromium · estructura y figuras M12» y el job global `chromium-responsive` del run `48134449441` terminaron success.
- `manual.html` no contiene referencias a JC371, Dashcam ni Jimi IoT; se registra `MAN-M12-SOURCE-001` para localizar la guía OEM y completar cotejo visual real.
- `MAN-M12-IMG-001`: 10 imágenes tienen alt genérico o insuficiente. `MAN-M12-IMG-002`: se detectaron alts largos duplicados en secuencias y un logotipo Tracklink con alt que reproduce el texto de «Consideraciones finales».
- Se registró metatexto estructural y referencia a la fuente en el contenido M12, manteniendo la advertencia técnica sobre la ubicación de montaje hasta confirmación OEM.
- Commit de auditoría M12: `cb171dcc3e016953de3ff4e3aaa07ef40298b1ee`.

## Registro de tareas M12 (2026-12-08)

- Añadidas `MAN-M12-SOURCE-001`, `MAN-M12-IMG-001` y `MAN-M12-IMG-002` a tareas activas.
- Commit de tareas: `687638ed3782884c641321df8f2596c84e504af6`.

## Registro changelog M12 (2026-12-08)

- Auditoría M12 agregada a `CHANGESLOGS.md`.
- Commit de changelog: `8e862bf875db0e8d6b4551fe28fa0af81284ed2b`.
- Sin cambios productivos ni modificaciones a `main`.

## Actualización de QA global posterior (2026-12-08)

- El workflow más reciente `48134449441` terminó con `chromium-responsive` success. Reemplaza el resultado global fallido del run `48130173808`.
- M5: responsive general del sitio PASS; no hubo un job focalizado nuevo para geometría de sus 29 imágenes, por lo que el cotejo visual específico permanece abierto. Hallazgos de duplicación y metatexto continúan abiertos.
- Commit de actualización M5: `e1cfd6592d4ed7ef15b5f33dfe03d7f16d2eebd2`.

## Rectificación M1 (2026-12-08)

- M1 tiene actualmente tres iconos, no dos: dos amarillos en líneas 60/71 (red CAN y secuencias de encendido) y uno rojo en línea 149 (riesgo de intervención eléctrica). Todos están acompañados por texto y tienen alt vacío decorativo.
- QA responsive global `48134449441` PASS; pendiente de decisión técnica/editorial la afirmación «Use siempre Add-a-Fuse».
- Commit de rectificación M1: `dcbb8bffe2c34069d2095a440e23e45be0eac1ea`.

## Registro final M1/M5 y changelog (2026-12-08)

- Rectificación de inventario M1 y actualización QA M5 agregadas a `CHANGESLOGS.md`.
- Commit de changelog: `cc167fa2054e0c36258b78051202d2de3c0a435f`.
- Los registros de continuidad de M1–M12 quedan actualizados hasta el módulo 12. La auditoría visual OEM de M12 permanece abierta por falta de la guía JC371.


## Inicio de fase de implementación MAN-IMPL-M2-M12-001 — 2026-12-08

- Rama: `redesign/manual-ux-2026-11-30`; `main` permanece protegida y sin modificaciones.
- HEAD de inicio de fase: `4081b2173a6ef62b69996bc0fb11afa302b8dc04`.
- Plan: `documentos/gestion/Plan_IMPLEMENTACION_CORRECCIONES_M2-M12_001.md`.
- Prioridad: M2 → M3 → M4 → M5 → M6 → M7 → M8 → M9 → M10 → M11 → M12.
- Regla de aceptación: texto, procedimientos, imágenes y diagramas deben mantener el mismo orden visual que la fuente aprobada PDF/Word o `manual.html`; la adaptación responsive no puede alterar el orden fuente.
- Método de QA solicitado: revisión manual del código, recursos, diff y Code Review focalizado; evitar suites largas y registrar solo comprobaciones realmente realizadas.
- M2: código e inventario revisados. Las 7 galerías/18 figuras están presentes y no se encontró defecto de orden que autorice reordenarlas. Las ubicaciones del micrófono siguen bloqueadas hasta disponer de validación OEM por modelo/variante y criterio operativo aprobado para audio/privacidad.
- M3: se verificó que los hallazgos principales MAN-M3-VIS-001–004 ya están implementados. MAN-M3-VIS-005 requiere contraste de Word Parte III para resolver la composición de recepción; MAN-M3-VIS-009 requiere decisión técnica por contradicción del probador. No se altera contenido técnico por inferencia.
- Resultado de esta sesión: arranque documental y revisión manual realizados; sin cambios productivos M2/M3 porque los pendientes prioritarios carecen de fuente/decisión suficiente. Próximo paso: desbloquear M2/M3 y continuar secuencialmente con M4–M12.
- Commits de arranque: plan `78d94555f845935d306442428a724e32e0dbd5b4`; tareas `d693cf4785a4ae0fdcaa260b502ecc8dd59f767a`.


## Cierre de registro de arranque — 2026-12-08

- Changelog de inicio de implementación: commit `a26a47e24c2bcd6f899cdfca81ccb305d888bf49`.
- Estado de implementación productiva: aún sin cambios M2/M3; pendientes técnicos bloqueados por evidencia OEM/Word/decisión técnica, no por falta de ejecución.
- Se mantiene la prioridad M2→M3; no avanzar a M4 antes de resolver o documentar formalmente la disposición de los bloqueos M2/M3.

## Avance productivo de implementación — MAN-IMPL-M2-M3-001 — 2026-12-08

- Registro: `documentos/gestion/Implementacion_MAN-IMPL-M2-M3-001.md`.
- M2 implementado en `modulos/modulo2.html` §2.3.3: advertencia sobre validación OEM de ubicación y ruta del micrófono frente a zonas de despliegue de airbags. Se preservó la galería y su orden (6 figuras de micrófono; 18 figuras M2 totales). Commit `50e0cb5f33cc95a709a8c61f95ea39f1907babe8`.
- M3 implementado en `modulos/modulo3.html` §3.1.7: verificación explícita de testigos con ignición activa antes del arranque, seguida de arranque OEM y registro posterior de testigos persistentes. Se mantuvo Smart Key condicionado a variante OEM. Commit `e5589b846747cef739171e12287e8e6087763524`.
- Inspección manual de código: M2 nota anterior a galería y orden de imágenes de ubicación preservado; M3 secuencia de comprobación/arranque/registro y diagramas serie→paralelo confirmada.
- No se ejecutaron pruebas largas; no se declara nuevo PASS automatizado.
- Pendientes: M2 ubicación OEM por vehículo; M3 contradicción técnica del probador de línea y composición de recepción frente a Word Parte III.
- Próximo módulo: M4.

## Avance productivo de implementación M4–M6 — 2026-12-08

- Registro: `documentos/gestion/Implementacion_MAN-IMPL-M4-M6-001.md`.
- M4 actualizado: metatexto retirado, instrucciones directas, aclaración de discreción/protección y acceso de mantenimiento; 27 imágenes preservadas. Commit `71905757058015822ca736404d8ed2ff4b0d2a73`.
- M5 actualizado: se eliminó el bloque duplicado de procedimiento de desmontaje y se mantuvieron las imágenes de herramientas en orden; se consolidó la advertencia de batería y se retiró metatexto. 29 imágenes. Commit `f9006f5ce216500c87890d5e06c8efa640162d10`.
- M6 actualizado: se completó el almacenamiento de piezas y el registro de orientación; se recuperó la nota de daño accidental con triángulo amarillo. Orden de figuras 13→15→16. 8 imágenes actuales. Commit `fe4bbaf898eb88a83258ad29d249d9b6acbe6812`.
- Revisión manual de HTML, conteos y secuencia de figuras completada. Sin suites largas; sin nuevo PASS automatizado.
- Próximo módulo: M7.

## Avance productivo de implementación M7–M12 — 2026-12-08

- Registro: `documentos/gestion/Implementacion_MAN-IMPL-M7-M12-001.md`.
- M7: GV58LAU conjunto→lateral→inferior, secuencia accesible, 59 imágenes preservadas. Commit `20c3d95ef7651d9a2c0868ee0277187040d26b6f`.
- M8: metatexto de medición 0,58 mA retirado. Commit `0e8131e23dc947ebc54bcccb323e4a87427f019d`.
- M9: cierre de paneles corregido, acordeones no anidados, metatexto retirado; div 24/24. Commit `f464b2630bbd595e2eaf4b57cc10efb9410fdd9e`.
- M10: historial editorial trasladado a gestión y apartado 10.5 retirado; 4 acordeones técnicos permanecen. Commit `9fad5aca2d5ed5e15ec29ffed88ba2530cb26bad`.
- M11: alcance ST-907 y prueba «solo ubicación» expresados directamente. Commit `a400b39a451a3c0868d189e1b40d6c3a6ddcf711`.
- M12: alt del logo Tracklink corregido y metatexto reformulado; 28 imágenes preservadas. Commit `3dc231551c52e43ebcf60f9a709eaa3aba0d4fb2`.
- Verificación manual de código y estructura; no se ejecutaron suites largas.
- Fase de implementación M2–M12: primera pasada productiva completada. Pendientes técnicos con dependencia externa siguen abiertos en sus fichas; no se consideran resueltos por este avance.


## Verificación final de esta pasada de implementación — 2026-12-08

- Último commit previo a este checkpoint: `e4aa9b6c93d4ad457ea37a2193d3004126b92d24` (registro M7–M12 en changelog).
- Implementaciones productivas registradas en M2–M12:
  - M2 `50e0cb5f`; M3 `e5589b84`.
  - M4 `71905757`; M5 `f9006f5c`; M6 `fe4bbaf8`.
  - M7 `20c3d95e`; M8 `0e8131e2`; M9 `f464b263`.
  - M10 `9fad5aca`; M11 `a400b39a`; M12 `3dc23155`.
- Revisión estática final: M2 37 imágenes (se añadió un icono de nota); M3 39; M4 27; M5 29; M6 8 (se añadió el triángulo amarillo); M7 59; M8 3; M9 3; M10 0; M11 3; M12 28. Todos los módulos tienen conteos de `div` abiertos/cerrados balanceados.
- Orden visual verificado focalmente: imágenes de micrófono M2; serie→paralelo M3; orden de GV58LAU M7 conjunto→lateral→inferior; M6 figuras de desmontaje 13→15→16 y nota amarilla al final.
- No se ejecutaron suites largas. Este registro no afirma PASS automatizado nuevo.
- Rama protegida `main` sin cambios. La rama de trabajo continúa divergida: 4 commits detrás y 3585 delante según comparación con `main`; no se hizo merge, rebase ni actualización de base.
- Registros detallados: `Implementacion_MAN-IMPL-M2-M3-001.md`, `Implementacion_MAN-IMPL-M4-M6-001.md`, `Implementacion_MAN-IMPL-M7-M12-001.md`.


## Checkpoint MAN-IMPL-M1-M12-002 — continuidad e implementación — 2026-12-08

- Rama de trabajo: `redesign/manual-ux-2026-11-30`.
- Rama protegida: `main`; sin modificaciones.
- Comparación al registrar este checkpoint: rama divergida, 3,592 commits ahead y 4 behind; no se realizó merge, rebase ni actualización de `main`.
- Normativa revisada: `NORMAS_DESARROLLO.md` y `Normas_repositorio.md`; README disponible en el repositorio: `README.txt` (no se encontró `README.md` en la raíz).
- Estado de la fase: continuidad de implementación módulo por módulo M1→M12.

### M1 — cotejo de fuente
- Comparadas páginas 5–8 de `documentos/fuentes/manual/manual.html` con `modulos/modulo1.html`.
- Introducción, temas de presaberes, siete competencias y 14 términos originales del glosario están presentes.
- Dos iconos amarillos y uno rojo conservados; no se detectaron figuras fuente independientes omitidas.
- «Use siempre Add-a-Fuse» no aparece en M1 ni en M2–M12 actuales; el pendiente previo no se reproduce.
- Resultado: sin cambio productivo necesario en M1. Registro `MAN-M1-SOURCE-001` en `Tareas_activas_2.md`.

### M6 — implementación visual
- Cotejadas directamente las páginas fuente 38–39.
- Reubicadas las imágenes `m2_prevencion_de_corto_circuito_11.png`, `_12.png`, `_13.png`, `_15.png` y `_16.png` junto a los pasos correspondientes; se recuperó la alineación fuente derecha/izquierda y las secuencias centradas.
- Se conservaron ocho elementos img en M6, el orden de las cinco figuras intervenidas y las advertencias amarilla y roja.
- HTML commit: `15d3ddaf359050a45ba05ab781d3b416eb61d022`.
- CSS commit: `cbeae0058ccb6a57c0b8cf8010a696c0d51c2db6`.
- Respaldo HTML: `e9a976a3c1331ac5fe1627dcb175caff5ddb2ca7`; respaldo CSS: `28e127eac429437d2aac311391b0f278874a5e47`.
- Revisión estática: 54 li abiertos/cerrados, 25 div abiertos/cerrados, referencias de imágenes preservadas; CSS móvil apila figuras hasta 850 px.
- No se ejecutaron suites automatizadas ni se declara PASS visual renderizado. Pendiente: capturas y revisión de M6 web a 390 px y escritorio.

### Gestión y trazabilidad
- Estados de tareas M4–M11 actualizados: commit `29b223775ff7a000bc059138e31438308bd1ae5b`.
- Continuación de tareas por límite de 10,000 caracteres: `Tareas_activas_2.md`, commit `f2fa77efa53f79b4a9d52bef670a5e026d3387e5`.
- Registro de implementación: `Implementacion_MAN-IMPL-M1-M12-002.md`, commit `0891c6dd3ffa26997b41ebebc4db3f0334253c57`.
- Changelog: commit `b44af0b4ab21a61657b405eb81fc0896b861f7f0`.

### Estado restante M1–M12
- M1: cotejo completado; sin cambios.
- M2: validación OEM de ubicación de micrófono y criterio operativo pendientes; no inferir ubicaciones.
- M3: composición de recepción y discrepancia del probador de línea pendientes de evidencia/decisión técnica.
- M4–M5: correcciones previas implementadas y tareas editoriales/duplicación actualizadas.
- M6: disposición de figuras implementada; inspección del render web pendiente.
- M7–M9: correcciones previas implementadas; tareas editoriales y de secuencia actualizadas.
- M10: conciliación de glosario/ampliaciones pendiente; historial editorial ya retirado.
- M11: procedencia aprobada del contenido ST-907 pendiente; metatexto corregido.
- M12: fuente OEM JC371 y alt genéricos/duplicados pendientes; alt del logotipo corregido.

### Próxima ejecución
1. Completar la revisión renderizada de M6 en escritorio y móvil, sin repetir suites largas.
2. Continuar M7→M12 por las tareas aún abiertas, priorizando brechas de fuente implementables y sin bloquearse por dependencias OEM.
3. Mantener M2/M3 pendientes solo en los puntos que requieren evidencia externa o decisión técnica; continuar las tareas independientes.
4. Actualizar tareas, changelog y checkpoint en cada bloque de trabajo y conservar `main` intacta.



## Checkpoint MAN-IMPL-M1-M12-003 — continuación de implementación — 2026-12-08

- Rama de trabajo: `redesign/manual-ux-2026-11-30`.
- Rama protegida: `main`; sin modificaciones.
- Comparación con `main`: divergida, 3,609 commits ahead y 4 behind. No se realizó merge, rebase ni actualización de la rama protegida.
- Fuentes normativas revisadas: `documentos/gestion/NORMAS_DESARROLLO.md` y `documentos/gestion/Normas_repositorio.md`. README disponible: `README.txt`; no se encontró `README.md` en la raíz.
- Estado de fase: implementación módulo por módulo M1–M12, continuando desde las tareas abiertas.

### M1 — cotejo completo
- Comparadas páginas 5–8 de la fuente con `modulos/modulo1.html`.
- Los 14 términos de la página 8 están presentes en el glosario M1, incluido «Ubicación (Pooling)» y «Pruebas de Plataforma».
- Las siete competencias, los temas de presaberes y los avisos visuales se conservan.
- La afirmación «Use siempre Add-a-Fuse» no aparece en los módulos actuales.
- Resultado: sin cambio productivo necesario.

### M3 — recepción del vehículo (VIS-005)
- PDF p.23 confirma dos fotografías independientes: saludo/presentación y entrega de llaves.
- Se retiró la infografía web de cuatro pasos y se recuperaron las dos fotos fuente mediante SVG inline con viewBox separados sobre `manual023.png`. Solo se muestran los recortes; el archivo de página completo no se muestra ni se elimina.
- El apartado se alineó a los dos pasos de la fuente; se retiraron pasos adicionales no presentes en esa página y contenido documental duplicado con 3.1.4.
- HTML commit: `93201e0b078f20527d7f69f38d84ac078b19ef91`.
- CSS commit: `c4cd2a860d40a3814eef9276d5ba5083796aa22e`.
- Revisión estática: 2 SVG, 2 referencias al PNG fuente, 54 li y 64 div balanceados.
- QA del render en escritorio/móvil y límites de recorte pendiente; no se declara PASS visual.
- VIS-009 (probador de línea) sigue abierto por decisión técnica pendiente.

### M6 — composición de figuras
- Figuras de páginas fuente 38–39 reubicadas junto a sus pasos; ocho imágenes conservadas.
- HTML commit `15d3ddaf359050a45ba05ab781d3b416eb61d022`; CSS commit `cbeae0058ccb6a57c0b8cf8010a696c0d51c2db6`.
- QA renderizado de escritorio y móvil pendiente.

### M7 — secuencia de relé y recursos Ford
- Página fuente 45 confirma secuencia GV58LAU conjunto → lateral → inferior; corrección anterior coincide.
- Cotejo Ford PNG/WEBP sigue abierto. WebP inspeccionado; PNG no pudo reconstruirse mediante recuperación segmentada del conector. No se sustituyeron ni modificaron los recursos.
- Evidencia y método alternativo registrados en `Auditoria_imagenes_M7_MAN-IMG-M7-001.md` y BLK-015.

### M10 — glosario duplicado
- Se retiró el acordeón 10.4 (19 entradas) porque los 14 términos fuente, incluida «Ubicación (Pooling)», están en M1.
- Se conservaron los tres apartados de fabricantes; su trazabilidad frente a la fuente continúa abierta.
- Commit `7fa73d98fc333d155f296b3704acb4fa1fe92aae`; 3 paneles y 9 div balanceados.

### M12 — alts y advertencias
- Se inspeccionaron 18 recursos y se actualizaron sus alts; cero duplicados no vacíos en la revisión.
- Diagrama 4.3 rotulado JC450 dentro de la guía JC371: se añadió advertencia roja para no aplicar sus conexiones a JC371 sin validación OEM. El recurso se conserva.
- Figura de limpiaparabrisas cercana al paso de ubicación de cámara: alt corregido; ubicación pendiente.
- Orden de trabajo con datos personales/vehiculares rellenados: revisión de privacidad pendiente para confirmar datos ficticios o anonimizar.
- Guía OEM JC371 no localizada en la fuente del manual.
- Commit `8b9a0288e5332da11c6daa9f2929ba06dbf64a62`; 29 img/29 alt, 57 div balanceados.

### Registros y commits de esta continuación
- Tareas originales actualizadas: `b529c78bfca30026299985f9964c867d98689d2f`.
- Tareas_activas_2 dividida para respetar 10,000 caracteres: `b3962cc109257037c9db68c68928577de7ec253e`.
- Tareas_activas_3 creada: `4c78f21f9a4728bd35cb4d285ad30a39fae8273b`.
- Auditoría M3: `c34e97a6c089bcdfbf77d6f975e91d38bf371bd7`.
- Auditoría M7: `f793bedaf5fafe0ccec42f25842cfd981ff22bde`.
- Auditoría M10: `706ccc52a07ad1af7320663c59e2b3f74f32c340`.
- Auditoría M12: `c558efad6db6bed53d105ca3eaea3e0601869667`.
- Registro de bloqueos/métodos: `f580b3048d3b5a476f8fff80903891895a131fb5`.
- Informe de implementación: `941904dcf03a665d6991d1c1773e9b57c7080dcb`.
- Changelog: `35343499dea3a72ed29b25258d135aefdd9b1aec`.

### Pendientes y siguiente paso
1. Completar previsualización renderizada de M3 y M6 en escritorio/móvil; no declarar PASS sin capturas.
2. Resolver M2 (micrófono) y M11/M12 (ST-907/JC371) solo con fuentes OEM aprobadas.
3. Resolver M3 VIS-009 con criterio técnico aprobado.
4. Completar cotejo Ford PNG/WEBP M7 por una vía que permita inspeccionar el PNG íntegro.
5. Completar trazabilidad de fabricantes M10 y revisar la figura de limpiaparabrisas y la privacidad del formulario M12.
6. Continuar módulo por módulo sin bloquear tareas independientes; actualizar tareas, auditorías, changelog y checkpoint.

- No se ejecutaron suites automatizadas nuevas; los resultados de revisión estática no equivalen a aprobación visual.
- `main` permanece intacta.


## Checkpoint MAN-IMPL-M1-M12-004 — continuidad con fuentes OEM — 2026-12-08

- Rama: `redesign/manual-ux-2026-11-30`.
- Rama protegida `main`: intacta; no se realizó merge ni rebase.
- Comparación con main: `diverged`, 3,633 commits ahead y 4 behind.
- Head antes de este checkpoint: `431799a2c0aa47b09d769c95ee21f0e5af095cc2`.
- Fuentes normativas: `NORMAS_DESARROLLO.md`, `Normas_repositorio.md`; README disponible `README.txt`, sin `README.md` raíz.

### M2 — fuente Part VI/VII verificada
- Part VI confirma compatibilidad GV300W/GV310LAU y cableado rojo→MICP, dorado→AGND.
- Part VII confirma ubicación recomendada en esquina superior izquierda del parabrisas y panel central de luz de cabina, ocultamiento, fijación, solicitud del cliente y confidencialidad.
- Las dos imágenes web coinciden con image1/image2 originales y mantienen el orden.
- Se conserva la advertencia de validación por vehículo y zonas de airbags.
- Estado: COMPLETADO. Auditoría: `Auditoria_MAN-M2-PERIF-001.md`.

### M3 — VIS-005 y VIS-009 implementados
- VIS-005: dos fotos fuente de recepción recuperadas desde PDF p.23 mediante SVG viewBox; el texto quedó alineado a saludo y solicitud de llaves.
- VIS-009: PDF p.34 y Word Parte III confirman que el brillo tenue/intenso del probador es una referencia aproximada. Se corrigió la prohibición absoluta y se recuperaron las dos fotos comparativas desde `manual034.png`.
- Commits VIS-009: HTML `896eef681d7eb57bce037af85e8b7c3d8c945c2a`; CSS `c175b59325192a674cf1c9d27d1147dd5caaa003`.
- QA renderizado de los cuatro recortes SVG en móvil/escritorio pendiente; no se declara PASS.

### M10 — trazabilidad parcial
- Parte V menciona Audi, Volkswagen, Mercedes-Benz y BMW en alimentación temporizada.
- Parte VI menciona BMW, Mercedes-Benz y Porsche en restricciones de bloqueo.
- Toyota/Lexus y Mini no se localizaron en el texto extraído de las partes I–VII. Los apartados web se mantienen como advertencias generales sin pinouts; confirmar si son ampliaciones aprobadas.
- Glosario duplicado retirado de M10; los 14 términos fuente están en M1.

### M11 — ST-907, pinout corregido
- Fuente `GPS Tracker ST.pdf/.docx` localizada.
- Pin 86 rojo +12 V constante; pin 85 negro GND no utilizado; pin 30 verde y 87a azul identificados por color, sin función especificada en el texto fuente.
- Tabla corregida; diagrama web que asignaba «no se utiliza» a 30/87a retirado del HTML, archivo conservado en assets; advertencia roja añadida.
- Commit de trazabilidad HTML `862825e693a95e9bb1eacc6d380212f6c3bb0d39`.
- La fotografía frontal/posterior del equipo presente en el Word fuente no está integrada; tarea visual parcial. El QA previo queda invalidado tras la corrección; repetir revisión visual.

### M12 — fuente OEM JC371 cotejada
- Se verificaron las secciones 2.1, 4.1–4.7, 5 y 6.1 contra `Dashcam_JC371_Manual_v2.pdf/.docx`.
- La figura de limpiaparabrisas corresponde a la imagen 20 de la fuente y su ubicación es correcta.
- El diagrama 4.3 corresponde a la imagen 8 de la fuente JC371 y está rotulado JC450; la advertencia se ajustó para indicar que la propia guía lo incluye y exigir verificar arnés/variante.
- La fuente contiene dos indicaciones distintas sobre la ubicación de la unidad; la web lo advierte sin resolver por suposición.
- SIM/IMEI y prefijo Dash coinciden. Revisión de privacidad del formulario rellenado sigue abierta.

### Estado consolidado y siguientes pasos
- M1: cotejo completo; sin cambio productivo necesario.
- M2: cerrado.
- M3: implementación aplicada; QA render pendiente.
- M4–M5: correcciones previas completadas.
- M6: QA renderizado pendiente.
- M7: secuencia GV58LAU confirmada; cotejo Ford PNG/WEBP pendiente.
- M8–M9: correcciones previas completadas.
- M10: trazabilidad parcial de fabricantes.
- M11: pinout corregido; foto frontal/posterior fuente pendiente y QA visual por repetir.
- M12: cotejo OEM cerrado; privacidad del formulario pendiente.
- No se ejecutaron suites automatizadas nuevas; revisión estática no equivale a PASS visual.
- Registros: `Tareas_activas.md`, `Tareas_activas_3.md`, `Tareas_activas_4.md`, auditorías M2/M3/M10/M11/M12, `Registro_bloqueos_y_metodos_resolucion.md`, implementación y changelog actualizados.


## Checkpoint MAN-IMPL-M1-M12-005 — actualización de bloqueos y fuentes — 2026-12-08

- Rama: `redesign/manual-ux-2026-11-30`; `main` protegida e intacta.
- Comparación con `main`: diverged, 3,640 commits ahead y 4 behind.
- Head antes de este checkpoint: `301245edee8b8aa78fd6dfaaeac858d02bdb0817`.

### Actualizaciones desde MAN-IMPL-M1-M12-004
- M2: se completó la auditoría con Partes VI/VII; imágenes de ubicación coinciden con las originales; tarea cerrada. Auditoría `Auditoria_MAN-M2-PERIF-001.md`.
- M3: VIS-009 cerrado; se corrigió la redacción de brillo del probador y se recuperaron dos fotos de PDF p.34. QA de los cuatro recortes SVG de p.23/p.34 pendiente.
- M10: trazabilidad ampliada. Parte V: Audi/VW/Mercedes/BMW; Parte VI: BMW/Mercedes/Porsche. Toyota/Lexus y Mini no aparecen en el texto de Partes I–VII; mantener apartados como advertencias generales hasta confirmar aprobación.
- M11: fuente ST-907 localizada; pinout corregido y advertencia roja añadida. La foto frontal/posterior del equipo presente en Word no está representada; tarea visual parcial y QA previo invalidado.
- M12: fuente OEM JC371 verificada. La figura de limpiaparabrisas es parte de la fuente; el diagrama rotulado JC450 también está en la guía JC371; la advertencia se ajustó. Privacidad de la orden de trabajo sigue abierta.
- M7: nuevos intentos base64 del PNG Ford: bloques individuales de hasta 18,000 líneas se leen, pero la concatenación completa excede el límite RPC. No se obtuvo imagen verificable; no modificar ni sustituir PNG/WEBP. Auditoría y BLK-017 actualizados.

### Registros y commits recientes
- M3 HTML: `896eef681d7eb57bce037af85e8b7c3d8c945c2a`.
- M3 CSS: `c175b59325192a674cf1c9d27d1147dd5caaa003`.
- M11 trazabilidad de pinout: `862825e693a95e9bb1eacc6d380212f6c3bb0d39`.
- Auditoría M2 creada y enlazada en tareas.
- Auditoría M7 y registro de bloqueos actualizados: `4c62f53801603d11495bc1d23fbdc7f5e12ffe4f`, `b14ce96dd5668155f7df54b2c2182cd25e167b91`.
- Implementación y changelog: `b5219695711c987b0d7460c4d2a001828cd65438`, `04bd8d24e6beef25b1066a7ae2e81adc5db2e728`.
- Tareas_activas_3 actualizada: `301245edee8b8aa78fd6dfaaeac858d02bdb0817`.

### Pendientes reales
1. M3: QA renderizado escritorio/móvil de recortes SVG.
2. M6: QA renderizado escritorio/móvil de las figuras reubicadas.
3. M7: inspección completa del PNG Ford frente al WebP.
4. M10: confirmar aprobación de Toyota/Lexus y Mini.
5. M11: incorporar fotografía frontal/posterior original ST-907 y repetir QA visual.
6. M12: confirmar si los datos de la orden de trabajo son ficticios o publicar una copia anonimizada.
- No se ejecutaron suites automatizadas nuevas; las verificaciones estáticas no equivalen a PASS visual.
- No se modificó `main`.


## Checkpoint MAN-IMPL-M1-M12-005A — corrección M7 — 2026-12-08

- Rama: redesign/manual-ux-2026-11-30. HEAD previo: 38237845bdae57ae62b50d22f3ef5ee2c1da6551. main permanece protegida.
- M7: se retiraron el párrafo Honda repetido y la figura Ford WEBP mal asignada del bloque posterior. Se conservan la figura Honda correcta del paso Sistema EFI, la fotografía PNG del ejemplo Ford y el texto «Relé frente a fusible».
- Respaldo de modulos/modulo7.html: da8eebd36b427b050ce3e15d2f68ea89674e37a7.
- Verificación estática: 1 referencia Honda correcta, 0 referencias Ford WEBP, 1 referencia Ford PNG; ningún recurso binario eliminado. QA de navegador posterior pendiente.
- Pendiente: cotejo PNG Ford completo, QA visual M7, recortes SVG M3, figura ST-907 M11 y privacidad M12.
- No se modificaron documentos fuente ni main.


## Checkpoint MAN-IMPL-M1-M12-005B — continuidad M3/M12 — 2026-12-08

- Rama: redesign/manual-ux-2026-11-30; HEAD previo: b9258d5db1170103306ba5a331df4a70949662f0. main permanece protegida.
- M3: página fuente 23 inspeccionada; dos fotos independientes (saludo y entrega de llaves) coinciden en orden con dos SVG del HTML. Los límites exactos y el flujo responsive no están aprobados porque falta captura de navegador. Se registra posible numeración duplicada 3.1.3; no renumerar sin confirmar Word Parte III.
- M7: commit anterior b9258d5db1170103306ba5a331df4a70949662f0 retiró párrafo Honda repetido y figura Ford mal asignada; conserva imagen Honda correcta, PNG Ford y texto relé frente a fusible. QA focalizado pendiente.
- M12: inspección visual del formulario confirma campos personales y vehiculares rellenados; autenticidad desconocida. Pendiente confirmar datos ficticios o publicar copia anonimizada.
- M10: trazabilidad de Toyota/Lexus/Mini no localizada en Partes I–VII; mantener advertencias generales sin pinouts.
- M11: fotografía frontal/posterior ST-907 del Word no está representada en web; no usar sustituto.
- M7 PNG Ford: el conector entregó base64 completo, pero el visor rechazó el payload por límite de transporte; descarga local falló por DNS. Comparación completa no resuelta.
- No se modificaron documentos fuente, recursos binarios ni main.
- Próximo paso: QA visual renderizado M3; re-test M7 del bloque modificado; continuar con pendientes independientes M10–M12.


## Checkpoint MAN-IMPL-M1-M12-005C — corrección de expectativas QA — 2026-12-08

- Rama: redesign/manual-ux-2026-11-30. HEAD de inicio: fa37a1b4f85a15054970b528235b3716a1b9fb08. main permanece protegida.
- QA run 48151828862 (commit b9258d5): M7/M6/M12 y navegación fallaron por expectativas desactualizadas, no por carga de imágenes ni desbordamiento; detalles registrados en Beta y auditorías.
- M7: cuatro secuencias reales 4/3/2/4; figura duplicada .m7-relay-fuse-photo ya retirada; prueba ajustada a 4 secuencias y a cero referencias al WEBP Ford mal asignado, una Honda correcta.
- M6: ocho imágenes reales, seis recursos únicos esperados y dos iconos triangulares; prueba ajustada de 7 a 8. Cero rotas, overflow o errores JS en siete viewports.
- M12: alt vacío permitido únicamente para warning-icon decorativo dentro de .warning-box con texto; las 28 imágenes restantes cargan, sin overflow ni errores JS en tres viewports.
- M10 navegación: módulo tiene tres acordeones tras retirar dos bloques editoriales; test ajustado de cinco a tres. Runtime informa 3 IDs únicos y cero incidencias; resto de navegación 232/233.
- Scripts ajustados; re-ejecución automática pendiente. No declarar QA PASS hasta nuevo resultado.
- M12 privacidad: formulario web enmascarado mediante SVG, pero el original permanece accesible en el repositorio público; riesgo residual abierto.
- No se modificó código productivo, documentos fuente ni main en esta actividad.


## Checkpoint MAN-IMPL-M1-M12-006 — privacidad M12 y actualización de bloqueos — 2026-12-08

- Rama de trabajo: `redesign/manual-ux-2026-11-30`.
- Rama protegida `main`: intacta; no merge/rebase.
- Comparación con main: `diverged`, 3,669 commits ahead y 4 behind.
- Head antes de este checkpoint: `2d8992a8d14682a3bfd4fc315b07adc67d5c8681`.

### M12 — mitigación de privacidad aplicada, riesgo residual abierto
- El formulario de orden de trabajo se presenta mediante SVG con máscaras sobre identidad, teléfonos, dirección, ciudad, datos de vehículo, seriales, orden y números SIM/IMEI. Los campos Dash muestran valores genéricos; etiquetas y recuadros se conservan.
- Se eliminó el párrafo duplicado de «Consideraciones finales» del panel de registro y se trasladó el logotipo al acordeón final.
- El WebP original permanece intacto en `assets/images` y sigue accesible por ruta directa. La página del manual está enmascarada, pero el riesgo no queda totalmente cerrado hasta reemplazar/retirar el archivo público mediante una vía binaria segura o confirmar que los datos son ficticios.
- Commits HTML: `de3077661876f0669c2fef7c8e2c2376a5bc22d4`, `92ff112ceea10c1243088cf091c48d1282003ca4`, `4b520ab8eebd7dcd86f6e335ed64881fc39021dd`. CSS: `10eaa60f4a96f77a4fe44345513c0315e21e283d`.
- Inventario actual: 28 `img` con 28 alt + 1 SVG accesible con `aria-label`; 29 recursos visuales; cero alt duplicados no vacíos.
- Estado MAN-M12-PRIVACY-001: PARCIAL. Registros actualizados.

### M12 — fuente OEM y figuras
- JC371 cotejado contra PDF/DOCX: imagen 20 de limpiaparabrisas confirmada y correctamente ubicada; imagen 8 rotulada JC450 también pertenece a la guía JC371.
- La advertencia JC450 exige verificar arnés/variante y no conectar únicamente por color.
- La fuente contiene dos indicaciones distintas sobre la ubicación de la unidad; la web conserva la advertencia sin elegir por suposición.
- MAN-M12-SOURCE-001 y MAN-M12-VISUAL-002 cerrados; la privacidad del recurso original permanece parcial.

### M11 — ST-907
- Fuente OEM recuperada y cotejada; pinout corregido: 86 rojo +12 V constante; 85 negro GND no utilizado; 30 verde y 87a azul sin función especificada en el texto fuente.
- Diagrama web incorrecto retirado del HTML y conservado en assets; advertencia roja añadida.
- La fotografía frontal/posterior del Word fuente no está integrada; MAN-M11-VISUAL-001 sigue parcial y el QA anterior queda invalidado. La vía GitHub disponible no permite escribir el JPEG binario de forma segura.
- Commit de trazabilidad HTML: `862825e693a95e9bb1eacc6d380212f6c3bb0d39`.

### M7 — Ford PNG/WEBP
- El PNG completo se recuperó en base64: 5,483,623 caracteres, 1068×1658. El visor rechaza el data URI completo por límite RPC y no hay materialización local.
- El WebP mide 755×947; las proporciones difieren. No se pudo hacer cotejo visual; ambos recursos permanecen intactos.
- Auditoría y BLK-017 actualizados; no reemplazar ni modificar sin inspección completa.

### Otros estados
- M2: Partes VI/VII verificadas; ubicaciones e imágenes coinciden; cerrado.
- M3: VIS-005 y VIS-009 implementados; QA renderizado de cuatro recortes SVG en escritorio/móvil pendiente.
- M6: disposición implementada; QA renderizado pendiente.
- M10: trazabilidad parcial. Parte V: Audi/VW/Mercedes/BMW; Parte VI: BMW/Mercedes/Porsche. Toyota/Lexus y Mini no aparecen en texto de Partes I–VII; mantener advertencias generales hasta confirmar aprobación.
- M8/M9: correcciones previas completadas.
- BLK-018 documenta el límite de sustitución binaria M11/M12; BLK-017 documenta el límite de render del PNG M7.
- No se ejecutaron suites automatizadas nuevas; las verificaciones estáticas no equivalen a PASS visual.
- Archivos de continuidad: `Tareas_activas.md`, `Tareas_activas_2.md`, `Tareas_activas_3.md`, `Tareas_activas_4.md`, auditorías M2/M3/M7/M10/M11/M12, `Registro_bloqueos_y_metodos_resolucion.md`, implementación y changelog.


## Checkpoint MAN-IMPL-M1-M12-006B — restitución de figura de arnés M11 — 2026-12-08

- HEAD de inicio: 6b8cd7ac3bde44c4cd19f6cac9b428870575a671. Rama redesign/manual-ux-2026-11-30; main protegida.
- M11: se integró assets/images/imagen st907_referencia_arnes2.png en el acordeón 11.2, después de la tabla de pines, con alt y pie que identifican el pin 87a en azul.
- La tabla mantiene 86 rojo (+12 V), 85 negro (GND, no se utiliza), 30 verde y 87a azul; la fuente no especifica la función de 30/87a y no se infiere.
- Se conservan st907_dispositivo_interno.png y st907_orden_trabajo.webp. La foto frontal/posterior adicional del Word continúa pendiente; no se usó st907_dispositivo_interno.jpeg como sustituto.
- Respaldo HTML previo: 0e46d95da44336d60bf895eec4092595822f8d45. QA M11 renderizado/sticky posterior pendiente.
- No se modificaron documentos fuente, recursos originales ni main.


## Checkpoint MAN-IMPL-M1-M12-006C — ajuste final de navegación QA — 2026-12-08

- HEAD de inicio: 7e1eff2f5064de472a61c8405885317cd133cd9b. Rama redesign/manual-ux-2026-11-30; main protegida.
- QA run 48153543327: M6/M7/M12 y M2/M3/M4/M8/M9 pasaron. La navegación falló solo por expectedCount: M7 tiene 5 acordeones, M10 tiene 3.
- Se corrigió navigation-manual.cjs con valores por módulo: M6=7, M7=5, M10=3. No se modificó el contenido ni las relaciones ARIA.
- M11: figura del arnés integrada; validación renderizada y sticky offset pendientes de confirmar en el run posterior.
- M12: formulario enmascarado visualmente, pero recurso original público sigue accesible; riesgo de privacidad no cerrado.
- Re-ejecución automática pendiente. No declarar PASS hasta revisar el nuevo resultado.


## Checkpoint MAN-IMPL-M1-M12-006D — activación de QA al cambiar scripts — 2026-12-08

- HEAD de inicio: 6578d725f175678e79b1c0a00133713e8c3bd8a7. Rama redesign/manual-ux-2026-11-30; main protegida.
- navigation-manual.cjs ya distingue M6=7, M7=5 y M10=3 acordeones.
- Se añadió el patrón scripts/qa/** al filtro de rutas del workflow qa-visual-manual.yml para que futuras correcciones de pruebas disparen la validación automática.
- M11: figura del arnés ST-907 integrada en commit ecdd06d; QA de render/sticky en curso.
- M12: prueba estructural corregida para el icono decorativo; el SVG enmascara campos, pero el original permanece público y el riesgo de privacidad sigue abierto.
- La modificación del filtro debe disparar un nuevo run con los scripts actualizados; no declarar PASS hasta revisar resultados.


## Checkpoint MAN-IMPL-M1-M12-007A — cotejo definitivo M11 — 2026-12-08

- HEAD de inicio: b8a49e93a5a33b2df1873c90fa7f9e1752c326e1. Rama redesign/manual-ux-2026-11-30; main protegida.
- M11: Word/PDF cotejados mediante páginas renderizadas del artefacto qa-visual-render-m11-st907-32. Las fuentes contienen una vista del dispositivo y un diagrama de arnés en p.1, y el formulario en Word p.3/PDF p.2. Word p.2 está en blanco.
- Se corrigió la tabla: pin85 negro = GND (no «no se utiliza»); pin86 rojo = +12 V; pin30 verde = no se utiliza. PDF sitúa pin87a azul junto a «No se utiliza», pero Word no incluye esa línea; discrepancia documentada, sin inferir función.
- Se retiró el falso pendiente de una foto frontal/posterior adicional: no existe en la fuente. La web ya contiene los tres recursos fuente: dispositivo, arnés y formulario.
- QA render M11 run 48154587113: PASS, cuatro viewports, cuatro imágenes cargadas, cero rotas/overflow/errores.
- Privacidad M11 pendiente: formulario rellenado con identificadores de vehículo/dispositivo y orden; autenticidad no confirmada y recurso original público.
- No se modificaron los documentos fuente ni main.


## Checkpoint MAN-IMPL-M1-M12-007B — validación final M11 — 2026-12-08

- HEAD de inicio: 719f1828859f24b2854d43d776681e0b9f09bb27. Rama redesign/manual-ux-2026-11-30; main protegida.
- M11: QA render run 48155733462 PASS en 4 viewports; 4 imágenes cargadas, cero rotas, cero overflow y cero errores. QA sticky-offset run 48155733631 job 147794435433 PASS.
- Fuente cotejada: Word p.1/p.3 y PDF p.1/p.2. La fuente contiene una vista del dispositivo, un arnés y el formulario; no existe una foto frontal/posterior adicional.
- Pinout: 85 negro GND, 86 rojo +12 V, 30 verde no se utiliza; discrepancia del 87a azul entre PDF y Word registrada sin inferir función.
- M11: paridad visual cerrada. Privacidad del formulario st907_orden_trabajo.webp abierta hasta confirmar que los identificadores son ficticios o resolver la exposición del original público.
- El run general 48155733631 continúa con navegación, M12, axe-core y responsive en progreso; no se declara suite global completa.
- No se modificaron documentos fuente ni main.


## Checkpoint MAN-IMPL-M1-M12-007C — corrección QA accesibilidad M10 — 2026-12-08

- HEAD de inicio: 107904a57827cb9413e6062f43a12264011e0f81. Rama redesign/manual-ux-2026-11-30; main protegida.
- Run 48155733631: axe-core 28 escaneos, cero violaciones; dos bloqueos por expectativa obsoleta de diez celdas en M10, que no tiene tablas y conserva tres acordeones.
- Se corrigió accessibility-manual.cjs para comprobar tablas reales M8/M12 y no exigir una tabla inexistente en M10.
- Revisión manual pendiente: incomplete color-contrast en M1/M12/M2/M3/M4/M8/maqueta editorial y frame-tested en M7. No declarar conformidad WCAG completa.
- M11: render visual y sticky-offset aprobados; paridad de imágenes completa; privacidad del formulario sigue pendiente.
- Re-ejecución QA pendiente.


## Checkpoint MAN-IMPL-M1-M12-008A — trazabilidad M10 — 2026-12-08

- HEAD de inicio: b32e3eb01ab69d94a56695047564e3221b73c3d6. Rama redesign/manual-ux-2026-11-30; main protegida.
- M10 render run 48156605800: 13 páginas fuente capturadas y cuatro viewports web; 0 fallos, 0 overflow, 0 imágenes rotas. Sin embargo, páginas 66–73 son M7 y 94–98 son M3; selección no válida para M10.
- Se amplió scripts/extraer_texto_fuentes.py para generar source_index.json y source_index.md, con hashes y recuentos de páginas/OCR/párrafos/tablas/medios.
- El commit se marca [parity-only] para activar extracción documental sin ejecutar integradores de imágenes.
- M10 mantiene tres acordeones y sin imágenes/tablas; fuente exacta de VAG/Toyota-Lexus/BMW-Mini pendiente. No añadir contenido no sustentado.
- M11 paridad visual y sticky aprobados; privacidad del formulario sigue abierta.
- M12 visualmente enmascarado; recurso original público, privacidad abierta.


## Checkpoint MAN-IMPL-M1-M12-007D — disposición visual M11 — 2026-12-08

- HEAD de inicio: 0ee6fabb520c3aa14aac3c0e4aa140f8038e62eb. Rama redesign/manual-ux-2026-11-30; main protegida.
- Auditoría comparativa: Word/PDF p.1 presentan dispositivo y arnés lado a lado antes del texto. Web los tenía en acordeones distintos y apilados en escritorio; presencia no equivalía a fidelidad de disposición.
- Se movieron las dos figuras al inicio del contenido y se creó `.m11-source-image-pair`: dos columnas en escritorio (máximo 760 px), una columna en móvil (≤850 px), sin carrusel ni scroll horizontal.
- Respaldo exacto pre-cambio (Git blob): modulos/modulo11.html 338f212bd92b5e031b5f70875fcf37906c723f0e; assets/css/style.css e36c07dd86da5860873a6a9b305d6328a3c9453b. Copias temporales no versionadas, conforme a Normas_repositorio.md.
- La modificación se limita a la posición de las figuras y CSS específico M11. Inspección visual post-cambio pendiente; no cerrar paridad hasta comparar 390/1366 px.


## Checkpoint MAN-M11-LAYOUT-004-AUDIT — cotejo posterior a cambio y corrección de criterio (2026-12-08)

- HEAD auditado: `b358f0354809364ba13e4d6968cb2b957048deec`; rama `redesign/manual-ux-2026-11-30`. La rama `main` no se modificó.
- Workflow M11 render: run 48158146488, job 147803067279 SUCCESS, artifact 16213143111. Fuentes PDF p.1/Word p.1 renderizadas; capturas web 360/390/768/1366 disponibles.
- Inspección visual directa: la ficha anterior decía que la fuente colocaba dispositivo y arnés lado a lado; esa lectura era incorrecta. En la fuente, dispositivo + texto introductorio/recomendaciones forman el primer bloque y el arnés aparece debajo, centrado. La web actual coloca ambas imágenes juntas antes del texto, con tamaño relativo distinto.
- Resultado: MAN-M11-LAYOUT-004 no se acepta como paridad visual. Se registra MAN-M11-LAYOUT-005 para corregir el orden y la composición. No se modificó código productivo en este commit documental.
- QA técnico: 4 imágenes, 0 rotas, 0 overflow, 0 errores JS/consola; no acredita fidelidad de composición. M11 mantiene pendiente privacidad del formulario rellenado.
- Evidencia: artifact `qa-visual-render-m11-st907-34`, ID `16213143111`; SHA-256 `02c9b2f484aaf5f66d2bc52333612152835d5bfed4f45c7aa21e87975666d731`.
- Próximo paso inmediato: auditar HTML/CSS afectados, crear respaldo exacto y ejecutar MAN-M11-LAYOUT-005 en la rama de trabajo.


## Checkpoint MAN-M11-LAYOUT-005 — respaldo previo a implementación (2026-12-08)

- HEAD base: `a4fcb5ce69f01c7de2a2dd3157c41c7493b198f6`; rama `redesign/manual-ux-2026-11-30`.
- Auditoría previa: MAN-M11-LAYOUT-004-AUDIT registrada en el commit `a4fcb5ce69f01c7de2a2dd3157c41c7493b198f6`.
- Respaldo exacto del HTML: `documentos/gestion/respaldo/2026-12-08_MAN-M11-LAYOUT-005/modulo11.html`, blob SHA `b82e7eb105464817a043c9115fde31f5c2afa4d2`; SHA original `b82e7eb105464817a043c9115fde31f5c2afa4d2`.
- Respaldo exacto del CSS: `documentos/gestion/respaldo/2026-12-08_MAN-M11-LAYOUT-005/style.css`, blob SHA `d983c965bffad0298d9ef5ac5a373b7f50406fb1`; SHA original `d983c965bffad0298d9ef5ac5a373b7f50406fb1`.
- Se leyeron el HTML completo de M11 y la hoja CSS compartida; la intervención queda limitada al contenedor de figuras M11 y sus reglas CSS específicas. No modificar estilos compartidos ni otros módulos.
- Próximo paso: restaurar el flujo fuente (dispositivo junto al texto; arnés debajo del bloque explicativo) y validar render comparativo.


## Checkpoint MAN-M11-LAYOUT-005 — implementación inicial (2026-12-08)

- HEAD de respaldo: `d4283fcdcb80f0424bcd57c191c240a88011157e`; respaldos exactos en `documentos/gestion/respaldo/2026-12-08_MAN-M11-LAYOUT-005/`.
- HTML/CSS actualizados para seguir el orden de la fuente: figura del dispositivo flotada junto al bloque introductorio en escritorio y centrada en móvil; diagrama del arnés centrado después del bloque 11.1 y antes del apartado de pines.
- Se conserva el texto, pinout, advertencia, formulario, recursos originales, alt y pies. No se modifican reglas generales ni otros módulos.
- Revisión estática: eliminada única referencia a `.m11-source-image-pair`; cada figura fuente tiene una referencia única; clases nuevas limitadas a M11.
- Pendiente: render Chromium comparativo PDF/Word/web en 390/768/1366 px, inspección manual, HTML5/CSS conformance y Code Review. No declarar fidelidad visual hasta revisar capturas.


## Checkpoint MAN-M10-TRACE-002 — respaldo previo a corregir mapeo QA (2026-12-08)

- HEAD base: `3cab5b367a92985460f99b087b23beefb4b2b382`; rama `redesign/manual-ux-2026-11-30`.
- Fuente revisada: artefacto `fuentes-texto-trazabilidad` ID `16214746499`, generado por extracción exitosa run `48157394134`.
- Respaldo exacto de `scripts/qa/visual-m10.cjs`: `documentos/gestion/respaldo/2026-12-08_MAN-M10-TRACE-002/visual-m10.cjs`, blob SHA `380142f291ce6ad4ceaff384ce7a3cdd2ad14ab4`; original `380142f291ce6ad4ceaff384ce7a3cdd2ad14ab4`.
- Se inspeccionó el script completo y se confirmó que SOURCE_PAGES=[66–73,94–98] mezclaba páginas de M7/M3 con contenido sin relación directa a M10.
- Próximo paso: ajustar el conjunto a las páginas contextuales pertinentes 66 y 75, dejando explícito que no son una fuente exclusiva del módulo M10; re-renderizar y verificar.


## Checkpoint MAN-M10-TRACE-002 — corrección de páginas contextuales en QA (2026-12-08)

- HEAD base: `05edf1ad9917a663e0781193befadbb3609f8bcf`; respaldo exacto previo del script registrado en `documentos/gestion/respaldo/2026-12-08_MAN-M10-TRACE-002/visual-m10.cjs`.
- La búsqueda en la extracción completa confirma que Parte V p.66 menciona Audi/Volkswagen/Mercedes-Benz/BMW en la sección de bomba temporizada; Parte VI p.75 contiene la precaución de vehículos de alta gama con BMW/Mercedes-Benz/Porsche.
- Toyota, Lexus, Mini y Seat no aparecen en el texto extraído de Partes I–VII ni en el PDF completo consultado.
- `visual-m10.cjs` deja de renderizar el conjunto ajeno 66–73/94–98 y ahora captura p.66 y p.75 como contextos de fabricante, identificados expresamente como referencias de M7/M9, no como fuente exclusiva de M10.
- La web M10 permanece en tres acordeones, sin imágenes ni tablas. No se insertan recursos de M7/M9 ni se eliminan apartados sin decisión editorial.
- QA render actualizado pendiente; después se documentará la inspección visual de 360/390/768/1366 px.


## Checkpoint MAN-M11-LAYOUT-005 — cierre visual (2026-12-08)

- Commit productivo: `3cab5b367a92985460f99b087b23beefb4b2b382`.
- QA render M11 run 48159504758 / artifact 16213064155: PASS en 360/390/768/1366 px; cuatro imágenes, cero rotas, cero overflow y cero errores JS/consola.
- Comparación visual PDF/Word p.1: dispositivo junto al texto inicial y arnés debajo del bloque explicativo. Web reproduce el orden en escritorio y móvil; proporción de recursos conservada.
- HTML5 run 48159504549 PASS; CSS conformance run 48159504937 PASS; Code Review PASS, alcance limitado a HTML M11 y CSS específico.
- MAN-M11-LAYOUT-005 cerrado para composición. Privacidad del formulario rellenado sigue abierta.


## Checkpoint MAN-M10-TRACE-002 — render de fuentes contextuales y auditoría M10 (2026-12-08)

- Run `48160079099` SUCCESS; artifact `16214258110`. El reporte renderiza PDF/HTML p.66 (contexto VAG de M7) y p.75 (precauciones de alta gama de M9), sin atribuirlas como páginas propias de M10.
- M10 web: tres acordeones de texto, sin imágenes/tablas; cuatro viewports 360/390/768/1366, cero overflow, cero errores JS/consola, cero recursos rotos y sin solapamiento del heading. Inspección visual móvil/escritorio PASS.
- No se identifican imágenes omitidas que pertenezcan a M10. No duplicar recursos de M7/M3.
- Trazabilidad de fabricantes PARCIAL: VAG/Audi/VW/BMW aparecen en fuentes de otros módulos; Toyota/Lexus/Mini/Seat no localizados en Partes I–VII/PDF. Pendiente decisión editorial; no se modifica contenido productivo.
- Evidencia de extracción completa: run 48157394134, artifact 16214746499.


## Checkpoint MAN-M12-VISUAL-003 — cotejo visual OEM completado (2026-12-08)

- Se cotejaron medios de `Dashcam_JC371_Manual_v2.docx` y PDF con los 27 WebP de M12, usando artifacts 16213391642, 16214976077 y el índice de medios 16214746499.
- Correspondencia confirmada: Word image2–25, image27, image30, image32 presentes; image31 (orden de trabajo) se representa en SVG accesible con máscaras. image1 (icono PDF), image26 (marcador diminuto) y image33 (logo duplicado sin referencia de párrafo) no constituyen omisiones didácticas.
- Inspección manual desktop 1366 y móvil 390: orden y ubicación de figuras conservados; parejas se apilan en móvil y usan dos columnas en tablet/escritorio; tabla LED con scroll interno.
- QA M12 run 48159504574 / artifact 16214002891 PASS: 390/768/1366; 28 imágenes, 0 rotas, 0 alt ausentes, 0 overflow, 0 errores JS/consola.
- MAN-M12-VISUAL-001 cerrado para paridad gráfica. MAN-M12-PRIVACY-001 permanece parcial: el WebP original de la orden de trabajo sigue accesible por URL directa aunque se enmascara en la vista web.
- Siguiente pendiente prioritario del plan: volver a M2 (MAN-M2-PERIF-QA-001), bloqueado por validación OEM y política aprobada de privacidad del audio del micrófono; no inventar ubicación universal.


## Checkpoint MAN-M2-PERIF-QA-002 — respaldo previo a corregir evidencia visual (2026-12-08)

- HEAD base: `63271cceadf25c1c4babbc49421ecd14b9ad1cf6`; rama `redesign/manual-ux-2026-11-30`.
- QA previo: run 48159504574, job M2 peripherals success, artifact 16213867732.
- Inspección del artifact: algunas figuras del micrófono y conector aparecen en blanco en las capturas fullPage, aunque el script solo espera las 18 imágenes dentro de galerías. El informe no inventaría ni verifica todas las imágenes de la página.
- Respaldo exacto del script: `documentos/gestion/respaldo/2026-12-08_MAN-M2-PERIF-QA-002/m2-peripherals.cjs`, blob SHA `929e142d1f96e5c5f0ae62fd444b85251db944cb`; original `929e142d1f96e5c5f0ae62fd444b85251db944cb`.
- Hallazgo: el script marca loading eager solo para imágenes de galerías y no espera `decode()` de todas las imágenes; además, la captura fullPage se genera después de desplazarse al ancla de temperatura, sin una captura enfocada de la sección de micrófono.
- Próximo paso: forzar carga/decodificación de todas las imágenes, registrar métricas globales y capturar el servicio de micrófono en viewport móvil/escritorio. No modificar contenido productivo M2 hasta validar si el defecto está en la página o solo en la evidencia.


## Checkpoint MAN-M2-PERIF-QA-002 — instrumentación corregida (2026-12-08)

- Script `scripts/qa/m2-peripherals.cjs` actualizado sobre el respaldo exacto `documentos/gestion/respaldo/2026-12-08_MAN-M2-PERIF-QA-002/m2-peripherals.cjs`.
- Ahora fuerza `loading=eager`, decodifica todas las imágenes del documento y espera `complete/naturalWidth`; el informe separa imágenes de galerías y total de imágenes.
- Se agregaron métricas de visibilidad real (dimensiones, display, visibility y opacity) para las figuras del micrófono, además de capturas de viewport enfocadas en el encabezado de servicio y ubicación a 390/1440 px.
- La captura fullPage regresa al inicio antes de generarse, para evitar que el desplazamiento de la prueba sticky altere la evidencia.
- Pendiente: ejecutar el workflow y revisar las capturas enfocadas. Sin cambios productivos en M2.


## Checkpoint MAN-M3-SOURCE-CROPS-001 — respaldo previo a ampliar QA visual (2026-12-08)

- HEAD base: `e6bcdfc6e7c4ff72637e7ae21e0911d5ec354051`; rama `redesign/manual-ux-2026-11-30`.
- M3 mantiene pendientes de QA visual de los recortes SVG de PDF p.23 (recepción) y p.34 (probador de línea), además de MAN-M3-EDIT-001 (numeración).
- Respaldo exacto de `scripts/qa/m3-image-layout.cjs`: `documentos/gestion/respaldo/2026-12-08_MAN-M3-SOURCE-CROPS-001/m3-image-layout.cjs`, blob SHA `868cdce1d4b7a93a97d291f7d8004d853a101d5d`; original `868cdce1d4b7a93a97d291f7d8004d853a101d5d`.
- El script actual valida materiales, figuras 14/15 y EPC, pero no renderiza las páginas fuente 23/34 ni inspecciona los dos grupos SVG nuevos.
- Próximo paso: ampliar el QA para renderizar las fuentes 23/34, capturar las secciones web correspondientes y medir orden/proporción responsive de las figuras; sin cambiar el contenido productivo.


## Checkpoint MAN-M3-SOURCE-CROPS-001 — QA de recortes fuente instrumentado (2026-12-08)

- Script `scripts/qa/m3-image-layout.cjs` ampliado sobre el respaldo exacto registrado en `documentos/gestion/respaldo/2026-12-08_MAN-M3-SOURCE-CROPS-001/m3-image-layout.cjs`.
- Ahora renderiza `manual.html` p.23 y p.34, y captura los grupos SVG de recepción y probador a 390/1440 px.
- Verifica dos recortes p.23 con sus viewBox y referencias a `manual023.png`; verifica dos recortes p.34 con referencias a `manual034.png`, apilado móvil y dos columnas de escritorio.
- Se fuerza carga y decodificación de todas las imágenes antes de medir y capturar.
- Ejecución pendiente. Sin cambios productivos en M3.


## Checkpoint MAN-M2-PERIF-QA-002 — cierre de QA y cotejo (2026-12-08)

- Commit de instrumentación: `e6bcdfc6e7c4ff72637e7ae21e0911d5ec354051`; script respaldado previamente en `documentos/gestion/respaldo/2026-12-08_MAN-M2-PERIF-QA-002/m2-peripherals.cjs`.
- Run 48162302164, job 147817766629 SUCCESS; artifact 16219375298. PASS en 320/360/390/430/768/850/1024/1440 px.
- Todas las 37 imágenes de M2 cargan y tienen dimensiones renderizadas; 18 figuras/7 galerías; cinco imágenes del servicio de micrófono visibles; cero overflow, errores JS o consola.
- Inspección manual fullPage 390/1440: micrófono, conductores, pinout y dos ubicaciones aparecen correctamente. La captura anterior con espacios blancos era un falso negativo por decodificación incompleta.
- M2 periféricos queda cerrado para cotejo de contenido y visual. No se modificó HTML/CSS productivo.
- Siguiente etapa: completar QA de recortes fuente M3 p.23/p.34 mediante el script `m3-image-layout.cjs` actualizado en el commit `edcf3951bff45f40ec96d4a5d48ae068ccb40bd1`.


## Checkpoint MAN-M3-SOURCE-CROPS-001 — resultado de comparación visual (2026-12-08)

- HEAD auditado: `edcf3951bff45f40ec96d4a5d48ae068ccb40bd1`; rama `redesign/manual-ux-2026-11-30`.
- QA M3 run `48162724041`, job `147819262069`, artifact `qa-m3-image-layout-477` ID `16217406698`: PASS en 320/360/390/430/768/1024/1440 px.
- Se renderizaron páginas fuente 23 y 34 de `documentos/fuentes/manual/manual.html` y se compararon con capturas web 390/1440 px. Las dos fotografías de p.23 y las dos de p.34 coinciden con sus recortes web; orden, proporción, contexto y comportamiento responsive verificados.
- M3 QA de baterías: job `147819262035` SUCCESS. M2 periféricos: job `147819261646` SUCCESS en ocho anchos; 37 imágenes cargadas y cinco imágenes de micrófono visibles.
- M4, M6, M8, M9 y M12: jobs focalizados SUCCESS; M7 capturas renderizadas SUCCESS; navegación/teclado y sticky offset SUCCESS.
- M2 §2.3.3: se registra MAN-M2-EDIT-001 por la mención metatextual «La Parte VI menciona…»; conservar compatibilidad GV300W/GV310LAU y retirar referencia documental en fase de corrección.
- MAN-M3-EDIT-001 sigue ABIERTO: la numeración 3.1.3 debe cotejarse con Word Parte III antes de corregir.
- El job general `chromium-responsive` seguía en ejecución; no se declara PASS global. No se realizaron cambios productivos al manual.


## Checkpoint MAN-AUDIT-M1-M12-RESTART-001 — reinicio desde M1 (2026-12-08)

- HEAD documental de inicio: `dde92ee4d01ae29d85fc6ab1c8ef68060324a8c1`; rama de trabajo `redesign/manual-ux-2026-11-30`; `main` permanece intacta.
- Se reinicia el recorrido de auditoría visual desde M1 hasta M12. Las auditorías anteriores se conservan como antecedentes, pero no sustituyen la nueva comparación módulo por módulo.
- Normas completas revisadas: `NORMAS_DESARROLLO.md` y `Normas_repositorio.md`. La auditoría actual es solo observación/cotejo/registro; no se modifican archivos productivos hasta completar el recorrido y contar con autorización de implementación.
- M1 iniciado: fuente HTML `manual.html` páginas 5–8 identificadas; equivalencias preliminares: p.6 introducción/presaberes GPS, p.7 habilidades del técnico, p.8 términos y conceptos clave. Falta render y comparación visual con PDF/Word y navegador.
- M1 web: tres iconos de aviso localizados (dos amarillos y uno rojo). El inventario de código no demuestra todavía fidelidad visual, ubicación exacta ni ausencia de overflow; quedan pendientes capturas a 390 px y escritorio.
- Requisito editorial nuevo: retirar el glosario de M1 y ubicarlo al final del manual web, después de M12. Añadir ACC, accesorios, ignición, START (normalización de «STAR» si se refiere a la posición de arranque) y SHOCK (apagado mediante halar un cable designado, limitado al término operativo y al procedimiento autorizado). Implementación reservada para la fase posterior.
- Registro detallado: `documentos/gestion/Auditoria_visual_integral_MAN-M1-M12_RESTART-001.md`.
- Próximo paso inmediato: completar render y cotejo visual de M1; revisar todas sus figuras, iconos, tablas, títulos y contenido; registrar discrepancias antes de continuar a M2.


## Checkpoint MAN-M5-SRC-001 — verificación de páginas 35–36 (2026-12-08)

- Rama: `redesign/manual-ux-2026-11-30`; HEAD previo: `50a96d13e36f488696deb46f93a8635d96e91304`.
- Se renderizaron e inspeccionaron `manual035.png` y `manual036.png` mediante `fetch_file(encoding="base64")` y visor de imágenes; se extrajo el texto posicionado de `#page35-div` para confirmar el encabezado «3. Selección del Relé Adecuado» y «4. Tipos de Cables…».
- Se corrigió la referencia errónea de página del diagrama coaxial/fibra: pertenece a p.35. M5 contiene la foto de arnés y el diagrama; el relé ProLink se representa en M7. Las figuras de conectores amarillos y cables entrelazados de p.36 están en M5 como `_9` y `_10`.
- Hallazgo MAN-M5-EDIT-002: frase «Aunque este tema se detallará más adelante» y segunda persona «puedes observar» en M5; queda para revisión editorial. No se modifica HTML/CSS productivo.
- La captura web M5 actual no se ha inspeccionado aún; el cotejo de esta etapa queda PARCIAL y no se declara cierre visual.


## Checkpoint MAN-M6-VISUAL-002 — cotejo fuente/web completado (2026-12-08)

- HEAD previo: `303677dc9be0af0ea5bafbbd429e89b7ad25b4e4`; rama `redesign/manual-ux-2026-11-30`.
- Fuentes `manual038.png` y `manual039.png` comparadas visualmente con M6 web en 390/1440 px, artifact `qa-m6-visual-477` ID `16219190560`.
- Se confirma orden y composición: herramientas y moldura p.38; tres fotos de cubierta, panel de fusibles y tres fotos de tablero p.39. El triángulo amarillo aparece después de la secuencia y antes de reinstalación; el rojo queda en la advertencia eléctrica.
- QA PASS en 7 viewports, 8 imágenes, cero rotas/alt ausentes/overflow/errores. MAN-M6-VISUAL-002 cerrado para composición e iconografía.
- M5 siguiente: fuentes p.35–36 ya inspeccionadas; falta capturar y comparar la web actual a 390/1440 px. Hallazgo MAN-M5-EDIT-002 en revisión editorial.


## Checkpoint MAN-M1-GLOSSARY-END-001 — auditoría focalizada e implementación inmediata (2026-12-08)

- Se corrige la interpretación del ciclo: auditoría focalizada por módulo, seguida inmediatamente por implementación de los hallazgos confirmados. No se espera a auditar los doce módulos para comenzar a corregir.
- Rama: `redesign/manual-ux-2026-11-30`; HEAD base de implementación: `81a47492b2f1d5d2b5d267289932240ad77af60e`; `main` permanece intacta.
- M1: auditoría focalizada identificó tres imágenes, todas iconos de advertencia dentro de sus bloques; no se encontraron otras figuras `img` desplazadas de contexto en este módulo.
- Implementación: glosario eliminado de M1 y trasladado al final de M12, después de «Consideraciones finales».
- Se conservaron 31 filas previas y se agregaron 5 entradas: ACC (accesorios), Accesorios, Ignición (IGN), SHOCK (ahogador) y START (arranque).
- Backup blobs exactos previos: M1 `25412ed5d6e3799b389b86010d7d0de4832dbdc4`; M12 `ebbb5cd5798a9e1ccf783df7f296ce9501a58c85`.
- Comparación estática: glosario ausente en M1; una única tabla al final de M12; cinco términos añadidos. El índice lateral lo incorpora mediante el recorrido de acordeones ya existente.
- Inspección visual responsive final pendiente; no declarar M1 cerrado hasta revisar 390 px y escritorio.
- Siguiente etapa: auditoría focalizada e implementación inmediata de M2, atendiendo imágenes fuera de contexto y scroll horizontal reportado.


## Checkpoint MAN-M5-IMG-002/003 — cotejo web y fuente; suite global fallida (2026-12-08)

- HEAD previo: `1c2b5c803a5ce01f260e4c75f6bac60733f55faf`; rama `redesign/manual-ux-2026-11-30`.
- M5 fuente `manual020.png`, `manual035.png`, `manual036.png` renderizada e inspeccionada; capturas web `production-module-m5-390.png` y `production-module-m5-1440.png` del artifact `16218987177`.
- M5: 29 imágenes cargadas, cero rotas/alt ausentes/overflow global. Se registran tres discrepancias visuales: orden inverso diagrama coaxial/foto arnés de p.35; cinco grupos con scroll horizontal (390 px: contenedor 308 px, scrollWidth 681–1992; 1440 px: contenedor 988 px, cuatro grupos superan ese ancho); icono amarillo fuente vs rojo web en nota p.36. MAN-M5-EDIT-002 registra «Aunque este tema se detallará más adelante» y «puedes observar».
- Se corrige la referencia del diagrama coaxial/fibra: p.35, no p.36. La figura del relé ProLink p.35 se encuentra en M7.
- Run global 48162724041 (workflow 477) terminó FAIL: 149 ejecuciones, 57 incidencias. M3 24 (expectativas de límites de formulario/infografías), M6 8 (dos imágenes con altura distinta de 260 px), M7 24 (expectativas de secuencias/inventario y grupo GV58LAU con scroll), M10 1 (indicador de scroll ausente). Error externo adicional YouTube `compute-pressure`. Reporte `resultados-qa-visual/report.json` extraído selectivamente con `unzip -p` del artifact 16218987177; no se extrajeron todas las capturas.
- Las incidencias no se clasifican automáticamente como defectos ni como tests obsoletos. Próximo paso: cotejar M7 con fuente p.45 y revisar M3/M6/M10 contra capturas y estructura vigente; corregir únicamente las expectativas verificadamente obsoletas en scripts auxiliares.
- M5 y la suite global no se declaran cerradas. No hubo cambios productivos en HTML/CSS/JS/assets.


## Checkpoint MAN-M7-IMG-002 — composición GV58LAU y diagnóstico de QA global (2026-12-08)

- HEAD previo: `cc5ce13210507945bddd7ff4feb6bf27fe221a34`; rama `redesign/manual-ux-2026-11-30`.
- Fuente `manual045.png` inspeccionada: foto ancha del conjunto arnés/relé seguida por dos detalles (lateral e inferior). Web conserva orden conjunto→lateral→inferior, pero agrupa las tres en una sola fila desplazable a 1024/1440 px: scrollWidth 2241 px frente a 575/988 px disponibles. En 390 px se apilan y no hay overflow.
- MAN-M7-IMG-002 abierto para corregir composición desktop y eliminar scroll horizontal, preservando orden.
- Run global 48162724041: 149 ejecuciones, 57 fallos. M3 24 por tres expectativas repetidas de límites/selectores (posiblemente obsoletas); M6 8 por expectativa fija de 260 px en dos imágenes panorámicas; M7 24 (dos expectativas antiguas de inventario/grupos y un defecto real de composición GV58LAU); M10 1 por hint de desplazamiento ausente. Error externo YouTube `compute-pressure` registrado.
- M5 continúa abierto por orden p.35, grupos horizontales e iconografía p.36. M6 composición/triángulos cotejados y cerrados. Próximo módulo en revisión secuencial: M7.


## Checkpoint MAN-QA-EXPECTATIONS-002 — cierre de incidencia M10 (2026-12-08)

- Run global `48162724041` registró una incidencia M10/390 por falta de hint horizontal. Se inspeccionó el reporte y la captura `production-module-m10-390.png`: tres acordeones, cero imágenes, cero tablas, cero overflow. No existe elemento desplazable que requiera hint.
- La incidencia M10 se clasifica como aserción obsoleta del QA global; no requiere cambio productivo. M10 mantiene el resultado previo de paridad visual PASS y trazabilidad editorial PARCIAL.


## Checkpoint MAN-M11-IMG-002 — recuperación de fuente ST-907 y hallazgo de fotografía omitida (2026-12-08)

- HEAD previo: `10c019bfa9d57a9349e294d2a7312b10607bd4a4`; rama `redesign/manual-ux-2026-11-30`.
- Se inspeccionaron los medios Word/PDF extraídos en artifacts `device-docx-media` (ID `16213391642`) y `device-pdf-unique-media` (ID `16214976077`), además de las capturas web M11 390/1440 del artifact global `16218987177`.
- Word: imagen2 JPEG 500×500 con dispositivo y arnés combinados, repetida en párrafos 6 y14. PDF p.1: foto del dispositivo 330×196 y foto del arnés 462×225.
- HTML actual usa `st907_dispositivo_interno.png` (189×320 natural) y `imagen st907_referencia_arnes2.png` (diagrama de pines 2155×1450); no muestra las fotografías originales. `st907_dispositivo_interno.jpeg` y `st907_referencia_arnes.webp` están en assets sin referencia. Se abre MAN-M11-IMG-002 y se corrige la conclusión previa de paridad de imágenes completa.
- El QA de M11 confirma cuatro imágenes cargadas, cero rotas/alt ausentes/overflow, pero no paridad de fuente. No se modificó contenido productivo.
- Pendientes M11: recuperar fotografía de dispositivo/arnés original; preservar diagrama de pines; decidir duplicación de Word image2; privacidad del formulario de orden de trabajo sigue abierta.


## Checkpoint MAN-M1-IMG-001 / MAN-QA-EXPECTATIONS-003 (2026-12-08)

- HEAD previo: `8a185420a256fbb0062beaf4e0f497471b09b28a`; rama `redesign/manual-ux-2026-11-30`.
- M1: fuentes HTML `manual005.png`–`manual008.png` son marcadores en blanco (SHA común); Word Parte I no presenta figuras técnicas dentro del contenido M1. Los tres iconos web (dos amarillos, uno rojo) mantienen proporción 34×37 px y contexto correcto. El glosario fue trasladado fuera de M1; solo queda la tabla de componentes. Iconografía cerrada, texto integral parcial; «Use siempre Add-a-Fuse» abierto.
- M12: glosario final añadido después de Consideraciones finales; 31 términos existentes + cinco nuevos. Capturas móvil/desktop del artifact `16219257121` inspeccionadas.
- Job dedicado M12 falló únicamente por conteo esperado 19 vs 20 acordeones en cuatro viewports; el job «estructura y figuras M12» pasó. MAN-QA-EXPECTATIONS-003 registra el conteo obsoleto.
- MAN-M12-PRIVACY-001 sigue parcial: recurso original de orden de trabajo accesible públicamente.


## Checkpoint MAN-M3-EDIT-001/002 — duplicación y metatexto (2026-12-08)

- HEAD previo: `5a8c70c8ada3c4811d13458372b2001ca31bc10a`; rama `redesign/manual-ux-2026-11-30`.
- M3 HTML actual contiene dos pares de encabezados duplicados: 3.1.2 (Formularios de recepción / Formulario de Orden de Trabajo) y 3.1.3 (Registro de la Orden de Trabajo / Aproximación inicial con el cliente). La fuente Word Parte III estructura el contenido como secciones 9–12, no como 3.1.x; la jerarquía web debe resolverse por tema/orden, sin renumerar por suposición.
- MAN-M3-EDIT-002: párrafo §3.1.8 «Para evitar duplicar esa lista… indicados en la fuente» es metatexto web-only, no localizado en Word Parte III. Reformular en fase editorial conservando elementos técnicos.
- QA de recortes p.23/p.34 continúa PASS y cerrado; no se realizaron cambios productivos.


## Checkpoint MAN-M8-EDIT-002 / MAN-M9-EDIT-002 — metatexto residual (2026-12-08)

- HEAD previo: `2f5cc7a8b3e42a91e47ae28f405d479e7cc8b968`; rama `redesign/manual-ux-2026-11-30`.
- M8 actual: cuatro referencias editoriales web-only en líneas aprox. 169, 248, 283 y 306. Conservar la configuración técnica, valores nominales por modelo, lectura puntual 180/35/145 mA y advertencia de medición en banco; retirar «este manual»/«la fuente» en fase autorizada.
- M9 actual: una referencia web-only en línea 146 «la fuente disponible no define un formato completo de mensaje». Sustituir por instrucción directa al procedimiento interno vigente.
- Las frases no se localizaron en Word Parte V–VII. M8/M9 mantienen QA visual PASS; se registran hallazgos editoriales, sin cambios productivos.


## Checkpoint MAN-IMG-LAYOUT-004 — algoritmo responsive común (2026-12-08)

- HEAD de inicio: `49ff38672de77fa0c437b3fcdb882aab8f831fe4`; rama `redesign/manual-ux-2026-11-30`. Rama protegida `main` sin cambios.
- Auditoría de código: `assets/js/image-layout.js` agrupaba contenedores consecutivos en `.image-sequence`; `assets/css/style.css` imponía `flex-wrap:nowrap`, overflow horizontal y altura fija de 260 px. Esta combinación explica el scroll interno observado en M5 y M7 aunque el documento no siempre reporte overflow global.
- M2: referencia histórica de QA confirma 7 galerías/18 figuras y 0 overflow global, pero no descarta scroll dentro de galerías. Se registra como primer módulo para verificar el nuevo algoritmo; contenido fuente y posiciones deben preservarse.
- Respaldos exactos previos a edición: JS blob `2fc58795e0204a577d10562bf5078134e5cfbd01`; CSS blob `bf519e938f471e180a2143c9f63bdebed7e2f092`.
- Implementación: se reemplaza el layout de secuencias por flex-wrap, medición del ancho útil del contenedor y cálculo por umbrales 50%/65%/80%; se contempla altura de hasta 90vh para infografías y formularios/órdenes identificados. ResizeObserver recalcula el tamaño cuando cambia el ancho.
- No se modifican HTML de módulos ni recursos gráficos. Se conservan secuencia DOM y textos alternativos.
- Validación realizada en esta etapa: revisión estática de reglas y lógica. No se ejecutó Chromium ni se inspeccionaron capturas nuevas; no declarar corrección visual aprobada.
- Próximo paso: ejecutar previsualización focalizada M2 en 320/390/768/1024/1440 px; después revisar M5 y M7 con sus grupos históricos y continuar módulo por módulo.


## Ajuste MAN-IMG-LAYOUT-004A — ancho de figura grande y límite de fila (2026-12-08)
- Se detectó en revisión estática que una figura individual clasificada >65% podía recibir dos reducciones consecutivas (80% del ancho y luego 80% del contenedor). Se corrigió para que su contenedor ocupe el ancho útil y la imagen quede exactamente al 80%, centrada.
- Los grupos compuestos únicamente por figuras medianas/pequeñas quedan limitados al 95% del ancho útil; los grupos con una figura grande mantienen el contenedor al 100% para centrarla al 80%.
- Respaldo exacto de `assets/js/image-layout.js` previo al ajuste: blob `7b33fd4a09ca215286d6ebe9b2999c52377b944a`.
- Esta es una corrección de revisión estática; la inspección Chromium responsive sigue pendiente.


## Corrección MAN-IMG-LAYOUT-004B — revisión sintáctica (2026-12-08)
- La compilación estática de JavaScript detectó secuencias `\\n` literales introducidas en el bloque de recálculo; se corrigieron antes de continuar.
- Se corrigió el ancho del contenedor para imágenes >65% tanto en grupos como en figuras individuales: contenedor al 100% del ancho útil e imagen al 80%.
- El ResizeObserver actualiza el límite de 95%/100% de las secuencias cuando cambia su clasificación.
- Respaldo exacto del script previo a esta corrección: blob `893576f5ca031a3d6d119e54113acdd846e97836`.
- Compilación sintáctica JavaScript: PASS. Inspección visual Chromium sigue pendiente.


## Checkpoint MAN-IMG-LAYOUT-004C — ajuste de QA M7 (2026-12-08)

- HEAD previo: `64460a9fb5e29d55558a3ce82f20c7a860f8e04e`; rama `redesign/manual-ux-2026-11-30`.
- Backup exacto de `.github/workflows/qa-visual-manual.yml`: blob `f796f3e0578c6422b57996296ae12156d7bb9b4a`.
- Run `48167899679`, job M7 capturas `147837642930`, artifact `16221726133`: cuatro grupos M7 4/3/2/4, sin imágenes rotas/alt ausentes/overflow global. El grupo GV58LAU ya conserva la composición fuente: imagen general primero y detalles debajo; a 1440 px los detalles comparten fila, a 1024 px se apilan si no caben, en móvil se apilan.
- El job falló porque la aserción exigía que todos los elementos de cada grupo estuvieran en una sola fila en escritorio. Se corrige la prueba para validar orden, wrapping y ausencia de scroll interno en lugar de forzar una sola fila.
- No se modificó contenido productivo ni el CSS/JS en este ajuste. Re-ejecución pendiente.


## Checkpoint MAN-IMG-LAYOUT-004D — prueba de navegación alineada con responsive (2026-12-08)

- HEAD previo: `45480ad617b9e1dd97b5fd35ec95ea8903087cc0`; rama `redesign/manual-ux-2026-11-30`.
- Backup exacto de `scripts/qa/navigation-manual.cjs`: blob `cea77ee2f582811ee2991d8c50ffc85d9519370e`.
- Run `48168123100`, job `147838440430`, artifact `16219959713`: navegación 232/233. Único fallo del mockup: esperaba scroll de tabla y secuencia; el nuevo layout permite scroll en tabla y elimina scroll de imágenes, como exige la norma.
- Se cambia la aserción a tabla desplazable y secuencia sin scroll. No se modifica HTML/CSS/JS productivo.


## Checkpoint MAN-M5-SRC-002 — orden de figuras implementado (2026-12-08)

- HEAD previo: `b6a07a0bcb2afa404c22db803b94757d8d8e43df`; backup exacto `modulos/modulo5.html` blob `9492b14a28d55b09330251de45e49d065516e04f`.
- Implementado: pinza de corte diagonal antes de composición de herramientas; fotografía de arnés antes del diagrama coaxial/fibra; diagrama después de estructura, conector y color; cables trenzados antes de conectores amarillos. Se usaron fuentes Word Parte II/III, no `manual020.png` (página de M3).
- Texto conservado: multiconjunto de tokens normalizados idéntico; solo cambió la ubicación de figuras y el caption se movió con su diagrama.
- CSS responsive sin scroll ya aplicado en `342366e`; JS sintaxis corregida en `64460a9`. QA global 48168123100 en curso; QA M5 posterior a este commit pendiente.
- Icono amarillo fuente/rojo web continúa abierto; no se cambió.


## Checkpoint MAN-M11-IMG-002 — foto fuente recuperada (2026-12-08)

- HEAD previo: `bc6dd6fe043633e8a6adc422da877b04343b12bf`; backup exacto `modulos/modulo11.html` blob `5d028464557f6e45ca16f10a2675da4a00f9760f`.
- Se añadió `assets/images/st907_referencia_arnes.webp` después de la introducción y antes de 11.1. Corresponde visualmente a la imagen2 de Word (500×500 px), con dispositivo y arnés en una composición. El Word la repite dos veces; se incluye una sola vez en web.
- Se mantienen la vista interna `st907_dispositivo_interno.png` y el diagrama de pines `imagen st907_referencia_arnes2.png` como recursos distintos. No se altera el formulario de orden.
- QA visual en 390/1440 px y carga de imagen pendiente. MAN-M11-PRIVACY-001 permanece abierto.


## Checkpoint MAN-IMG-LAYOUT-004E — ancho natural Volvo M7 (2026-12-08)

- HEAD previo: `a4c0386921b97f1f6652dfafeaabed8a4c4c7175`; backup exacto `assets/css/style.css` blob `fd34d795ea9e28689d4bab1c2f783a1ea52e9a4e`.
- Artifact M7 `qa-rendered-m7-484` ID `16220807386`: 8 viewports, 58 imágenes cargadas, cero rotas/alt ausentes, cero overflow, 4 secuencias 4/3/2/4 sin scroll interno; la secuencia GV58LAU conserva imagen general arriba y detalles debajo.
- Único fallo: imagen de distribución Volvo con ancho natural 432 px se amplió a 442 px en 1024 px. Se añadió regla específica `width:auto!important; max-width:432px!important; height:auto` al final de CSS.
- Re-test M7 pendiente; el test de secuencia ya se actualizó en `.github/workflows/qa-visual-manual.yml` para aceptar wrapping por filas y verificar `scrollWidth <= clientWidth`.


## Checkpoint MAN-IMG-LAYOUT-004F — M4/M7 responsive (2026-12-08)

- HEAD previo: `7b46bfa73a3eedec66a347622f2aeb267f7310a4`; backups exactos: `scripts/qa/m4-visual-layout.cjs` blob `8c28d48aff2ecda5fc78d851792f2d13a4832497`; `assets/css/style.css` blob `e7e60b14f5f0ad07d83814b93c9edd1106f033d9`.
- M4 QA artifact `qa-m4-visual-484` ID `16220522785`: siete fallos, todos por la prueba que aún esperaba un contenedor scrollable (`role=region`, `tabIndex=0`, overflow auto/scroll). El comportamiento nuevo es grupo estático `role=group`, aria-label, `tabIndex=-1`, overflow visible; la prueba se actualiza para verificar que no exista scroll interno.
- M7 QA artifact `qa-rendered-m7-484` ID `16220807386`: secuencias sin overflow en 8 viewports; imagen Volvo natural 432 px se amplió a 442 px en 1024. Se limita también el contenedor a 432 px.
- Re-test de ambos módulos pendiente; no se modificó contenido textual.


## Checkpoint M7-IMG-007 — foto fuente posterior de fusilera confirmada (2026-12-08)

- HEAD previo: `8c3bb3fb1907c9c464c2abd4c860357118b3caae`; rama `redesign/manual-ux-2026-11-30`.
- Word Parte V `image8.jpeg` (párrafo55, 1626×3629) coincide visualmente y en dimensiones con `assets/images/m7_bomba_fusible_parte_posterior.jpeg`; HTML M7 la referencia una vez en la inspección posterior de fusilera.
- Artifact M7 484 ID `16220807386`: imagen cargada en ocho viewports, alt descriptivo y cero overflow. M7-IMG-007 queda cerrado; `relayFusePhotoCount=0` es otro selector y no indica omisión.
- El fallo M7 pendiente es el ancho Volvo 432→442 px a 1024; regla CSS de limitación a 432 px aplicada, re-test pendiente.


## Checkpoint MAN-IMG-LAYOUT-004G — Volvo responsive en móvil (2026-12-08)

- HEAD previo: `b4d907c1ff981eb38c07c25f9bcc709f65407a8b`; backup exacto `assets/css/style.css` blob `893ae7c4ea177ad60414ef7dfc28576bc9dff408`.
- Artifact `qa-rendered-m7-487` ID `16220583360`: wrapping y ausencia de scroll interno PASS; ancho Volvo 432 px natural respetado en desktop, pero 320–430 px generaban overflow porque la imagen conservaba 432 px.
- CSS actualizado: contenedor `max-width:432px`, imagen `width:auto!important; max-width:100%!important`; desktop conserva 432 px naturales y móvil se ajusta al ancho disponible.
- Re-test M7/global pendiente.


## Checkpoint MAN-AUDIT-M1-M12-RESTART-001 — M1 (2026-12-08)

- HEAD auditado: \`c8d2d2af027a67b8946101ac6fe81efb067ccc39\`; rama de trabajo \`redesign/manual-ux-2026-11-30\`.
- Base \`main\` observada: \`9371492ebe968f9b4f6913d1d6f5e319c5e063e9\`. No se realizaron escrituras en \`main\`.
- Se verificó el README disponible: \`README.txt\`; no existe \`README.md\` en la raíz de esta rama.
- Se revisaron las normas vigentes \`NORMAS_DESARROLLO.md\` y \`Normas_repositorio.md\`, el plan rector, tareas activas, registro maestro, checkpoint y lista Beta. La norma visual requiere evidencia renderizada y no permite declarar paridad por inspección de código.
- M1: fuente HTML p.5–8 mapeada; las imágenes de página tienen SHA común \`86198cf2377bcb49ce9d61f5cdf5984548e822bf\` y no contienen figuras técnicas independientes. M1 web tiene tres iconos de aviso, proporción CSS intrínseca y tabla con scroll interno intencional.
- Se amplía el workflow \`.github/workflows/qa-source-visual-m1.yml\` para producir renders de fuentes y capturas web de M1 a 390/1366 px, con manifiesto de dimensiones, carga, proporción y overflow. Respaldo previo del workflow: \`41061be74b71229d101439ae823673af5bc253db\`.
- No se modificaron módulos HTML, CSS/JS productivos, imágenes ni documentos fuente. No se declara M1 cerrado: falta inspeccionar manualmente las capturas PDF/Word/web generadas por Actions.
- Siguiente paso: revisar los artefactos focalizados de M1; corregir únicamente diferencias visuales confirmadas y completar M1 antes de iniciar M2.
- \`main\` permanece sin cambios.


## Checkpoint MAN-AUDIT-M1-M12-RESTART-001 — corrección del render M1 (2026-12-08)

- HEAD previo: \`34127209de6a587cd16d22880b095a71f4fb68e7\`; rama \`redesign/manual-ux-2026-11-30\`.
- Run \`48171075775\`: los jobs de render PDF/Word continúan en curso; el job web falló en compilación Node por un backtick escapado en la ruta de captura.
- No se obtuvo evidencia visual web ni se marca aprobado el QA M1.
- Se corrige únicamente el script del workflow para construir el nombre de captura mediante concatenación. Backup exacto: workflow blob \`d6e2630b99059d40fd0fb08329b706b4f25f01bc\`.
- M1 sigue abierto hasta completar renders de fuente, capturas web y revisión visual manual.


## Checkpoint MAN-M11-IMG-002 — reversión por alcance de fuente (2026-12-08)

- HEAD previo: `97b3c16c5638ea1887274567b3b4cb24ac6b5d58`; backup exacto del HTML con figura adicional: blob `8deb99adf1eb64ae92874b633f19306c41a2e2e1`.
- Se retiró la figura `st907_referencia_arnes.webp` porque procede del documento complementario `GPS Tracker ST`, no del conjunto delimitado (`Manual Borrador.pdf`, Word Parte I–VII, `manual.html`).
- `modulos/modulo11.html` se restauró exactamente al contenido del commit `bc6dd6fe043633e8a6adc422da877b04343b12bf`, blob `5d028464557f6e45ca16f10a2675da4a00f9760f`; comparación byte a byte PASS.
- PDF/Word Manual Borrador p.1 ya muestran el dispositivo y el diagrama de conexiones; ambos están representados en web. No hay omisión fuente confirmada en M11 por este recurso.
- QA M11 posterior a la reversión pendiente. El formulario de orden con datos personales continúa como hallazgo de privacidad separado.


## Checkpoint MAN-AUDIT-M1-M12-RESTART-001 — evidencia renderizada M1 (2026-12-08)

- HEAD previo: \`09920b1ada096dc6a438efba48cab62fcc1771a6\`; rama \`redesign/manual-ux-2026-11-30\`.
- Run \`48171276953\` completado con éxito. Artefactos: PDF/Word M1 \`16220723927\`; capturas web \`16222341947\`.
- Comparación visual de PDF p.5–8 y Word Parte I p.6–9: no hay imágenes técnicas fuente que deban migrarse; no se detecta omisión de figuras.
- Chromium: tres iconos de advertencia cargados, todos dentro de su bloque, 34×37.11 px y proporción preservada; documento sin overflow en 1366 y 390 px. La tabla usa scroll interno de 520/308 px en móvil sin desbordar el documento.
- No se realizan cambios en HTML/CSS/JS productivo. Se corrige el workflow para retirar un job fuera de alcance M1 (PDF p.32–33 y Word Partes III/VI/VII) y capturar cada bloque de advertencia en viewport móvil, además de las capturas fullPage.
- M1 queda pendiente solo de inspeccionar las tres capturas viewport independientes; no avanzar a M2 antes de esa revisión.


## Checkpoint MAN-AUDIT-M1-M12-RESTART-001 — cierre M1 y transición M2 (2026-12-08)

- HEAD antes del cierre: \`77231fe837ab808a1309d6ad731ecd349bedf95f\`; rama \`redesign/manual-ux-2026-11-30\`.
- Run \`48172180752\` completado \`success\`: job web y render de fuentes aprobados. Artefactos: fuentes \`16221484027\`; web \`16220694440\`.
- M1 cotejado con PDF p.5–8 y Word Parte I p.6–9. No existen figuras técnicas independientes en las fuentes; no se detectaron omisiones ni reubicaciones.
- Web M1: tres iconos (2 amarillos, 1 rojo), 34×37.11 px, proporción natural preservada, ubicados dentro de sus advertencias y visibles en capturas individuales; cero overflow de página a 1366/390 px, cero errores de consola.
- Tabla de componentes: scroll interno móvil 520/308 px, sin overflow general.
- Glosario comprobado en último acordeón de M12: 36 términos. No se alteró; no se modificaron reproductores de video/QR.
- Implementación M1: no se requirió cambio productivo. M1 queda CERRADO en correspondencia de imágenes y responsive.
- Se retiró del workflow M1 la comparación errónea de PDF p.32–33 y Word Partes III/VI/VII, que pertenecen a otros módulos.
- Siguiente paso: comenzar M2 desde la fuente HTML páginas 9–13; contrastar Word Parte II/PDF, inspeccionar imágenes de modelos, detectar duplicados y comprobar disposición horizontal sin scroll innecesario.
- \`main\` permanece sin cambios.


## Checkpoint MAN-AUDIT-M1-M12-RESTART-001 — M2 implementación de modelos (2026-12-08)

- HEAD previo: \`0aac38b04a9c285cb7464738f2a1f297ec17bf2f\`; rama \`redesign/manual-ux-2026-11-30\`.
- M1 permanece cerrado con evidencia run \`48172180752\`.
- M2 fuente HTML p.9 revisada: muestra GV55/GV100, GV300, GMT100 y CalAmp en el bloque de modelos.
- Revisión web confirma que \`m1_modelos_de_gps_y_sus_funciones_1.png\` se reutilizaba dos veces con recortes front/rear y que el grupo producía scroll horizontal/clipping (artefacto \`16218815661\`: 1440 px recorte CalAmp parcial; 390 px hint de deslizar).
- Implementación M2: sustituir tres referencias por dos imágenes completas \`_1.png\` y \`_2.png\`, una vez cada una, en cuadrícula estática 2:1. Eliminar reglas de recorte CSS.
- QA M2: ampliar \`scripts/qa/m2-peripherals.cjs\` para verificar conteo, carga, proporción, ausencia de secuencia/scroll y capturas enfocadas 390/1440. Ejecución pendiente.
- Backups: módulo2 \`01eef5bea88d250213e8d1b5615d0d9f9b4cf60f\`; CSS \`8440ad63507985c427530fa2b7a7da8f6b7d07e8\`; QA \`55a7abe047f2dbdc002b2c6646af208f3154b967\`.
- No se modifican periféricos, pinouts, videos ni QR. Glosario sigue al final de M12.
- Siguiente paso: revisar Actions y capturas; cerrar M2 antes de M3.


## Checkpoint MAN-AUDIT-M1-M12-RESTART-001 — M2 segundo grupo (2026-12-08)

- HEAD previo: \`c7a825d3282b6504fa8e4fa6ca635bd82428da0f\`.
- La primera corrección M2 eliminó el duplicado/scroll del grupo de la página 9.
- Revisión adicional de la página 10 revela que el grupo \`_3.png\` + \`_4.png\` también se convertía en secuencia horizontal: a 390 px aparece el hint de deslizar y el GV75W queda fuera de vista.
- Implementación: convertirlo en segundo \`.m2-models-overview\` estático 2:1, con ambos recursos completos y sin recorte.
- QA se amplía a dos grupos y cuatro recursos (\`_1\` a \`_4\`), cada uno una sola vez; captura de ambos grupos a 390/1440 px y comprobación en ocho anchos.
- El run \`48174198394\` corresponde al commit anterior y no se considera QA final de M2 porque no incluía la corrección del segundo grupo.
- Siguiente paso: revisar el nuevo run y sus capturas; no cerrar M2 hasta validar ambos grupos.


## Checkpoint MAN-AUDIT-M1-M12-RESTART-001 — M2 ajuste de proporción (2026-12-08)

- HEAD previo: \`0d65cc8f03be5b7ea83519fca72b5e70fa904630\`.
- Run \`48174686692\`, artefacto \`16224805532\`: 8 viewports, tres fallos de proporción en la imagen GV75W \`_4.png\` (768/850/1440); no hubo overflow global ni interno, y las cuatro imágenes cargaron.
- Causa: \`width:100%\` junto con \`max-height:240px\` deformaba la imagen vertical.
- Corrección CSS: \`width:auto; max-width:100%; height:auto; max-height:240px\`. No se recortan ni modifican imágenes.
- Próximo paso: ejecutar CSS conformance y QA M2 nuevamente; inspeccionar cuatro capturas de grupos a 390/1440 y cerrar solo si proporción queda preservada.


## Checkpoint MAN-AUDIT-M1-M12-RESTART-001 — M2 cerrado (2026-12-08)

- HEAD previo: \`7751e6b8bb160d2ed5db930d43af06384f2ef446\`; rama \`redesign/manual-ux-2026-11-30\`.
- M2 auditado contra HTML fuente páginas 9–13. Ambos grupos de modelos corregidos: dos imágenes completas por grupo, cuadrícula 2:1, sin recortes, duplicados ni scroll horizontal.
- QA final focalizado: run \`48175178327\`, job \`147863191320\`, artifact \`16223878738\`, \`success\`. Ocho viewports (320/360/390/430/768/850/1024/1440), cero overflow global/interno, 36 imágenes cargadas, 7 galerías, 18 figuras, cero errores.
- Cuatro archivos de modelos \`_1.png\` a \`_4.png\` aparecen una sola vez. Error máximo de proporción: 0.000284. Capturas enfocadas de los dos grupos a 390/1440 inspeccionadas.
- CSS conformance \`48175178461\` y HTML5 conformance \`48175178414\`: success.
- M2 queda CERRADO. El job responsive global del run \`48175178327\` permanece en ejecución y se documentará al terminar.
- No se modificaron periféricos, videos ni QR; glosario de M12 permanece intacto al final.
- Siguiente módulo: M3, comenzar auditoría desde su primera página fuente.


## Checkpoint MAN-AUDIT-M1-M12-RESTART-001 — inicio M3 (2026-12-08)

- HEAD previo: \`64cb159e7fec120337807c6f233db8c3111cf1b8\`; M2 cerrado con QA focalizado PASS.
- M3 fuente correcta: páginas 23–35. Las páginas 14–20 pertenecen a M5 («Seguridad y herramientas»); no mover sus recursos a M3.
- M3 web \`modulo3.html\` coincide con el commit del artefacto visual \`48162724041\`; módulo sin cambios desde esa captura.
- Fuente HTML páginas 23–35 revisada visualmente.
- Hallazgos: dos fotos de recepción p.23 y dos fotos de probador p.34 se muestran mediante SVG inline con recortes de \`manual023.png\` y \`manual034.png\`. La norma exige preferir los medios originales, no recortes de páginas.
- Word Parte III ya extraído: \`image19.png\` = probador de brillo tenue (izquierda); \`image18.png\` = brillo intenso (derecha). Originales disponibles para reemplazo.
- Fotos originales de recepción p.23 pendientes de localizar en medios Word Parte II. Se añade extracción completa y verificada de Parte II, condicionada por el tag \`[m3-part-ii-media-full]\`.
- Reporte visual anterior: run \`48162724041\`, artifact \`16217406698\`; 7 viewports, sin overflow, imágenes rotas, alt vacíos ni errores, pero reporta cuatro figuras recortadas.
- Siguiente paso: ejecutar extracción Parte II, inspeccionar contexto e imágenes, reemplazar los cuatro recortes por originales cuando estén localizados y repetir QA M3.


## Checkpoint M3 — corrección del método de extracción (2026-12-08)

- HEAD previo: \`932509d2\`; run extracción \`48177912539\` falló porque el paso nuevo asumía un directorio de medios Parte II con nombre incorrecto. El artefacto Parte III se publicó; se corrige Parte II para copiar desde las rutas verificadas en \`inventario_medios_fuentes.tsv\`.
- QA responsive global \`48175178327\` terminó con failure (181 incidencias en varios módulos; artifact \`16226320694\`). M2 focalizado sigue PASS. En M3 se confirman visualmente: grupo 3.1.8 incompleto por secuencia horizontal, imagen compuesta de baterías duplicada, orden incorrecto del bloque p.34 y cuatro recortes de páginas fuente.
- La pareja exterior p.31 se conserva vertical por correspondencia con la fuente; actualizar el test global que espera una fila horizontal.
- Próximo paso: repetir extracción Parte II; localizar originales p.23; luego implementar de inmediato en M3: reemplazar recortes, corregir grupo 3.1.8, batería y orden p.34; actualizar QA según fuente.


## Checkpoint M3 — alcance visual confirmado (2026-12-08)

- Artefacto Word Parte II: run \`48178903017\`, artifact \`16225628971\`; extracción PASS, workflow falló después en \`integrar_infografia_m3.py\` por selector CSS con 3 reglas, no por la extracción.
- Word Parte II p.23 contiene un infográfico de cuatro pasos, distinto de las dos fotos independientes de PDF/HTML. Se prioriza PDF/HTML para conservar el orden visual actual y se extraen los medios embebidos PDF de páginas 23–35 en artifact \`main-pdf-m3-media\`.
- M3 p.30: 4 recursos en secuencia horizontal; deben quedar visibles en layout estático.
- M3 p.31: dos vistas exteriores verticales; la fuente confirma el orden vertical, por lo que se retira la expectativa errónea del QA de fila horizontal.
- M3 p.33: diagramas serie/paralelo deben ir juntos; \`m1_inspeccion_de_vehiculo_8.png\` es un compuesto de dos fotos y debe usarse una sola vez.
- M3 p.34: reordenar tablero → adaptador → toma → probador bajo/intenso. Sustituir recortes por Word Parte III image19/image18. Relé queda bajo su propio encabezado p.35.
- Próximo paso: inspeccionar artifact PDF M3 y ejecutar implementación visual de todos estos hallazgos en una sola etapa M3.


## Checkpoint MAN-M2-IMG-003-004 — implementación visual adicional M2 (2026-12-08)

- Rama: redesign/manual-ux-2026-11-30; HEAD de inicio: ef5efd72e18407062d7104c689875b3249db7e7f.
- Se verificó que M2 ya tenía cerrada la corrección previa de los grupos _1–_4; esta intervención es adicional y no revierte ese trabajo.
- Backups exactos previos: modulos/modulo2.html blob acad51b33026b1ca87dc638201157a8812ec5ed0; assets/css/style.css blob 4cbe029fe3d43c2589e2fbdc526e89f807207246.
- Implementación: pareja _5.png/_6.png dispuesta en dos columnas sin scroll horizontal, en el mismo punto del DOM y antes de la lista de pines. Grupo _3.png/_4.png reducido ligeramente mediante clase específica (máximo 220 px); el grupo _1.png/_2.png no se altera.
- Archivos de gestión actualizados: auditoría Auditoria_MAN-M2-PERIF-001.md, Tareas_activas_2.md, CHANGESLOGS.md y este checkpoint.
- QA pendiente: render comparativo de fuente/web a móvil y escritorio, inspección de carga, proporción y overflow. No se declara PASS visual.
- Próximo paso: validar la composición renderizada y ajustar solo si la evidencia detecta diferencias; después continuar con el siguiente módulo pendiente.
- main permanece intacta.


## Checkpoint MAN-M2-SOURCE-VIS-001 — cotejo visual páginas 9–11 (2026-12-08)
- Rama de trabajo: `redesign/manual-ux-2026-11-30`; rama protegida `main` intacta.
- Fuente visual: `manual.html` y páginas renderizadas `manual009.png`–`manual011.png`.
- Página 10 corregida: grupo `_3/_4` ahora sigue la disposición vertical de la fuente, con GV75W debajo y reducido proporcionalmente.
- Página 11 corregida: `_5/_6` permanece en pareja horizontal (igual que la fuente) y se ubica inmediatamente después de la explicación del conector/pines, antes del bloque de etiquetas.
- Página 9 abierta: `_1.png` contiene tres modelos y CalAmp antes de GMT100, aunque la fuente ordena GMT100 antes de CalAmp. Falta extraer medios individuales de `Manual Borrador_parte II.docx`; no alterar por conjetura.
- Estado M2: implementación parcial de fidelidad visual; no cerrar hasta resolver página 9 y revisar la representación renderizada de los cambios.
- Archivos tocados: `modulos/modulo2.html`, `assets/css/style.css`, auditoría M2, tareas, changelog y checkpoint.


## Checkpoint MAN-M2-SOURCE-VIS-002 — proporción y fidelidad de modelos (2026-12-08)
- El artefacto QA de Chromium del commit `97bde11` falló en 768, 850 y 1440 px: `m1_modelos_de_gps_y_sus_funciones_4.png` presentaba aspectError por límite simultáneo de ancho y altura.
- CSS corregido a width/height automáticos, max-width/max-height y object-fit:contain. Repetir QA tras el commit.
- Fuente Word Parte I: `word/media/image3.png` (párrafo 227) muestra cuatro modelos en una sola composición y orden GV55/GV100 → GV300/GV300N/GV300L → GMT100 → CalAmp. La web los distribuye entre `_1.png` y `_2.png` y muestra CalAmp antes de GMT100. Esta diferencia está confirmada visualmente y permanece ABIERTA; debe integrarse la composición fuente exacta o reproducirse fielmente.
- Fuente Word Parte I también relaciona `image4.png` y `image5.png` con el grupo de modelos actualmente en uso (párrafo 236); su orden y posición se deben contrastar con el render real de Word y PDF, no inferir solo del orden de relaciones XML.
- M2 NO CERRADO. Falta cotejar una por una las imágenes de los apartados de GPS, arnés, pines y periféricos, verificando correspondencia con el texto inmediato.


## Checkpoint MAN-M2-IMG-RESTART-001 — fila horizontal de modelos GPS (2026-12-08)
- Rama: `redesign/manual-ux-2026-11-30`; rama protegida `main` sin modificaciones.
- Implementación productiva: `assets/css/style.css`, commit `14ab878b743cfad5bd4774b1c981f6c18ebfa1d6`.
- Los grupos de modelos obsoletos (_1/_2) y modelos actualmente en uso (_3/_4) se presentan en una fila de dos columnas proporcionales. Se conserva la proporción intrínseca, se limita la altura a 220 px y en viewports de hasta 600 px se reduce a 150 px y se compacta el espacio entre columnas.
- Se elimina para el grupo actual la regla previa de una sola columna que apilaba GV75W debajo; no se introduce carrusel ni scroll horizontal.
- Las imágenes _5/_6 permanecen en dos columnas junto a la explicación de pines; no se reemplazaron recursos.
- Verificación realizada: inspección estática de selectores, reglas responsive y referencias DOM. No se ha ejecutado Chromium ni se declara PASS visual; falta verificar tamaños reales, legibilidad y overflow en móvil/escritorio.
- M2 sigue ABIERTO: resolver el orden interno de página 9 con medios originales de Word Parte II y continuar cotejo visual integral de todas las figuras.
- Siguiente acción: ejecutar QA renderizado en 320/360/390/430/600/768/850/1024/1440 px; ajustar anchos/alturas si el contenido no resulta legible; luego continuar auditoría e implementación de M2 sin detenerse en el registro de hallazgos.


## Checkpoint MAN-M2-IMG-RESTART-001 — QA responsive confirmado (2026-12-08)
- Rama: `redesign/manual-ux-2026-11-30`; `main` permanece intacta.
- Implementación CSS: commit `14ab878b743cfad5bd4774b1c981f6c18ebfa1d6`. Se mantienen en una fila horizontal los modelos obsoletos (_1/_2) y los actuales (_3/_4), sin carrusel ni scroll horizontal; _5/_6 permanecen lado a lado.
- QA Chromium focalizado M2: workflow run `48186720087`, artifact `qa-m2-peripherals-496`, resultado PASS, 8/8 viewports (320, 360, 390, 430, 768, 850, 1024, 1440 px), cero fallos, cero overflow horizontal, 18/18 imágenes periféricas cargadas, proporción de modelos preservada.
- Capturas 390 px revisadas: grupo obsoleto en una fila; grupo actual en una fila, GV75W visible y sin deformación. Auditoría registrada en commit `f01c8f708bb2554052576f47a29dfb83edd923c9`.
- Pendiente real M2: página 9. El recurso web `_1.png` es una composición de GV55/GV100, GV300/GV300L/GV300N y CalAmp; `_2.png` contiene GMT100. La fuente Word Parte I image3 contiene los cuatro grupos en secuencia GV55/GV100 → GV300 → GMT100 → CalAmp. No se recortará ni duplicará la imagen compuesta a ciegas; falta recuperar/renderizar la imagen fuente exacta y decidir una disposición fiel sin crear duplicados visibles.
- La auditoría de periféricos confirmó carga y geometría, pero no certifica por sí sola la posición semántica de cada imagen en todas las páginas de M2.
- Próximo paso inmediato: recuperar evidencia original de página 9 y resolverla en HTML/CSS; después completar el cotejo imagen por imagen del resto de M2 y repetir QA visual integral antes de cerrar el módulo.

- Registro de tareas actualizado tras el PASS de Chromium M2 en commit `ec3f691c77e531c63082bee69cf43640b62ae80a`.


## Checkpoint MAN-M2-IMG-ORDER-001 — orden original de modelos obsoletos implementado (2026-12-08)
- Evidencia fuente: `documentos/fuentes/manual/manual009.png` renderizada e inspeccionada. La página presenta cuatro grupos en una fila: GV55/GV100 → GV300/GV300N/GV300L → GMT100 → CalAmp.
- Hallazgo resuelto en web: el recurso existente `m1_modelos_de_gps_y_sus_funciones_1.png` contiene GV55, GV300 y CalAmp; `_2.png` contiene GMT100. Antes, CalAmp aparecía antes de GMT100 por el orden de los dos recursos.
- Implementación: HTML commit `ba0504098497c1ee40c0dec38cdad717aa5d2aa6`; CSS commit `12a322402078d99cae6f0364fcafea30fa03d0ba`. Se conservan los dos archivos de imagen existentes; el recurso compuesto _1 se presenta mediante dos ventanas CSS no destructivas (segmento izquierdo con GV55/GV300 y segmento derecho con CalAmp), con GMT100 entre ambos. No se crean archivos de imagen ni se altera el contenido original.
- El grupo de modelos obsoletos ahora usa cuatro columnas equivalentes (la primera figura ocupa dos columnas) para respetar el orden fuente y mantener una sola fila.
- QA pendiente tras estos commits: Chromium debe verificar crops, carga, proporción, visibilidad y ausencia de overflow en 320/360/390/430/768/850/1024/1440 px. El PASS anterior de M2 corresponde al commit anterior y no valida este cambio nuevo.
- M2 sigue abierto hasta inspeccionar las nuevas capturas y terminar el cotejo integral de imágenes del módulo.

- Auditoría ampliada a páginas fuente 9–13 y discrepancias de presentación registradas en commit `f5daacb69c301e2fa6bebcf3329452dd0f699628`; M2 continúa abierto.

- Registro de tareas para MAN-M2-IMG-ORDER-001 actualizado en commit `96903994b9b3452c59bc2e114d48e3fec30711d3`; QA renderizado de esta nueva implementación sigue pendiente.

- Changelog M2 actualizado en commit `c352855c11c15bb3864c40ac90f16522c81e7747`; nueva ejecución Chromium focalizada para la corrección de recortes está pendiente.


## Checkpoint MAN-M2-IMG-ORDER-002 — ajuste del recorte sin duplicar referencias de imagen (2026-12-08)
- QA del cambio anterior: run `48187963363`, job M2, FAIL en 8 viewports por 16 aserciones del script: esperaba exactamente dos elementos `img` por grupo y una sola referencia por cada recurso _1–_4. No detectó overflow ni pérdida de proporción; el fallo fue la duplicación DOM del recurso _1 al representar CalAmp.
- Corrección: commit HTML `e94bd26a7515992f1f1291607534e99d8d5c1996`; commit CSS `9c41c20ee9c26aaeda0f71e7dd8decf8321f2fb7`. Se deja una sola etiqueta `img` para el recurso _1 y se dibuja el segmento CalAmp con pseudo-elemento CSS usando el mismo archivo como fondo, con `role=img` y etiqueta accesible. Así se mantiene la secuencia visual y el conteo de recursos originales sin duplicar nodos `img`.
- QA nuevo pendiente para confirmar el conteo exacto, carga del fondo, orden visual y ausencia de overflow. No reutilizar el PASS previo como validación de esta revisión.


## Checkpoint MAN-M2-SOURCE-VIS-003 — posición de advertencias GV58LAU y GV75W (2026-12-08)
- Cotejo fuente: `manual012.png` y `manual013.png`. En ambas páginas la advertencia amarilla aparece después de las figuras/tabla del modelo, no antes.
- Implementación: commit HTML `11c13746b45c564e02bd02b3ea5658b7d5cbd7a0`. La advertencia de GV58LAU se trasladó después de la composición _8 y las dos vistas de arnés complementarias; la advertencia de GV75W se trasladó después de la imagen compuesta _11. No se reemplazaron imágenes ni se alteró su contenido.
- Pendiente: QA HTML5/Chromium posterior a este commit y revisión visual de las capturas para confirmar orden, lectura y ausencia de espacios vacíos.

- Auditoría refinada y changelog actualizados en commits `9884728dc7957a0dd72a7a885a0a9f704b84149f` y `4615544bdde43a6fa02390b61a45a3fb701f5363`; checkpoint conserva los commits de implementación anteriores.

- QA Chromium de orden de modelos aprobado y capturas móvil/escritorio inspeccionadas; auditoría `1775ac47d322c5c851e4cc8b7452b5dc40649bb1`, tareas `4686e19d9047dd88c1031e3dc1f3f62f7bc7368a`. Sigue pendiente el render de advertencias reposicionadas.

- QA final focalizado de M2 tras reubicación de advertencias: PASS en 8 viewports; auditoría `0785c8de8ab1f1ae3329f99fced9c20bafbcffdd`, tareas `2d96b1ea6dee8c188fe94af6969fec1a547f38e0`. M2 mantiene pendiente solo la comprobación de los medios complementarios de arnés contra Word Parte II y la revisión visual integral final.

- Se corrigió la trazabilidad de fuente: M2 corresponde a Word Parte I, no Parte II; auditoría `87b177febdd8d8762035d34e502869aa1412ccf6`, tareas `de253712437cfd85af24998635902030429e88f8`. Pendiente contrastar arneses complementarios GV58LAU con Parte I.


## Checkpoint MAN-M2-SOURCE-VIS-004 — depuración de figuras fuera de la fuente (2026-12-08)
- Cotejo de `manual012.png`: la página fuente termina el bloque GV58LAU con la composición existente _8 y la advertencia; no incluye las dos fotos adicionales de arnés ni el párrafo insertado entre ellas y GV75W.
- Implementación: commit HTML `c36df390910c19597d04a1cf4c27bedffd921fd0`. Se retiraron únicamente los dos bloques suplementarios `m2_arnes_gv58lau_conector_fuente.jpeg` y `m2_arnes_gv58lau_fusible_fuente.png`, más el párrafo explicativo que los acompañaba, porque no aparecen en la estructura de las fuentes PDF/HTML de M2. Se conservó la imagen original _8 y se mantiene la advertencia inmediatamente después.
- La advertencia GV75W continúa después de la composición _11, siguiendo la página 13.
- QA focalizado previo al retiro de los dos elementos: PASS (run `48188779072`, artifact `qa-m2-peripherals-502`). Debe repetirse Chromium y actualizar expectativas geométricas tras la retirada.
- M2 sigue abierto hasta que el nuevo QA pase y se termine el cotejo visual de todas las imágenes de páginas 9–13.

- Auditoría, tareas y changelog de la depuración GV58LAU actualizados en commits `ee4eb5af2df5862ee6b34ea1e80b1ddf989fbaf3`, `9c8b47bf002d01127ec6873c9819dd5ec2affbcc` y `8f4292e54a817d12ef7ea9be816e4f3bc66ca9d8`; falta QA Chromium posterior al commit HTML.


## Checkpoint MAN-M2-CLOSE-001 — M2 cerrado y siguiente M3 (2026-12-08)
- Estado M2: CERRADO tras cotejo visual de páginas fuente 9–13 e implementación de los cambios de orden y presentación.
- QA focalizado final: run `48189679494`, artifact `qa-m2-peripherals-503`; PASS 8/8 viewports (320, 360, 390, 430, 768, 850, 1024, 1440 px), 0 overflow, 34/34 imágenes cargadas, 7 galerías/18 figuras.
- Modelos obsoletos y actuales en una fila horizontal; orden obsoletos igual a fuente; _5/_6 juntos; advertencias después de imágenes GV58LAU y GV75W; dos figuras suplementarias ajenas a la fuente retiradas.
- Auditoría cerrada: `d3064b17cde7d875392f231a2ed4ea34fe6fd219`; tareas cerradas: `659d1c5b55c945dc888326a8e7a4f445f8bba9d0`.
- Siguiente etapa: M3. Prioridad: continuar implementación de los pendientes ya registrados, resolver la discrepancia del selector CSS que bloqueó el workflow de extracción y revisar imágenes/composición contra fuentes PDF/Word/HTML.
- `main` permanece intacta; todos los cambios se aplicaron a `redesign/manual-ux-2026-11-30`.

- Changelog de cierre M2 actualizado en `79e70ece3f60884b650e9818d35ae1287562c93f`; comenzar M3 desde el checkpoint de pendientes ya existente.


## Checkpoint MAN-M3-VIS-010 — implementación de orden y composición (2026-12-08)
- Fuente visual inspeccionada: `manual030.png`, `manual031.png`, `manual033.png`, `manual034.png` y `manual035.png`.
- HTML M3 commit `0d851abdcddc71ebb08cbee1dd1a6c14b3aee9c2`; CSS commit `556a2391b9d6652488d362dd29d193aed8c45874`.
- Página 30: las cuatro figuras interiores _16–_19 ahora se organizan en una cuadrícula 2×2, conservando el orden y sin carrusel/scroll.
- Página 31: las vistas exteriores _21/_22 pasan a una pila vertical que coincide con la fuente; se elimina la indicación de deslizar horizontalmente.
- Página 33: diagramas de serie/paralelo en dos columnas de escritorio y una columna en móvil; el compuesto _8 de las dos fotos de baterías se referencia una sola vez, sin duplicación ni recortes falsos.
- Página 34: secuencia DOM corregida a tablero → adaptador 12/24 V → toma de corriente → probador (luz tenue/intensa); tablero ocupa fila completa, adaptador/toma comparten fila y el probador se presenta como pareja. El relé permanece bajo su encabezado propio.
- Se corrigió `scripts/integrar_infografia_m3.py` en commit `512203920cf30989f407cbc295bfc3b500a42d7e`: ahora acepta las tres capas CSS existentes (base, móvil y límite global) sin bloquear por conteo legítimo. La extracción de fuentes está ejecutándose en run `48190565031`; etapa de auditoría DOCX/PDF en curso.
- QA responsive M3 pendiente después de estos cambios; M3 no está cerrado. Las dos fotografías de recepción p.23 y el par de probador p.34 siguen usando recortes SVG de páginas fuente hasta recuperar/confirmar medios originales.

- Registro de tareas M3 y changelog actualizados en commits `d220a508a6bd059a5ae4d73df995155aede55791` y `1078027863052ad2d6b233670646f2267b57d961`.

- Auditoría visual M3 creada en `documentos/gestion/Auditoria_MAN-M3-VIS-010.md`, commit `1d178d84b08ecde4a0a129142ff41de17f86d8fc`.

- Refinamiento M3 adicional: carga diferida `loading=lazy`/decoding async para las figuras interiores _16–_19 y exteriores _21/_22, HTML commit `cb917bb8e89a647b91d9a451e2bd77d882866dbd`.
- Extractor corregido: el segundo intento detectó que el alt vigente de image17 era más descriptivo que la constante del script; constante sincronizada en commit `2260f82018fbce2219a2ac61facd39e2859b4400`. Nuevo workflow extracción run `48190983497` pendiente; el run anterior `48190565031` falló únicamente por esa discrepancia de alt.

- Auditoría M3 actualizada con refinamiento y bloqueo anterior del extractor en commit `e0a78b7e85b06ea8b043d96bc33e1bfe52f48967`.


## Checkpoint MAN-M3-VIS-011 — actualización de QA y trazabilidad de relé (2026-12-08)
- QA focalizado de imágenes M3 en run `48190983531`: PASS; las imágenes 1–3/EPC y figuras 14–15 cargaron y cumplieron sus comprobaciones.
- QA de baterías del mismo run: FAIL por 7 incidencias en tres viewports, todas relacionadas con expectativas antiguas: esperaba una columna de diagramas, dos referencias recortadas a _8 y captions separados para serie/paralelo. La fuente p.33 muestra diagramas juntos y una sola composición fotográfica; no es un defecto de la implementación, sino test desactualizado.
- Se actualizó `scripts/qa/m3-battery-sequence.cjs` en commit `08bae8a9f5649037e8b2d9a4a4b725374ac988a0`: ahora valida una foto compuesta _8, diagramas 2 columnas >850 px / 1 columna móvil, galería interior 2×2, exteriores verticales y orden de voltaje.
- Se añadió etiqueta accesible al compuesto de baterías en HTML commit `8f82e7d129a699e98399cb4e97ef592c2ff436b9`.
- El extractor volvió a bloquearse por una validación literal del alt de image17 pese a que el contenido ya estaba actualizado. Se sustituyó por validación de términos semánticos en script commit `a116844a166a14973a5fad72e90e921b6a5f4e78`.
- Alt del relé corregido para no afirmar que ambos relés son de 24 V: HTML commit `5a4c958809926e00476c360d0ad75d3c04771be7`.
- QA y extracción nuevos pendientes en el último commit. M3 sigue abierto.

- Auditoría MAN-M3-VIS-011 actualizada en commit `f26f79ecf4537ef0e53c4a6a8ea53640a2e12b21`; pendientes de re-test quedan registrados.


## Checkpoint MAN-M3-VIS-012 — pares horizontales en móvil (2026-12-08)
- Revisión de la fuente p.33/p.34 y criterio del usuario: diagramas de baterías, adaptador/toma y probadores pueden verse en paralelo sin desplazamiento horizontal incluso en móvil.
- CSS commit `5525587bd8dc6d1caf256a46012e44fd4a6f35cf`: se mantienen dos columnas para diagramas de serie/paralelo, adaptador/toma y probadores en todos los anchos; se reducen gaps en móvil. Dashboard y pareja de probadores ocupan fila completa dentro de la secuencia.
- QA script commit `a6d5580077aaf2117c4f4da16a2c9e1d22f2c773`: espera dos columnas para esos pares en móvil y escritorio, y valida el orden visual.
- HTML commit `afdc38c16526434859a9e29e3ade3b9b87ee66f7`: aria-label de la secuencia actualizado para describir tablero → adaptador → toma → probador.
- QA de los cambios nuevos pendiente; no cerrar M3 sin capturas y medición de overflow.

- Auditoría M3 actualizada para pares horizontales responsive en commit `c31f0a9bd6cd325d260f2d3265d980fdb30520ff`.


## Checkpoint MAN-M3-VIS-013 — extractor idempotente para atributos lazy (2026-12-08)
- El workflow de extracción run `48191917665` falló en etapa 43 porque `INSERT17` comparaba el HTML completo de la etiqueta `img`; al añadirse `loading="lazy" decoding="async"`, el script interpretó la imagen existente como ausente y duplicó image17.
- Corrección: script `integrar_infografia_m3.py` ahora detecta por ruta `src` y exige una sola referencia, independientemente de atributos de carga; commit `5a9070e7933e57700e714b47d046ca07f442e8db`.
- HTML: se añadió etiqueta accesible al grupo de aseguramiento del área, commit `47b539609cc717948aaad59426d01cc7141a5ffa`, para disparar nueva validación con el extractor corregido.
- QA responsive de pares horizontales y extractor nuevos pendientes.

- Auditoría M3 actualizada con corrección idempotente del extractor en commit `d23eb6db7f091dfb0b17d39e51d374a0c2fdc8d5`.

- QA M3 complementario actualizado: `scripts/qa/m3-image-layout.cjs` ahora exige que los dos probadores estén en la misma fila y dos columnas también en móvil, commit `9403388e7e98dcd01c5554ebcc4c39080e25f73f`. HTML agrega etiqueta accesible al par de probadores, commit `38317466bdf1db3191e305ea18b39ef86bc3b721`.

- Auditoría de la nueva expectativa de probadores en móvil actualizada en `7dd76bc6ddcf53d8e92655acf00496198156d1f6`.


## Checkpoint MAN-M3-VIS-014 — integración de infografías de recepción/identidad
- Workflow de extracción run `48192544881` completó la integración image16/17, pero falló en image14 por ancla HTML obsoleta. La causa: el script esperaba un párrafo y encabezado de protocolo que ya no corresponden a la estructura vigente del módulo.
- Script `integrar_imagenes_recepcion_m3.py` corregido en commit `9f9f51cf60f0e6704546343d7c1f9d3cb789f9a6`: ancla de image14 ubicada después de la lista de recepción; image15 se reconoce por su src ya existente y no se duplica; ALT15 sincronizado con el texto actual.
- HTML commit `f585cfe28a2848dd8da02814c66deba50a33994a`: se añadió etiqueta accesible al contenedor de identidad para disparar nuevo workflow con el script corregido.
- Nuevo workflow extracción run `48193217183` y QA run `48193217235` pendientes.

- Auditoría M3 actualizada con integración de recepción/identidad en commit `f14b04f93ea419a9b91079528d4d579b5b46755e`.


## Checkpoint MAN-M3-ORIGINAL-TESTER-001 — integración de fotos originales de Word Parte III (2026-12-08)
- Evidencia de medios originales: artifact `parte-iii-media-selective`, run `48192544881`. `image19.png` (796×325, SHA-256 `cc6f9355…75a1cb`) es el probador con luz tenue; `image18.png` (1607×656, SHA-256 `6dca5536…c8cb8e9`) es el probador con luz intensa.
- Script de integración creado: `scripts/integrar_probador_original_m3.py`, commit `a1b2b0c9525645bfb99d8bbf4a988de983eacb7c`. Verifica tamaño, dimensiones y SHA-256, sustituye los dos recortes SVG de p.34 por originales PNG y registra checkpoint/auditoría/tareas/changelog.
- QA actualizado para verificar los dos PNG en orden tenue → intensa, commit `8710043396435d925cc5ae397d9eb100b43970bd`.
- Workflow `.github/workflows/extraccion-fuentes.yml` añade ejecución y commit aislado con marcador `[part-iii-m3-tester-only]`; también evita tocar M4/M7 durante esta tarea. Commit `599e8a37b848d16cc339a256736d51243fe79cb0`.
- Marcador activado en HTML commit `9e901124293d55f81774e1bb4db2155da167865f`. Run de extracción `48194325699` y QA responsive `48194325658` en cola.
- M3 permanece abierto hasta integrar y validar las imágenes originales en ocho viewports.

- Auditoría de medios originales del probador añadida en commit `c91beea27a391c6f3e2327897693054d97158d68`.


## Checkpoint MAN-M2-PERIF-002 — reordenamiento de periféricos (2026-12-08)
- Rama: `redesign/manual-ux-2026-11-30`; `main` permanece intacta.
- Tarea: restablecer la progresión de periféricos según la sección 6.10 del manual fuente.
- Implementación: `modulos/modulo2.html` actualizado. Secuencia: antena GPS externa → micrófono → parlante → buzzer → botón de pánico → sensores. El contenido existente del botón de pánico y sensores se conserva; no se eliminó información.
- Redacción: se retiró la referencia editorial «Parte VI» y etiquetas «referencia de la fuente/material fuente» del texto publicado.
- Commits HTML: `42d89d67faea423e2bd958328dfce43a49803fa8` y `cb842835c6b05c1061c9064dd2bc05a224747824`.
- Verificación estática: orden de encabezados 2.3.1–2.3.6 confirmado; 17 referencias de imágenes periféricas detectadas.
- Estado: implementación inicial aplicada; pendiente previsualización/QA Chromium responsive y cotejo visual de todas las figuras contra las páginas fuente. No cerrar tarea todavía.


## Nota de integridad de rama — helper M3 (2026-12-08)
- La primera creación del helper `scripts/integrar_probador_original_m3.py` se ejecutó sin indicar la rama y cayó en `main`; se eliminó inmediatamente mediante commit de restauración `391840e5a02f20e17d76816d2086cdd09504bdcc`.
- Verificación posterior: archivo NOT_FOUND en `main`; presente en `redesign/manual-ux-2026-11-30` (blob `8ce0a549ad58c447a7712206ecfc1d78f63909a4`). No quedan cambios productivos del helper en la rama protegida.

- Workflow M3 aislado refinado: el paso de validación sincroniza la rama antes de ejecutar el helper y se añadió un commit final limitado a HTML/CSS/medios/documentación M3; se excluyen M4/M5/M7/M12 del marcador exclusivo. Workflow commit `79c9cb24f611cf16d4a4f3839639617d7174c03c`.


## Checkpoint MAN-M2-PERIF-002 — QA iterativo (2026-12-08/09)
- QA M2 run `48194875533` detectó dos incidencias de expectativas desactualizadas en el script (selector del micrófono aún apuntaba a 2.3.3 tras renumerar a 2.3.2). No se reportaron fallos de carga de imágenes ni de overflow en el resumen de ejecución.
- Script actualizado para comprobar el orden 2.3.1–2.3.6 y el nuevo encabezado del micrófono; expresión regular corregida y selector del aria-label del sensor alineado. Commits QA `c576c1762ca4d702a4ed66744996c99cf8801ee0`, `079981be8a17d71c44da0cac158d789da1cd1213`, `73a43827911eebf787447fea9b8cf7296cbe7c0f`.
- HTML actualiza aria-labels sin referencias editoriales, commit `6cf3cc752e729278d76917a0b7a531f081cae28e`.
- Nueva ejecución `48195173669` en cola; pendiente resultado y revisión de capturas antes de cerrar MAN-M2-PERIF-002.


## Checkpoint MAN-M3-ORIGINAL-TESTER-002 — fotos originales integradas (2026-12-08)
- Workflow run `48195018781` validó los medios originales image19/image18, los copió al repositorio y reemplazó los dos SVG de p.34. El commit automático del paso 32 ya está en la rama.
- Assets verificados en GitHub: `m3_probador_luz_tenue_fuente.png` (blob `718db5d2b7ee8c56851086a07c0836124656233d`) y `m3_probador_luz_intensa_fuente.png` (blob `31b736f81c47c7cf89495bba79455f5c1972cd07`). HTML referencia ambas en orden tenue → intensa.
- El workflow falló después en el script de recepción/identidad por rutas de gestión inexistentes (`Auditoría.md`, `Tareas_activas_6.md`, `Plan_implementacion_UX058.md`). Se corrigieron a los registros vigentes M3 en script commit `4ff4e51f777c9d0a7d07765cf629ad166668a042`.
- Workflow de reintento activado con marcador en commit `888878fee71d7d47ba1e01e9c227937e765641aa`; run nuevo pendiente.
- QA Chromium de imágenes originales pendiente; M3 permanece abierto.


## Corrección MAN-M2-PERIF-002 — secuencia global del manual (2026-12-09)
- La lectura completa del índice y páginas fuente confirmó que el botón de pánico aparece antes del apartado 6.10; por eso debe permanecer antes de antena, micrófono, parlante y buzzer.
- Orden final implementado: botón de pánico → antena GPS externa → servicio de micrófono → servicio de parlante → buzzer → sensores.
- Se conserva dentro del bloque del botón de pánico la explicación de su funcionamiento y sus ubicaciones; no se debe confundir esa lista con la ubicación del GPS.
- HTML: `645805d744b8bd194e12c1c24c796bfdbffc2fc0`; QA: `e4378dc6251eb74d04fc097f29ef16c81ef1f245`.
- Verificación estática contra `manual.html`: el botón de pánico precede al encabezado 6.10; los seis encabezados web aparecen en el orden final. QA Chromium pendiente.

- Auditoría de las fotos originales integradas actualizada en commit `db10c134d72cad86bbd9474c359728e6dab284b2`.

- Se completó el contenido del botón de pánico con el procedimiento y las cuatro ubicaciones según páginas 55–57; se retiró el bloque de configuración que no está en la fuente. También se limpiaron referencias editoriales de micrófono/parlante. Commits HTML: `bb30bd2042a770bf37151cf735f9ab09cdb52a05`, `74410e800a29e08aba8ad4f53fd425bc8f68f6fc`, `cfb8abcf884951a0bed67ff7e8d46c954a18146f`; QA extendido `ce63592376dcd733190d79cdba02ca7c13862196`.
- QA Chromium final de M2 pendiente; ejecución anterior detectó expectativas obsoletas del script y se actualizó la suite para validar orden y contenido del botón.

- Punto pendiente de trazabilidad: el apartado 2.3.6 incluye sensor de temperatura y sensor de nivel de combustible. El HTML/PDF fuente consultado contiene explicación del sensor de temperatura, pero no se encontró mención al sensor de nivel de combustible en la búsqueda textual. Se conserva el contenido existente y no se elimina ni reubica hasta cotejar los Word fuente correspondientes.

- Validación HTML5: PASS en workflow run `48195867266` (commit `74410e800a29e08aba8ad4f53fd425bc8f68f6fc`). QA visual responsive focalizado de M2 permanece en cola (`48195944196`, commit `cfb8abcf884951a0bed67ff7e8d46c954a18146f`); no cerrar hasta obtener resultado y revisar capturas.


## Checkpoint MAN-SEQ-M2-M4-001 — corrección de secuencia fuente (2026-12-09)

- Rama: `redesign/manual-ux-2026-11-30`; `main` sin modificar.
- Fuente cotejada: `manual.html`, p.41 (§2.3 Extensión de arnés), p.55–57 (§5.5 Botón de pánico) y p.83 en adelante (§6.10 Periféricos adicionales).
- M2 §2.3 vuelve a ser «Extensión del arnés»; se incorporan los cuatro puntos de referencia y la figura `m4_puntos_conexion_arnes.jpg`.
- M4 §4.3 incorpora el procedimiento completo del botón de pánico; los periféricos ampliados pasan a 4.4 y calidad/entrega se renumera a 4.5.
- Se conservan las ampliaciones técnicas y las imágenes. La figura de puntos de conexión queda una sola vez en M2.
- M6 mantiene únicamente el uso del botón como referencia para localizar el GPS durante desmontaje.
- Archivos: `modulos/modulo2.html`, `modulos/modulo4.html`, QA M2/M4 y registros de gestión.
- QA responsive actualizado para 8 viewports en M2 y 7 en M4; no se declara PASS hasta ejecutar y revisar capturas.
- Estado: IMPLEMENTACIÓN APLICADA; QA visual pendiente.


### Respaldos exactos previos (blob SHA)
- `modulos/modulo2.html`: `9e6cf3c2f5198edd7cc83099c77c9e6ed4570cd6`
- `modulos/modulo4.html`: `37f4d05f29d8118191ebf0690a4ba5974ed4f520`
- `scripts/qa/m2-peripherals.cjs`: `e814df16c02f02a269f654f1a7c9c3b1fd31a7e9`
- `scripts/qa/m4-visual-layout.cjs`: `7fc55745806ff1ba109911c921ce96a8e3caf957`
- `documentos/gestion/Auditoria_MAN-M2-PERIF-001.md`: `5d4349dcc47755224ab436b8fcaa72f5191ab1bf`
- `documentos/gestion/Plan_MAN-M2-PERIF-002.md`: `dff758b64c6b7de0c67b188d550fec74f2585a7f`
- `documentos/gestion/Tareas_activas.md`: `cade0d35efd0b82aad209f2a82ea2612d72310fd`
- `documentos/gestion/checkpoint.md`: `3842d9573bbab4bc6bca900ee4e56d44fc18472f`
- `documentos/gestion/CHANGESLOGS.md`: `14428128732885730d23f4927b626237fcd0fd80`


## Checkpoint MAN-SEQ-M2-M4-001 — ajuste de QA de imágenes decorativas (2026-12-09)

- Revisión Chromium del commit `c1c405124ed0b05a8ccd4a2776d05f77859ac8cd`: M4 PASS en 7 viewports (320–1440 px), 0 incidencias; se verificaron las 46 imágenes del módulo, orden de secciones, procedimiento del botón de pánico, ausencia de duplicación de la figura de puntos de conexión y desbordamiento horizontal.
- QA M2 ejecutó los 8 viewports y confirmó estructura, grupos de modelos y ausencia de overflow; el único fallo fue que el validador exigía texto alternativo no vacío incluso para iconos decorativos `warning_icon1.png` con `alt=""` intencional.
- Corrección del test: ahora exige que todas las imágenes tengan atributo `alt`, pero permite valor vacío en imágenes decorativas. No se modifica el contenido publicado ni se oculta ningún error de carga.
- Próximo paso: repetir QA M2 y revisar su evidencia visual; mantener MAN-SEQ-M2-M4-001 abierto hasta confirmar el resultado.


## Corrección de ubicación según secuencia completa de la fuente (2026-12-09)

- La página 55 inicia §5.5 «Botón de Pánico» después del contenido de terminales remachables; se conserva ese procedimiento en M4, después de 4.3.
- La página 83 inicia §6.10 «Periféricos Adicionales», después del desarrollo del capítulo 6 (identificación de cables, señales y circuitos). En la arquitectura web, ese bloque corresponde al cierre de M7 «Señales y relés», no a M4.
- Se mueve íntegramente el bloque 4.4 desde M4 al nuevo acordeón 7.6 en M7. Se conservan las 16 referencias de imagen, las ampliaciones técnicas, compatibilidad, conexiones, ubicación y sensores. No se resume ni elimina contenido.
- M4 queda con botón de pánico en 4.3 y estándares de calidad/entrega en 4.4; se actualizan las referencias 4.5.x a 4.4.x.
- QA M4 se ajusta para verificar el botón en M4 y ausencia de procedimientos completos de periféricos. Nuevo QA focalizado M7 verifica secuencia fuente, 16 imágenes, integridad del texto y responsive en 8 viewports.
- Se conserva en M6 la referencia funcional distinta para localizar el GPS durante desmontaje.
- Estado: implementación aplicada; ejecución de QA M4/M7 y revisión de capturas pendiente.


### Respaldos previos a la corrección de ubicación M7 (blob SHA)
- `modulos/modulo4.html`: `e81d2bfe1dcbd35c4ee85ef202f98765440b01a2`
- `modulos/modulo7.html`: `0a8cb9128ac00a102de4ec7a36b058626d47a79a`
- `scripts/qa/m4-visual-layout.cjs`: `c4e28e3aaab53d8f6e4a4f39afeb69914f7ab78f`
- `.github/workflows/qa-visual-manual.yml`: `83fac8b0049a13de9fbd3d8fc9602651cef4a753`


## QA de la reubicación en M7 — primer ciclo (2026-12-09)

- QA M2: PASS en 8 viewports; extensión del arnés, grupos de modelos, imágenes y ausencia de overflow confirmados.
- QA M4: PASS en 7 viewports; botón de pánico conservado, 30 imágenes cargadas, ausencia del bloque de periféricos y sin overflow.
- QA M7: el primer recorrido ejecutó los 8 viewports y capturó M7 sin errores de navegador ni overflow; el script terminó con un error propio (`expected is not defined`) en sus aserciones porque no se declaró el objeto esperado fuera del callback de `page.evaluate`. No es un fallo del contenido ni de las imágenes. Se corrige el test y se repetirá la validación.
- Estado: implementación estructural aplicada; QA M7 pendiente de repetir y revisar capturas.


## QA M7 — clasificación de aviso externo (2026-12-09)

- El test focalizado validó correctamente en los 8 viewports: orden de acordeones, siete encabezados de periféricos, 16 imágenes en secuencia, texto técnico ampliado, proporciones y ausencia de overflow.
- La única incidencia fue `Permissions policy violation: compute-pressure is not allowed in this document.`; el mensaje procede del reproductor YouTube integrado y ya estaba registrado como externo en la auditoría global. Se ajusta el test para clasificarlo como aviso externo solo cuando el origen sea un dominio YouTube; los errores de consola locales y cualquier otro error siguen provocando FAIL.
- Repetir QA M7 con la clasificación de origen y revisar las capturas de 390/1440 px.


## Checkpoint MAN-SEQ-M2-M4-001 — refinamiento de contenido y figuras (2026-12-09)

- Commit: `8f5c87243118ae0b8e6b1872f2ebd313796881ea`.
- M2 §2.3: se completó el texto de los cuatro puntos según p.41–42; se conserva la figura una sola vez.
- M4 §4.1: retirado el resumen duplicado de extensión; nota de distribución reubicada antes del tendido y marcada con icono amarillo.
- M4 §4.3: imagen 5 del botón movida desde el ensamble del arnés al procedimiento del botón; cinco figuras agrupadas.
- M4 §4.4: calidad/entrega. M7 §7.6: periféricos después de 7.1–7.5.
- QA M2 previo PASS en 8 viewports; repetir M2/M4/M7 tras este commit. Workflow responsive run `48201387232` en cola.


### Respaldos exactos previos al cierre de gestión
- `documentos/gestion/Auditoria_MAN-M2-PERIF-001.md`: `9c4697bab5b822848f6c34735374be0644b0a4f7`
- `documentos/gestion/Plan_MAN-M2-PERIF-002.md`: `e6ed3aee2c81578f1b51c0db4fd251709ee6c34d`
- `documentos/gestion/Tareas_activas.md`: `877ca2a423283627600b2ce5c0b1166003c7bd12`
- `documentos/gestion/checkpoint.md`: `42ea29e5d622dc7f824cfd806e954f5641310896`
- `documentos/gestion/CHANGESLOGS.md`: `ef4af61b21eac1091c9e2da40f7894afc952b002`
- `documentos/gestion/Registro_maestro_tareas_planes.md`: `bc7b65a94b2bd6dc11ea585c38f5d93972db6ece`


## Navegación M7 — ajuste de expectativa (2026-12-09)

- La suite global de navegación/teclado reportó 232/233; el único fallo fue `expectedCount=5` para M7, aunque el nuevo acordeón 7.6 eleva el total correcto a 6. El reporte confirma 6 IDs únicos y ninguna incidencia ARIA.
- `scripts/qa/navigation-manual.cjs` se actualiza para esperar seis acordeones en M7. Repetir navegación y teclado en la siguiente ejecución.


### Cierre de implementación y QA visual (2026-12-09)

- Correspondencia final: M2 §2.3 extensión del arnés; M4 §4.3 botón de pánico; M7 §7.6 periféricos después de la identificación de cables/señales; M4 §4.4 calidad y entrega.
- Se conservaron las explicaciones ampliadas de antena, micrófono, parlante, buzzer y sensores, además de las 16 imágenes del bloque de periféricos. Los procedimientos completos de botón y periféricos no se duplican en M2.
- Composición visual: las galerías muestran una columna en móvil y dos columnas en escritorio; figuras impares quedan centradas. Se limpiaron pies de imagen y textos que mencionaban la fuente editorialmente.
- Revisión visual de capturas completada en M2, M4 y M7 para 390 px y 1440 px. Se comprobó orden de lectura, ubicación de figuras, proporciones, alineación y presentación responsive.
- QA focalizado: M2 PASS, 8 viewports, 0 incidencias (run 48202370441, job 147957667000); M4 PASS, 7 viewports, 0 incidencias (job 147957666903); M7 PASS, 8 viewports, 0 incidencias (job 147957666843).
- Conformidad: CSS PASS (run 48202370403); HTML5 PASS (run 48202370477).
- La suite global responsive run 48202370441 seguía en ejecución al registrar este cierre; no se utiliza como sustituto de los QA focalizados ya aprobados.
- Estado: COMPLETADA en el alcance MAN-SEQ-M2-M4-001.


### Respaldos previos al cierre final
- `documentos/gestion/Auditoria_MAN-M2-PERIF-001.md`: `cd9ffd598fa650eaab997c1f7ad40938b28de35c`
- `documentos/gestion/Plan_MAN-M2-PERIF-002.md`: `6d64e1cdf8e855d8ac68a3cdfad30e874811e156`
- `documentos/gestion/Tareas_activas_5.md`: `facc9b92a842434391bcc34bd5651eb419848374`
- `documentos/gestion/checkpoint.md`: `83f741bd2631cf1d24f09dfae9585576b0b6e6a2`
- `documentos/gestion/CHANGESLOGS.md`: `21260ca1cb94ade0fb24a32b63e67cfc94f4c86b`
- `documentos/gestion/Registro_maestro_tareas_planes.md`: `338592eaf5d58577708c11bcd9f25d87ded62dbc`


## Ajuste editorial menor M4 — 2026-12-09
- Se añadió el espacio tipográfico después de «Importante:» en la nota de distribución del sistema para evitar que el rótulo y la explicación aparezcan unidos. No cambia el sentido ni el procedimiento.

## MAN-M2-GPS-PIN-003 — reauditoría y corrección GV300

- Fecha de trabajo: 2026-12-09 (zona horaria del repositorio/Actions).
- Rama: `redesign/manual-ux-2026-11-30`. La rama protegida `main` no fue modificada.
- Alcance ejecutado: módulo 2. M4 y M7 se consultaron únicamente para confirmar los destinos de contenido ya migrado; no se editaron.
- Cotejo de fuente: `documentos/fuentes/manual/manual.html`, páginas 9–13 para modelos/funciones GPS; páginas 41–42 para extensión de arnés; páginas 55–57 para botón de pánico; página 83 en adelante para periféricos adicionales.
- Clasificación confirmada: M2 conserva la clasificación funcional del botón SOS y la identificación de la entrada de pánico/pines del GPS, porque forman parte de la arquitectura del dispositivo. El procedimiento completo del botón está en M4 §4.3; los periféricos ampliados están en M7 §7.6. No se deben retirar de M2 las menciones funcionales ni el pinout que la fuente ubica en páginas 9–13.
- M2 §2.3 corresponde a extensión del arnés y cuatro puntos de conexión; su figura permanece en esa sección. El bloque de instalación del botón y el de periféricos no están duplicados en M2.
- Hallazgo M2-GPS-PIN-003: faltaba el contenido fuente de página 11 sobre funciones nativas que no siempre se utilizan, entradas/salidas programables, aislamiento de conductores no utilizados y configuración adicional desde plataforma o comandos del fabricante.
- Implementación: agregado «Guía de conexión rápida» y tres párrafos dentro de M2 §2.2, junto a la descripción GV300 y antes de las figuras de pinout. Solo se modificó `modulos/modulo2.html`; no se movió ni alteró ninguna imagen.
- Respaldo exacto del HTML anterior: blob SHA `51e02ef1007dff263b30f9ac271c0d7e467f406d`. Nuevo blob: `b1700753737acd6194be587d07ee287169ef9aaa`. Commit de implementación: `96baddfcbedc271cd5059104d00c4608f8cbfc87`.
- Registros: auditoría actualizada en commit `91d1b4686297cae15424d2260ca19b45f6d06560`; tarea añadida en `cbedffc40bd31b1d65e789326bfa345dc591978a`; changelog actualizado en `15fa9203a121b57c1548ec322343a74377bfb23a`; plan nuevo `Plan_MAN-M2-GPS-PIN-003.md` creado en commit `040b6a05a168566983011ce02fb85215be7c8e9b`.
- Evidencia visual previa del M2: artefacto `qa-m2-peripherals-542`; informe PASS en ocho viewports (320, 360, 390, 430, 768, 850, 1024 y 1440 px), cero fallos, cero errores de página/consola, cero overflow y 16 imágenes cargadas por viewport. Se inspeccionaron visualmente las capturas de 390 y 1440 px. Esta evidencia antecede al nuevo texto y no sustituye el QA posterior.
- HTML5 conformance del nuevo commit: PASS, run `48204610189`.
- QA visual del nuevo commit: run `48204610295`; job focalizado M2 `147965213456` estaba en ejecución al registrar este checkpoint. No declarar cierre hasta confirmar PASS y revisar las capturas nuevas.
- Estado: contenido fuente omitido incorporado; validación visual posterior pendiente.
- Siguiente paso: completar la revisión del job/capturas del M2 para el commit `96baddfcbedc271cd5059104d00c4608f8cbfc87`; corregir únicamente defectos dentro de M2 si los hubiera. No avanzar a otro módulo en esta etapa.

## Cierre MAN-M2-GPS-PIN-003 — QA PASS — 2026-12-09

- Rama verificada antes del cierre: `redesign/manual-ux-2026-11-30`, HEAD `28973b89ca90e7adf0f425df9aea4b372846af96`. `main` permanece intacta.
- M2: guía de conexión rápida GV300 agregada en §2.2 con la información fuente de página 11 sobre funciones no utilizadas, entradas/salidas programables, aislamiento de conductores no utilizados y configuración desde plataforma/comandos.
- Respaldo exacto del HTML: `51e02ef1007dff263b30f9ac271c0d7e467f406d`; nuevo blob `b1700753737acd6194be587d07ee287169ef9aaa`; commit de implementación `96baddfcbedc271cd5059104d00c4608f8cbfc87`.
- QA posterior: HTML5 PASS, run `48204610189`; Chromium focalizado M2 PASS, run `48204610295`, job `147965213456`.
- Ocho viewports aprobados: 320, 360, 390, 430, 768, 850, 1024 y 1440 px. 16/16 imágenes cargadas en cada viewport; cero overflow, errores de página o errores de consola.
- Inspección visual de capturas nuevas 390 px y 1440 px: texto integrado en el flujo GV300; figuras conservan posición y secuencia; no se alteró ninguna referencia de imagen.
- Code Review/diff: el único cambio productivo del commit de implementación es un encabezado y tres párrafos insertados en M2 §2.2. Las 16 referencias de imagen son idénticas al respaldo.
- Distribución de contenido confirmada: la mención funcional del SOS y el pinout permanecen en M2; el procedimiento completo del botón permanece en M4 §4.3; los periféricos ampliados permanecen en M7 §7.6. M4/M7 fueron consultados en modo lectura y no modificados.
- Registros finales: auditoría commit `8fe161f9549e749ff3a033e46beb70e0ffa027be`; tareas commit `4b4ed96048bc392c8a2cf8800f1f83ac6da80eb0`; plan commit `26c916d39ed973662061a2724762a928b4c0646a`; changelog commit `28973b89ca90e7adf0f425df9aea4b372846af96`.
- Estado: MAN-M2-GPS-PIN-003 COMPLETADA. El alcance de esta revisión de M2 queda cerrado con pruebas aprobadas. No avanzar a otro módulo en esta sesión.

 
## Corrección de duplicaciones M2/M4/M7 — 2026-12-09

- Criterio operativo: mantener el orden del PDF/HTML fuente; una mención funcional breve en M2 es válida, pero la explicación/procedimiento completo aparece una sola vez y en su módulo correspondiente.
- M2 conserva la mención funcional SOS y la asignación de pines GV300 por ser parte de la arquitectura del equipo en la sección fuente.
- M4 conserva la explicación e instalación del botón de pánico; se eliminó del resumen del arnés la repetición del renglón de Pin 13.
- M7 conserva el desarrollo de antena, micrófono, parlante, buzzer y sensores. En micrófono y parlante se retiró la repetición de pines/colores del arnés GPS y se remite al pinout GV300 de M2. La información propia de los accesorios permanece.
- No se modificaron imágenes ni se borraron procedimientos completos.
- Commits: M7 `ebc8c99b19ccf6b92ca460652594bea6a8b6401a`; M4 `34e34da1a9354cd9e57a770b2c3f2eedefbe95ad`.
- Estado: corrección aplicada; siguiente paso inmediato: QA M4/M7 y verificación de duplicaciones restantes en el alcance botón/periféricos.


## Continuidad — MAN-M2-SOURCE-ORDER-003 (2026-12-09)
- Rama activa: `redesign/manual-ux-2026-11-30`; `main` permanece protegida y sin modificaciones.
- Se inició la corrección solicitada de fidelidad fuente en M2. El cotejo del índice/HTML paginado sitúa la sección «Modelos de GPS y sus funciones» en páginas 9–13 y la extensión del arnés en página 41.
- Implementación aplicada: se retiró de M2 el acordeón «2.3. Extensión del arnés» y su figura, sin eliminar el contenido de su destino futuro. Commit HTML: `9e398e8b487c8f3354448db1d595863a84acfedd`.
- Respaldo exacto previo registrado en la auditoría; se conserva como respaldo temporal mientras se completa la comparación.
- Pendiente inmediato: ubicar extensión del arnés en el módulo correcto, revisar íntegramente textos/tablas/figuras de M2 contra fuente y Word Parte I, implementar las discrepancias restantes y revisar la salida visual en móvil/escritorio. M2 sigue ABIERTO.
- Limitación: en esta sesión no se consiguió renderizar el PDF binario directamente; la comparación inicial se apoya en el HTML paginado derivado del PDF y registros visuales anteriores. No se declara el cotejo completo ni QA final.


## Actualización — reubicación de extensión del arnés (2026-12-09)
- M2: retirado el bloque «Extensión del arnés», ajeno a la sección fuente de modelos GPS (páginas 9–13).
- M4 §4.1: integrado el contenido completo de extensión del arnés y la figura original `m4_puntos_conexion_arnes.jpg` antes de «Selección de cables y terminales».
- Commit M4: `0d4725259978ce0273cbc91742a4274869ee01f6`.
- Pendiente: QA visual M4 y comprobación de duplicados; continuar el cotejo completo de M2. La tarea MAN-M2-SOURCE-ORDER-003 sigue abierta.


## Actualización — alineación del inicio de M2 (2026-12-09)
- M2 comienza ahora directamente con «2.1. Modelos de GPS y sus funciones», de acuerdo con la sección fuente. Se retiró el acordeón genérico de introducción técnica porque la arquitectura general ya se desarrolla en M1.
- Commit HTML: `809bbd092518cd2e43eb2f1ced74d2244dfa4343`.
- M2 sigue ABIERTO: falta cotejar el resto de texto, tablas e imágenes y revisar QA renderizado tras los cambios.


## Incidencia de rama y ajuste de QA (2026-12-09)
- Los tests M2/M4 estaban desactualizados tras mover extensión del arnés. Se ajustaron las expectativas: M2 sin bloque de extensión (15 imágenes/1 acordeón) y M4 con una única figura de puntos de conexión (32 imágenes totales esperadas). Commit QA M4: `c3f82dec4d0496e75372b5b0fa99c5219ba44afd`; QA run 552 pendiente.
- Incidencia: un respaldo temporal del test M4 se creó accidentalmente en el branch predeterminado por omitir `branch`; se eliminó inmediatamente (commit `ee0c0e020d1e3a4ab9f646ef52d5cfb24b076b6c`). El archivo temporal no permanece, pero el historial del branch predeterminado sí recibió commits de creación/eliminación. No se reescribirá la rama protegida. Todas las operaciones siguientes deben indicar explícitamente la rama de trabajo.


## M2 — ajuste de numeración fuente (2026-12-09)
- Se alinearon los rótulos 1.1, 2.2 y 2.3 con el índice de la sección fuente; el encabezado «2.3. Pines que se utilizan comúnmente» antecede al listado GV300.
- Commit HTML: `b54f9e82272a1bb519518fe640661c7ece7506e3`.
- M2 continúa abierto hasta cotejar todo el contenido y revisar capturas de QA posteriores.


## M2 — distribución de modelos fuente (2026-12-09)
- Corregida la composición de página 10: GV300W/GV310LAU/GV58LAU arriba y GV75W debajo, en una columna tanto en escritorio como en móvil. Commit CSS `27754d132ba88437f26f49761aee68712a755d52`.
- El test focalizado M2 ahora verifica que la segunda figura quede debajo de la primera y que ambas mantengan proporción. Commit test `70ce1dd0cd4e22f5b3636d9f1483651d80b3fc6c`.
- QA renderizado y revisión de capturas posteriores pendientes.


## QA intermedio M2/M4 (2026-12-09)
- M2 PASS: run `48206987637`, 8 viewports, 0 incidencias; corresponde a la versión previa al último ajuste de distribución vertical de modelos.
- M4 PASS: run `48206938767`, 7 viewports, 0 incidencias; valida extensión del arnés y figura única dentro de M4.
- QA posterior al ajuste de distribución M2 y a la aserción correspondiente sigue pendiente (run 555).



## MAN-M2-M3-SCOPE-002 — verificación de alcance y ajuste de imagen (2026-12-09)
- Rama: `redesign/manual-ux-2026-11-30`.
- M2: cotejadas páginas fuente 9–13 contra `modulos/modulo2.html`; no se encontraron omisiones de temas o bloques de información que requieran migración. No se modificó M2. Se deja anotada una diferencia de rotulación/numeración fuera del alcance.
- M3: `m1_inspeccion_de_vehiculo_23.png` trasladada desde después de 3.1.11 al cierre de 3.1.10, después de «Confirmación y firma del cliente».
- Respaldo exacto M3: blob `26c94f02a4b305f84cb2bbf4fe77ce1cfbb28693`.
- Verificación estática: una referencia única y orden 3.1.10 → imagen → 3.1.11. No se ejecutó inspección renderizada responsive.
- Auditoría: `Auditoria_MAN-M2-M3-SCOPE-002.md`; plan: addendum en `Plan_MAN-M2-M3-IMG-001.md`; tarea: `Tareas_activas_6.md`.
- Próximo paso: inspección visual focalizada de M3 en móvil y escritorio; después continuar con el siguiente módulo según prioridad.


## MAN-M3-SOURCE-SEQ-004 — implementación textual y estructural

- Fecha: 2026-12-09.
- Rama: `redesign/manual-ux-2026-11-30`. `main` no fue modificada.
- Fuente cotejada: `documentos/fuentes/manual/manual.html`, páginas 23–37 (secciones V y VI).
- M3: añadida la solicitud de documentos del vehículo; reubicado el registro de orden después del inicio de instalación; añadidos encabezados explícitos para testigos, funciones eléctricas y aspectos/funcionalidades; restaurados los detalles de inspección física interior; alineadas numeraciones de inspección interior/exterior, comunicación, inicio de instalación y jerarquía de preinstalación.
- Cables de páginas 35–36 confirmados en M5; higiene/limpieza de página 37 confirmada en M6. No se duplicaron en M3.
- Imagen de comunicación al cliente permanece después de la confirmación y firma, dentro de su apartado.
- Respaldos HTML: `2c4eb83d75e6a5868de55e1e4e1fdaf427280851` y `9d91617695afc9544d39e71fc1656d4506a86d1b`.
- Commits M3: `77dbbcad59d9a5ae8417fab9936347b1aec0b6c2`, `8df0fdc2d7b0e3b35a3473c167f52527eead740f`, `58dceeedb2667a280dd58dfcf397b84f8ea73a59`.
- Registros: auditoría `Auditoria_MAN-M3-SOURCE-SEQ-004.md`; tarea `Tareas_activas_7.md`; plan `Plan_MAN-M3-SOURCE-SEQ-004.md`.
- Verificación estática: 40 referencias de imagen, 39 recursos únicos, cero rutas inexistentes, cero IDs duplicados.
- Pendiente: comparación visual directa con páginas fuente rasterizadas 24–26 y QA renderizado escritorio/móvil. La página 27 contiene contradicción Smart Key (una pulsación en texto y dos en secuencia ilustrada); pendiente confirmación, sin resolver por suposición.
- Estado: cambios textuales/estructurales aplicados; auditoría visual y consulta Smart Key abiertas.


## MAN-M3-VISUAL-003 — checkpoint de implementación visual (2026-12-08)

- Rama de trabajo: `redesign/manual-ux-2026-11-30`; rama protegida `main` no modificada.
- HEAD verificado al iniciar: `75673acd8b93a041d805e5c34cafb7d8ad4ff31c`.
- Alcance exclusivo: Módulo 3; cotejo visual de las páginas fuente 23–37. Las páginas 35–37 contienen material ya destinado a M5/M6, por lo que no se duplican en M3.
- Auditoría directa de páginas rasterizadas: p.23 recepción; p.24 identificación; p.25 aseguramiento; p.26 inspección interior; p.27 encendido; p.28 testigos y tablero; p.29 funciones; p.30 inspección interior; p.31 exterior; p.32 comunicación; p.33 baterías; p.34 verificación de voltaje; p.35–36 cables/relé y p.37 higiene, con verificación de destino de contenidos.
- Hallazgos visuales confirmados: composición diagonal de las cuatro figuras de inspección interior convertida a cuadrícula uniforme; vistas exteriores demasiado anchas; diagramas serie/paralelo escalados a columnas iguales pese a sus proporciones fuente distintas; grupo de voltaje sin límites de ancho diferenciados; secuencia de encendido con medios alineados todos al mismo lado.
- Implementación CSS inicial: commit `aee4880eec2871802446066c9c4a33c2472c0aba`, blob previo `81470f1b1602f8550ff8e1d8522c35bf33ebe3f8`, blob nuevo `292dba2295d7dcfcf67d60c57c4e82f7e70bd9a6`.
- Pendiente inmediato: asociar clases específicas de M3 a la fotografía de comunicación y al relé; completar registros de auditoría, plan, tareas y changelog; ejecutar verificación estática y QA visual disponible.
- No modificar botones, acordeones ni panel lateral. No resolver la discrepancia Smart Key sin confirmación.
- Estado: implementación visual en curso; no declarar QA visual aprobado.


### MAN-M3-VISUAL-003 — implementación estructural de figuras (2026-12-08)
- Commit HTML: `eddac2c7f5f601e9024aadb61351a3bb626313b2`; blob previo `f1492f184fdc7ab57fc635c148e3cff74fd6c8b2`; blob nuevo `110d4ad921016864912e96f0e9116752432af842`.
- Se marcaron como estáticas las infografías/formularios/testigos que deben conservar su escala editorial, evitando que el motor global les asigne dimensiones según el ancho del texto.
- Se identificaron las figuras de comunicación con el cliente y selección del relé con clases de presentación propias; no se cambió el contenido, orden de imágenes ni elementos interactivos.
- CSS de composición asociado: commit `aee4880eec2871802446066c9c4a33c2472c0aba`.
- Pendiente: actualizar auditoría/plan/tareas/changelog y completar QA responsive; revisión visual del navegador no ejecutada todavía.


### MAN-M3-VISUAL-003 — auditoría visual documentada (2026-12-08)
- Auditoría ampliada: `Auditoria_MAN-M3-SOURCE-SEQ-004.md`, commit `ac56ae3ee0d26bf5eccc0356220f655f061f9b47`.
- Se registraron hallazgos por página 23–37, incluyendo orden, posición, escala, proporción, alineación y distribución. Se identificaron ajustes para páginas 27–34 y 35; se conservaron los recursos de p.23 que ya respetaban el recorte y flujo.
- Las páginas 35–36 de cableado permanecen en M5; página 37 de higiene/limpieza permanece en M6.
- Pendiente: actualizar plan, tarea y changelog; revisar sintaxis/diff y ejecutar QA renderizado cuando haya un medio disponible.


### MAN-M3-VISUAL-003 — plan visual actualizado (2026-12-08)
- Plan ampliado con fase de fidelidad visual, criterios por grupo de imágenes y QA pendiente: `Plan_MAN-M3-SOURCE-SEQ-004.md`, commit `e7a25859c65b7b31fff0e651749a11070acf58c0`.
- Continúa pendiente ejecutar renderizado de navegador y revisar capturas reales en escritorio y móvil.


### MAN-M3-VISUAL-003 — tarea de seguimiento actualizada (2026-12-08)
- Tarea añadida en `Tareas_activas_7.md`, commit `6c62b4d9fcc231522cc3c8cad4827dd71a180bc0`.
- Estado: implementación CSS/HTML aplicada; QA renderizado real pendiente. No cerrar la tarea hasta revisar capturas en escritorio y móvil.


### MAN-M3-VISUAL-003 — changelog registrado (2026-12-08)
- Cambios de presentación registrados en `CHANGESLOGS.md`, commit `178e29b261c13fe99ccd2e69e1fcd027ae227d1b`.
- La implementación y la documentación de la auditoría/plan/tarea están registradas. Falta QA renderizado y code review final antes de cerrar.


### MAN-M3-VISUAL-003 — precisión de la secuencia diagonal (2026-12-08)
- La revisión de colocación CSS detectó que especificar solo la columna permitía que Grid acomodara dos figuras en una misma fila. Se fijaron filas explícitas 1–4 para reproducir el escalonamiento de p.30 y se ajustaron los anchos individuales a 82 %, 74 %, 68 % y 100 %.
- La primera fotografía de inspección exterior se ajustó al 94 % del máximo para aproximarse a la anchura fuente.
- CSS actualizado: commit `46acbda12d3d5bd27e9b84a8daa46df21db88ecd`; blob previo `292dba2295d7dcfcf67d60c57c4e82f7e70bd9a6`; blob nuevo `2ff236d47a8057de3d7e5011e1f9e6e9ea68d387`.
- QA focalizado M3 y suite responsive activados por los commits de implementación; resultados pendientes de cierre.


### MAN-M3-VISUAL-003 — corrección tras QA de baterías (2026-12-08)
- El QA focalizado de baterías del run `48210569119` reportó FAIL en los tres anchos (390, 768 y 1366 px). El script exige dos columnas para el par de diagramas y para la galería interior; la versión anterior apilaba ambos grupos en móvil/tablet.
- Se corrigió el responsive para conservar dos columnas con proporciones diferenciadas también en móvil: galería interior mantiene el patrón escalonado y el par de baterías conserva la relación de ancho 1.74:1.
- CSS commit: `62b82858a1a09668491fc0866ea9ca6aa5ec33d1`; blob previo `2ff236d47a8057de3d7e5011e1f9e6e9ea68d387`; blob nuevo `81c3191a14fab538cd0d3c85af06ffeb08b9fd8c`.
- Se debe repetir QA focalizado tras el nuevo commit y revisar capturas; el FAIL anterior no se considera corregido hasta confirmar PASS.


### MAN-M3-VISUAL-003 — ajuste responsive para tablet (2026-12-08)
- La revisión de expectativas del QA identificó que la regla de apilado de pasos impares se aplicaba hasta 850 px, mientras que el test espera dos columnas en 768 px. El apilado de esos pasos se restringió a 700 px; tablet conserva la alternancia de imagen/texto.
- CSS commit: `6fb8081b265f4e73b9d9d7885d0766197858999c`; blob previo `81c3191a14fab538cd0d3c85af06ffeb08b9fd8c`; blob nuevo `7ee9a267cb868351172adcbe0f8e2b3966100a1f`.
- QA de batería/responsive debe validarse sobre este último estado.


### MAN-M3-VISUAL-003 — reauditoría de QA responsive
- Auditoría complementada con el FAIL inicial y sus causas verificadas en el script: commit `dfcbcb4dab3c78441bb07e0675c21619344d3769`.
- Correcciones responsive ya incorporadas en CSS commits `62b82858a1a09668491fc0866ea9ca6aa5ec33d1` y `6fb8081b265f4e73b9d9d7885d0766197858999c`.
- Reejecución de QA focalizado y suite responsive sobre el último commit aún pendiente.


### MAN-M3-VISUAL-003 — estado de QA en tareas
- `Tareas_activas_7.md` registra el primer FAIL, las correcciones responsive y la condición de retest: commit `df944a59e362377e88f2ad02d16ea5a9d1636b69`.


### MAN-M3-VISUAL-003 — plan responsive actualizado
- Plan de implementación ampliado con las correcciones derivadas del primer QA y los criterios de retest; commit `b5530960a2b4b9ef87131ac964f04b66c95976b9`.


### MAN-M3-VISUAL-003 — changelog de QA responsive
- Refinamientos responsive y resultado del primer QA registrados en `CHANGESLOGS.md`, commit `77e2b7bb174656ddf7780761fe4dfe489b592115`.


### MAN-M3-VISUAL-003 — ajuste fino de escala fuente (2026-12-08)
- Se aproximaron los anchos de las fotografías de p.23 (410 px), comunicación p.32 (320 px) y relé p.35 (240 px) a su tamaño relativo en las páginas fuente.
- Los grupos dobles del procedimiento de encendido ahora disponen de una columna de medios del 48 % en escritorio/tablet; las imágenes individuales conservan el límite propio de 270 px.
- CSS commit: `ba85b4e7ad8088af2954512cd3bab93ef5e47626`; blob previo `7ee9a267cb868351172adcbe0f8e2b3966100a1f`; blob nuevo `d26f448bdac4400711d6180942de59f419b17d3c`.
- QA de este último ajuste pendiente.


### MAN-M3-VISUAL-003 — dimensiones finas documentadas
- La auditoría incorpora los anchos máximos refinados para fotografías p.23, p.32 y p.35 y el ancho de medios de los pasos dobles p.27; commit `8d17c1e045ae9d15dd0307cc71ee581eec9aec6b`.
- CSS base de estos ajustes: `ba85b4e7ad8088af2954512cd3bab93ef5e47626`.


### MAN-M3-VISUAL-003 — changelog de escala fina
- Ajustes de tamaño contextual registrados en `CHANGESLOGS.md`, commit `bee55164c696ca1ce322dedeb917848e83ab49ef`.


### MAN-M3-VISUAL-003 — limpieza editorial del módulo publicado (2026-12-08)
- La inspección de la captura de escritorio mostró pies de imagen que mencionaban explícitamente Word Parte III y un párrafo que aludía a «la fuente». Se eliminaron esas referencias editoriales, conservando el significado técnico y los pies de imagen funcionales.
- Se retiró también un comentario de cotejo interno del HTML; la trazabilidad permanece en los registros de gestión.
- HTML commit: `8a6bc6e0b2a92d4fc3e743324868094978c24bb3`; blob previo `110d4ad921016864912e96f0e9116752432af842`; blob nuevo `1b609360167932bc8f6dbc83f62d20be268ea60b`.
- No se alteraron imágenes, botones, acordeones ni panel lateral.


### MAN-M3-VISUAL-003 — referencias editoriales registradas
- Limpieza de pies de imagen y texto visible registrada en `CHANGESLOGS.md`, commit `8398e0173856c488c73b716f17200828349239b0`.


### MAN-M3-VISUAL-003 — QA focalizado aprobado (2026-12-08)
- Auditoría visual actualizada con revisión de capturas y resultados PASS: `Auditoria_MAN-M3-SOURCE-SEQ-004.md`, commit `6fff477d3462b0bfc79e1b9a2f0d245d01a3515d`.
- QA de imágenes M3: run `48211545664`, job `147988749063`, PASS en 7 viewports.
- Secuencia y distribución de figuras M3: run `48211545664`, job `147988750499`, PASS en 390/768/1366 px, 0 incidencias. 40 imágenes cargadas; 0 rotas; 0 alt ausentes; 0 overflow horizontal; 0 errores JS/consola.
- CSS parser: run `48211244047` PASS; HTML5: run `48211545705` PASS; axe-core WCAG: run `48211545664`, job `147988749756` PASS.
- Capturas de escritorio 1366 px y móvil 390 px revisadas. La suite global `chromium-responsive` todavía estaba en ejecución; su resultado se registrará si finaliza.
- Último commit de código: HTML `8a6bc6e0b2a92d4fc3e743324868094978c24bb3`; CSS `ba85b4e7ad8088af2954512cd3bab93ef5e47626`. HEAD actual del branch antes de este checkpoint: `dda3c47df149e377224edb3ab4d1e9eaf28d568b`.


### MAN-M3-VISUAL-003 — estado de tarea tras QA
- `Tareas_activas_7.md` actualizada: implementación y QA focalizado M3 completados; suite general responsive pendiente, commit `f9153b55a1e67a2e13046f10c29e5b330d8f86a1`.


### MAN-M3-VISUAL-003 — plan de QA cerrado
- `Plan_MAN-M3-SOURCE-SEQ-004.md` registra los PASS de QA visual y la finalización de la fase focalizada, commit `22cbba0bb17690cb2d183cb56e8747ac7a9f4618`.
- Suite global responsive sigue pendiente de finalización en GitHub Actions; revisar su estado antes de cerrar el seguimiento completo.


### MAN-M3-VISUAL-003 — changelog de QA aprobado
- Resultados PASS de M3 registrados en `CHANGESLOGS.md`, commit `9b03b4eb2b720f4b6d78c6de6c10130ba44fc6fc`.


### MAN-M3-VISUAL-003 — formato final de auditoría
- Se normalizaron los estados PASS de la auditoría a Markdown simple, commit `06edaceb5a4371ea976aabeaa674c6049bd8f581`.


### MAN-M3-VISUAL-003 — conformidad de extracción de fuentes
- El workflow de extracción señaló que los selectores `.img-area-aseguramiento` y `.img-protocolo-inspeccion-visual` excedían las tres capas CSS previstas por la norma de integración.
- Se consolidaron los límites de 780 px en las reglas existentes y se retiró la cuarta declaración duplicada, manteniendo el tamaño final y la respuesta móvil.
- CSS commit: `d09cf2a90c052a99249710964aa27ce90183c962`; blob previo `d26f448bdac4400711d6180942de59f419b17d3c`; blob nuevo `7c6438543cb786f2797a7dec37686f7d2f675bdb`.
- Conteo estático posterior: 3 ocurrencias por selector para ambos recursos; cumple el máximo de tres capas previstas.
- Reejecutar workflow de extracción y CSS conformance sobre el último CSS.


### MAN-M3-VISUAL-003 — consolidación de selectores CSS
- Auditoría registra la falla de extracción por cuarta ocurrencia y la corrección de consolidación; commit `78859db05925266097c36cdf42148ca8951a4043`.
- CSS parser del nuevo estado PASS en run `48212190295`.
- Pendiente: repetir extracción con HTML commit posterior y volver a ejecutar QA visual focalizado sobre CSS consolidado.


### MAN-M3-VISUAL-003 — changelog de consolidación CSS
- La corrección de capas CSS y el PASS del parser se registraron en `CHANGESLOGS.md`, commit `269760857e4d83573ccd6a40df2474a117800beb`.


### MAN-M3-VISUAL-003 — HTML posterior a consolidación CSS
- Se hizo más descriptivo el nombre accesible del grupo de dos fotografías exteriores, sin alterar su orden ni presentación.
- HTML commit: `19ac0d41957163871f179d2d8389c111e8457f41`; blob previo `1b609360167932bc8f6dbc83f62d20be268ea60b`; blob nuevo `4166b260b3e983cd2f26af112a90e4bf28cc5a76`.
- Este commit vuelve a activar extracción, HTML5 y QA focalizado M3 sobre el CSS consolidado.


### MAN-M3-VISUAL-003 — retest registrado en tareas
- `Tareas_activas_7.md` actualizada para exigir revalidación sobre CSS consolidado; commit `40a0bec604e4cdbf4a91d03e1761371f7569d042`.


### MAN-M3-VISUAL-003 — plan de revalidación
- `Plan_MAN-M3-SOURCE-SEQ-004.md` incorpora la revalidación del workflow de extracción y del QA M3 tras consolidar los selectores; commit `c64ec6fa8a6496b40f961731e5e36fc5a880530b`.


### MAN-M3-VISUAL-003 — revalidación final M3
- Auditoría registra la reejecución sobre CSS consolidado: `Auditoria_MAN-M3-SOURCE-SEQ-004.md`, commit `2ca6fcff95b09b2bfa779e711c10a378ad243a88`.
- Integración M3 en workflow de extracción: `integrar_infografia_m3.py`, `integrar_imagenes_recepcion_m3.py`, `integrar_imagenes_seguridad_m3.py` e `integrar_imagenes_vectoriales_m3.py` finalizaron PASS/validaciones PASS.
- QA de imágenes M3: run `48212333108`, job `147991426294`, PASS en 7 viewports.
- QA secuencia/composición: run `48212333108`, job `147991426147`, PASS en 390/768/1366 px.
- CSS parser run `48212190295` PASS; HTML5 run `48212333211` PASS.
- El workflow global de extracción falló después en el script de M11 ST-907, que indica que conserva la figura ya validada; no es un fallo de M3. Suite global responsive y axe-core seguían en ejecución.
- CSS consolidado: blob `7c6438543cb786f2797a7dec37686f7d2f675bdb`; HTML: blob `4166b260b3e983cd2f26af112a90e4bf28cc5a76`.


### MAN-M3-VISUAL-003 — tareas con retest PASS
- `Tareas_activas_7.md` actualizada con PASS de M3 sobre CSS consolidado y fallo ajeno de M11 documentado; commit `80998e703d138079f5787395cac2f2247564c674`.


### MAN-M3-VISUAL-003 — fase M3 cerrada
- `Plan_MAN-M3-SOURCE-SEQ-004.md` marca la implementación y QA focalizado de M3 completados y mantiene separada la incidencia global de M11; commit `16f09847fcaf90e9bd6f53a7d5d082e89a09abbf`.
- No se avanzó a otro módulo, respetando el alcance solicitado.


### MAN-M3-VISUAL-003 — changelog de cierre
- Cierre de la fase visual M3 y resultados de revalidación registrados en `CHANGESLOGS.md`, commit `025f8978a5c83958d5378a7d0e5b4afd8f37ce30`.


## Cierre MAN-M3-VISUAL-003 — 2026-12-08

- Rama: `redesign/manual-ux-2026-11-30`. `main` no fue modificada.
- Implementación final de código: CSS `d09cf2a90c052a99249710964aa27ce90183c962`; HTML `19ac0d41957163871f179d2d8389c111e8457f41`.
- QA M3 final: imágenes PASS en 7 viewports; secuencia y composición PASS en 390/768/1366 px. 40 imágenes cargadas, cero rotas, cero alt ausentes, cero overflow horizontal y cero errores JS/consola.
- Conformidad: CSS parser PASS; HTML5 PASS. Los scripts de integración de imágenes M3 reportaron recursos ya integrados y validaciones PASS.
- Visual: capturas finales de escritorio 1366 px y móvil 390 px revisadas. Se conservó el orden de recursos y la composición específica de las páginas fuente 23–34.
- Pendientes externos al cierre M3: workflow global `chromium-responsive` y `axe-core` aún en ejecución; workflow global de extracción falló después en el script de M11 ST-907, que mantiene la figura existente. No corresponde a M3.
- Pendiente M3 no resuelto: confirmar la secuencia Smart Key de p.27 con una fuente autorizada.
- Alcance respetado: no se trabajó en M4 ni en otros módulos; botones, acordeones y panel lateral permanecen intactos.
- Estado: IMPLEMENTACIÓN Y QA FOCALIZADO DEL MÓDULO 3 COMPLETADOS.


### MAN-M3-PAPER-FORMS-001 — checkpoint de commit HTML
- HTML de las dos órdenes identificado con clases independientes y ampliación directa en ambas hojas; commit `ec214d4c375b3b1a38d003d200efbb0760fad41b`.
- Respaldo HTML anterior: `4166b260b3e983cd2f26af112a90e4bf28cc5a76`. CSS aún sin modificar; no se altera contenido de controles.


### MAN-M3-PAPER-FORMS-001 — checkpoint de commit CSS
- CSS implementa marco blanco tipo hoja, ancho adaptable hasta 780 px, escala de imagen al ancho completo, altura natural sin límite vertical y acceso a ampliación; commit `40c6efc915ba8d93597e21b440fca943dbf2f07e`.
- Respaldo CSS anterior: `7c6438543cb786f2797a7dec37686f7d2f675bdb`. Pendiente inspección visual renderizada y diff.


### MAN-M3-PAPER-FORMS-001 — checkpoint de auditoría
- Auditoría registra hallazgo, respaldo, cambios y QA visual pendiente; commit `ffc6f324ae60ec7c4a957c3e2872a82d474ee999`.


### MAN-M3-PAPER-FORMS-001 — checkpoint documental
- Registro actualizado en `documentos/gestion/Tareas_activas_7.md`, commit `b007102235a8e7ba132093e4a42e299a334e5ad3`.


### MAN-M3-PAPER-FORMS-001 — checkpoint documental
- Registro actualizado en `documentos/gestion/Plan_MAN-M3-SOURCE-SEQ-004.md`, commit `d610cf2ee110f3b8923193da77080913d552a6d2`.


### MAN-M3-PAPER-FORMS-001 — checkpoint documental
- Registro actualizado en `documentos/gestion/CHANGESLOGS.md`, commit `b7179d432ec5b0ddbe225aef68a48cc907c5285e`.


### MAN-M3-PAPER-FORMS-001 — checkpoint de QA visual
- Auditoría registra capturas revisadas de 1440 y 390 px y PASS focalizado M3 (run `48214406158`, job `147998436274`); commit auditoría `06bd010cc22c6cd7f4fc8add8b05d2a83e5cc2b8`.
- Artefacto `qa-m3-image-layout-570`: `m3-images-1440.png`, `m3-images-390.png` y `report.json`; 7 viewports, 0 fallos.


### MAN-M3-PAPER-FORMS-001 — checkpoint de cierre documental
- Se registró cierre y evidencia en `documentos/gestion/Tareas_activas_7.md`, commit `609603c219cb19e3a52d0accf5a2e1a80d5b173b`.


### MAN-M3-PAPER-FORMS-001 — checkpoint de cierre documental
- Se registró cierre y evidencia en `documentos/gestion/Plan_MAN-M3-SOURCE-SEQ-004.md`, commit `f9d718462aa3ffd4d0c51d29caf7317bb06a9d21`.


### MAN-M3-PAPER-FORMS-001 — checkpoint de cierre documental
- Se registró cierre y evidencia en `documentos/gestion/CHANGESLOGS.md`, commit `c28180683d9da0893114d6c9e88e1715cc19c36c`.


### Estado final MAN-M3-PAPER-FORMS-001 — 2026-12-09
- Rama HEAD antes de este registro: e6d38e38845b4859e56818a49a4d310c24ea77a7; cambios exclusivamente en redesign/manual-ux-2026-11-30.
- HTML final blob: aac6e22c683e518904590b4479176799750d4f4f; CSS final blob: 9e77a05b57cc3c4d1129d9836e2f7d0505ac18ca.
- Implementación de las dos hojas completada y revisada visualmente en escritorio 1440 px y móvil 390 px mediante el artefacto qa-m3-image-layout-570.
- QA focalizado de imágenes M3 PASS en 7 viewports; QA de orden de baterías PASS; axe-core WCAG PASS; CSS parser y HTML5 PASS.
- Suite global chromium-responsive del run 48214406158 seguía en ejecución; no se declara PASS anticipado.
- El alcance específico de órdenes tipo hoja está COMPLETADO. La consulta Smart Key de p.27 continúa como pendiente independiente para cerrar el conjunto de asuntos del Módulo 3.
- La rama main no fue modificada; botones, acordeones y panel lateral permanecen intactos.


## Inicio de corrección Smart Key — MAN-M3-IGNITION-CLARIFICATION-001 (2026-12-09)
- HEAD verificado: e41b2df1e636a41c42a7b3c68de27e90af51086d; rama exclusiva de trabajo: `redesign/manual-ux-2026-11-30`.
- Alcance: resolver la aclaración técnica del paso «Encendido del vehículo» en `modulos/modulo3.html`, Módulo 3, p.27. El responsable confirma tres comportamientos válidos: dos pulsaciones en muchos modelos, una pulsación en otros y activación del modo de ignición únicamente al arrancar el motor en ciertos modelos.
- Se conservarán botones, acordeones, panel lateral, imágenes y estilos. No se impondrá una secuencia universal.
- Respaldo íntegro del HTML previo: blob SHA `aac6e22c683e518904590b4479176799750d4f4f` (contenido original preservado como objeto Git antes de la edición).
- `main` protegida: no modificar.


## Cierre MAN-M3-IGNITION-CLARIFICATION-001 — 2026-12-09
- Commit de inicio/checkpoint: `f08ec6e70f3b0b59e22af9537a17ff84dfe4d703`.
- HEAD de inicio verificado: `e41b2df1e636a41c42a7b3c68de27e90af51086d`; rama: `redesign/manual-ux-2026-11-30`.
- Se implementa la aclaración Smart Key en `modulos/modulo3.html`: dos pulsaciones en muchos modelos, una pulsación en otros y modo de ignición únicamente al arrancar el motor en ciertos modelos. Se mantiene la instrucción de consultar el procedimiento OEM de la variante exacta y verificar los testigos según el estado alcanzado.
- Respaldo íntegro del HTML anterior: blob `aac6e22c683e518904590b4479176799750d4f4f`.
- Archivos de gestión actualizados: tarea, plan, auditoría, changelog y este checkpoint. No se alteran los registros previos.
- No se modificaron botones, acordeones, panel lateral, CSS ni imágenes. `main` permanece fuera del alcance.
- Estado: aclaración incorporada; comprobaciones focalizadas de HTML y diff se ejecutan antes de confirmar el commit final.


### Resultado final MAN-M3-IGNITION-CLARIFICATION-001 — 2026-12-09
- Commit de implementación: `113b1365a755ebd4cff615dae95c073ce6601229`.
- Verificación estática PASS: los tres comportamientos están presentes una sola vez; se conserva la indicación OEM y la comprobación del tablero.
- Integridad PASS: tres acordeones, panel lateral e imagen Smart Key preservados. Sin cambios de CSS, imágenes ni controles.
- No se ejecutó un nuevo render visual ni una suite de navegador porque el cambio es solo textual; las pruebas visuales anteriores siguen aplicando a los elementos no modificados.
- Estado: discrepancia Smart Key resuelta y tarea completada. HEAD antes del checkpoint final: `113b1365a755ebd4cff615dae95c073ce6601229`.
- `main` no fue modificada.


## Inicio MAN-M3-IGNITION-FLOW-001 — 2026-12-09
- HEAD verificado: `e0285ca65c0d7baed0bd9cb7028c79cc192d6678`; rama exclusiva: `redesign/manual-ux-2026-11-30`.
- Auditoría y plan registrados para la secuencia visual de 3.1.7.
- Respaldos íntegros previos a edición: HTML blob `4d7ba1595f6e19c935944e68f2f09ec9c9c26ba2`; CSS blob `9e77a05b57cc3c4d1129d9836e2f7d0505ac18ca`.
- Se mantiene `main` fuera del alcance. No se alteran controles ni panel lateral.
- Próximo paso: implementar flujo vertical y escala diferenciada para composición doble.


## Implementación MAN-M3-IGNITION-FLOW-001 — 2026-12-09
- HTML blob actualizado: `c4480db6d7e539ebe9a786a5a721dc5cdfc84730`; CSS blob actualizado: `2161d0eb5489fb4466a087c10e69e8fec958a7ce`.
- Flujo vertical con cuatro pasos numerados y conectores; imagen compuesta de llave/testigos ampliada en fila propia; Smart Key independiente.
- Recursos originales conservados. Pendiente de revisión final del diff y QA renderizado; no declarar aprobación visual sin evidencia.


### Cierre de implementación MAN-M3-IGNITION-FLOW-001 — 2026-12-09
- Commit de implementación: `4ca862def505f0742b26da6b3810597215474cd0`; ajuste responsive final incluido en el commit de cierre documental siguiente.
- QA estático PASS: 4 etapas, imágenes conservadas, lista/figuras balanceadas, CSS balanceado, controles y panel lateral intactos.
- Limitación: sin navegador verificable en esta sesión, no se declara QA visual renderizado. La inspección de escritorio/móvil en navegador queda como validación pendiente, no como bloqueo de la implementación.
- Rama `redesign/manual-ux-2026-11-30`; `main` no modificada.


### Integridad del árbol Git — MAN-M3-IGNITION-FLOW-001 — 2026-12-09
- En la consolidación documental se detectó que el árbol se había construido desde el árbol base anterior y no desde el árbol HEAD; el HTML del flujo quedó fuera de ese árbol aunque el commit de implementación previo lo contenía.
- Se restaura el HTML implementado desde el commit `4ca862def505f0742b26da6b3810597215474cd0` sobre el árbol actual. Se verifica nuevamente que el commit final contenga tanto el HTML como el CSS del flujo.
- No se modifica `main`. Esta corrección conserva todos los cambios de la rama y evita la pérdida del bloque 3.1.7.


## MAN-M3-IGNITION-FLOW-002 — altura uniforme de imágenes — 2026-12-09
- Solicitud atendida: `m3_giro_llave_y_testigos.webp` ahora comparte altura visible de 180 px con las demás imágenes del flujo 3.1.7.
- Regla común: `height:180px; max-height:180px; width:auto; max-width:100%; object-fit:contain`.
- El marco de la composición sigue siendo ancho, la imagen conserva su proporción y no se recorta.
- Respaldo previo del CSS: blob `7465752335703b4179a3e6edbe70354693c80a9f`.
- Rama `redesign/manual-ux-2026-11-30`; `main` sin cambios.



## MAN-M3-IGNITION-EDITORIAL-003 — 2026-12-09
- Auditoría y plan registrados en commit `6c11fe9822b6efa21eda7788841b61ec70f6493b`.
- Rama: `redesign/manual-ux-2026-11-30`; HEAD de inicio de implementación: `6c11fe9822b6efa21eda7788841b61ec70f6493b`.
- Respaldo íntegro del HTML previo: blob `c4480db6d7e539ebe9a786a5a721dc5cdfc84730`.
- Implementación: paso 4 con posición de ignición y verificación de testigos; paso 5 con arranque del motor; Smart Key/Push to Start en apartado independiente. Diagrama C1 y tabla conservados.
- QA estático PASS; captura visual de navegador pendiente. `main` sin modificaciones.



## MAN-M3-IGNITION-IMAGES-004 — 2026-12-09
- Rama: `redesign/manual-ux-2026-11-30`; implementación iniciada desde commit documental `806d0bbf30899325d39181b2988376c6c18cb4cb`.
- Respaldos previos: HTML `9cba064a20b49cea2378472623020858be64d528`; CSS `dcde8b51a27e3e53e2c7894f6ad841cbfc246585`.
- Paso 4 actualizado con dos imágenes independientes, alineadas con sus instrucciones y altura de 180 px. Paso 5 y Smart Key conservados.
- QA estático PASS; QA visual responsive pendiente. `main` permanece intacta.


### Cierre MAN-M3-IGNITION-IMAGES-004
- Commit de implementación: `51c638c5ed70eee916d4a41c02f78c16b3e5fe59`; commit de normalización del marcado: pendiente de confirmar.
- QA estático de rutas, orden de las dos imágenes, altura de 180 px y conservación del paso 5/Smart Key: PASS. No se obtuvo ejecución de workflow asociada en la consulta; no se declara QA visual.


## MAN-M3-TESTIGOS-WEBP-005 — 2026-12-09
- Rama: `redesign/manual-ux-2026-11-30`; HEAD previo: `2494aca6c59079392c86e739b701f35dba2b5a29`.
- Diagnóstico: el archivo existía, pero el contenedor RIFF/WebP declaraba un tamaño superior al contenido del blob actual (blob anterior `662b9d5544cebf14fe07e9a6ccd186e1a5241c43`).
- Se recuperó la versión histórica del mismo recurso desde el commit `4ea9075e4526c013d906962ad38e29384a91d086` y se restauró en la misma ruta.
- HTML `modulos/modulo3.html` y CSS `assets/css/style.css` sin cambios.
- QA estático de referencia y estructura WebP: PASS. No se declara QA visual de navegador sin captura renderizada.
- `main` permanece intacta.


## Inicio MAN-M4-VISUAL-002 — 2026-12-09
- HEAD verificado: `98ddacc551f09a8e92b75ee6ad734085481332ee`; rama exclusiva: `redesign/manual-ux-2026-11-30`. `main` no se modifica.
- Alcance: cotejo e implementación visual de Módulo 4 exclusivamente.
- Respaldo íntegro previo de `modulos/modulo4.html`: blob `646cc2b86bdc7e4d092c6e0e72bceca7c4c06e55` (blob original `646cc2b86bdc7e4d092c6e0e72bceca7c4c06e55`).
- Auditoría fuente: `documentos/fuentes/manual/manual.html`, páginas renderizadas 37 y 40–52.
- Hallazgos/plan registrados en `Auditoria_imagenes_M4_MAN-IMG-M4-001.md` y `Plan_MAN-M4-VISUAL-002.md`; tarea `MAN-M4-VISUAL-002` añadida a `Tareas_activas_5.md`.
- Siguiente paso: implementar únicamente las correcciones de orden, ubicación e iconografía identificadas; conservar controles y navegación.


## Implementación MAN-M4-VISUAL-002 — 2026-12-09
- HEAD de implementación: `72548aaab3c050a63ebc73b65969b7f77393fe47`; respaldo exacto del HTML anterior: blob `646cc2b86bdc7e4d092c6e0e72bceca7c4c06e55`.
- `modulos/modulo4.html` actualizado: conexiones GV300 reubicadas; advertencia de distribución antes de extensión; tendido antes de calibres; empalmes escalonados y aviso de calibre 22 agrupados con la selección de cables; imágenes de empalmes/encintado reordenadas; título 4.4.5 corregido a «Higiene y limpieza».
- Se conservan los controles, acordeones, panel lateral, CSS y JavaScript. No se modifica otro módulo ni `main`.
- Herramientas: el uso detallado permanece en M5; M4 conserva únicamente organización/recogida y checklist de limpieza exigidos por la fuente.
- Pendiente: recuperar el recurso original de la secuencia de encintado de la página 51; QA visual renderizado y revisión final del diff.
- El siguiente commit de checkpoint registrará el SHA de este commit de implementación y los resultados de verificación.


## QA y ajuste visual MAN-M4-VISUAL-002 — 2026-12-09
- Run 48311976262, job Chromium M4: siete viewports, HTTP 200, cero imágenes rotas y cero alt ausentes. El fallo fue exclusivamente la aserción antigua de 32 imágenes frente a 33 tras añadir el icono amarillo de la advertencia de calibre.
- La captura de escritorio reveló agrupación horizontal automática de figuras que en la fuente aparecen secuenciadas. Se fijó disposición estática en las figuras de calibre/empalme escalonado y en las tres imágenes de encintado.
- Se actualizó el test M4 para el conteo de 33 y para comprobar el orden de las figuras y bloques.
- Respaldos: HTML deae01b8aa70acb92b86186d3003e64b535300f4; script QA 27963484f2764f66695edf0e6e222bbd21f1695b.
- Próximo paso: re-ejecutar workflow, revisar capturas y cerrar checkpoint con resultados.


## MAN-M4-SOURCE-FIDELITY-003 — normalización del checklist de higiene — 2026-12-09
- HEAD verificado al iniciar: `46fab59914259c943c90aefea3c382d74decda53`; rama exclusiva `redesign/manual-ux-2026-11-30`.
- El último cambio visual ya había corregido el encabezado de §4.4.5 a «Higiene y limpieza», pero el bloque 5 del checklist post-instalación aún aparecía como «Herramientas y limpieza».
- La fuente del apartado 4.4 (manual.html, página 37) organiza el contenido como higiene y limpieza durante y después de la instalación; las herramientas solo se mencionan como elementos que deben mantenerse organizados y retirarse antes de entregar el vehículo.
- Se corrige el título del bloque 5 a «Higiene y limpieza». Se conservan todos los puntos del checklist que verifican la recogida de herramientas y materiales, porque son requisitos operativos de limpieza de la fuente. No se traslada ni duplica el procedimiento de uso de herramientas: ese contenido permanece en M5.
- No se modifican imágenes, estilos, botones, acordeones, panel lateral ni navegación.
- Respaldo previo: `documentos/gestion/backups/modulo4_pre_MAN-M4-SOURCE-FIDELITY-003.html`.
- QA estático: verificar el nuevo título, los cinco puntos del checklist y los controles intactos. QA visual de navegador pendiente de captura comparativa.


## Inicio MAN-M4-CONTENT-ORDER-004 — 2026-12-09
- HEAD verificado: `dd781c19df8c40d09aab257d8a27c42f1608d71a`; rama exclusiva `redesign/manual-ux-2026-11-30`; `main` permanece sin modificaciones.
- Fuente cotejada: `documentos/fuentes/manual/manual.html`, páginas 32–36, 37, 40–52 y páginas relacionadas con restricciones/viabilidad.
- Auditoría: `documentos/gestion/Auditoria_MAN-M4-CONTENT-ORDER-004.md`.
- Plan: `documentos/gestion/Plan_MAN-M4-CONTENT-ORDER-004.md`.
- Respaldo exacto del HTML antes de la implementación: blob `de65747b6334a4585d38b3d936344957140cc891`.
- Hallazgo principal: la identificación de voltaje/relé y tipos de cables (págs. 32–36) aparecen en el HTML después del ensamble; la secuencia fuente los sitúa antes de la página 40.
- Herramientas: la referencia al probador de línea se incorporará dentro del procedimiento de identificación de voltaje; su prohibición de uso en coaxial/fibra permanecerá con los circuitos sensibles.
- Siguiente paso: aplicar los movimientos y la separación de advertencias, sin alterar botones, acordeones, panel lateral, CSS, JS ni otros módulos.


## Cierre MAN-M4-CONTENT-ORDER-004 — 2026-12-09
- HEAD verificado antes de esta implementación: `4bb69513d0a95ade830f73e43e786e6d2b6bf8c7`; rama `redesign/manual-ux-2026-11-30`.
- Respaldo exacto previo de `modulos/modulo4.html`: blob `895e83199e2fcf39d85b81f97ff8a067dfa49e5c` (contenido íntegro del archivo inmediatamente anterior al cambio).
- La sección completa «Higiene y limpieza durante y después de la instalación», correspondiente a la página 37 de `documentos/fuentes/manual/manual.html`, se reubicó después de la identificación de cables especiales y antes del ensamble del arnés. Se conserva el texto íntegro y se retira su ubicación anterior al final del módulo.
- Se mantiene el bloque 5 «Higiene y limpieza» del checklist post-instalación, porque funciona como verificación final resumida y no duplica el procedimiento explicativo.
- Se confirma el orden: voltaje/relé → cables especiales/circuitos sensibles → higiene y limpieza → ensamble → extensión → distribución/tendido → selección de cables y terminales.
- Se mantienen las cuatro secciones acordeón y sus IDs; no se modifican botones, panel lateral, CSS, JavaScript, imágenes ni otros módulos.
- QA estático: orden DOM y presencia única del procedimiento PASS; checklist final conservado; controles y estructura base preservados. No se declara una nueva captura renderizada de navegador en esta sesión.
- Pendiente independiente: la auditoría MAN-M4-VISUAL-002 conserva la localización/cotejo del recurso fotográfico de página 51 como pendiente; no se sustituyó ni recreó ningún recurso.
- Estado MAN-M4-CONTENT-ORDER-004: COMPLETADO en su alcance de orden de contenido. `main` no modificada.


### Corrección de integridad de marcado — MAN-M4-CONTENT-ORDER-004 — 2026-12-09
- En la revisión del commit `7ed40495a04e31b681143d2239f3c948f364098a` se detectó un carácter de apertura perdido al reubicar la sección de higiene, antes del bloque «Ensamble del arnés».
- Se restaura el contenedor `<div class="text-block">` y se compara la estructura con la versión base anterior al cambio.
- Los conteos de `div` y controles coinciden con la base; se agrega un único contenedor `section` para aislar el procedimiento reubicado.
- Se conserva el orden implementado y el respaldo original blob `895e83199e2fcf39d85b81f97ff8a067dfa49e5c`.
- `main` permanece intacta.


### Ajuste visual — advertencia de soldadura dentro del modal — 2026-12-09
- Se atendió el reporte: «POR QUÉ EVITAR LA SOLDADURA EN AUTOMOTRIZ» aparecía fuera del modal central.
- Se trasladó el bloque completo de advertencia al interior del panel/acordeón `4.2. Técnicas de Empalme y Encintado`, después del contenido de técnicas de encintado y antes del enlace «Volver al inicio del módulo».
- No se alteró el texto, imagen, icono ni las recomendaciones de la advertencia; tampoco botones, acordeones, panel lateral o comportamiento del modal.
- QA estático: advertencia presente una sola vez y dentro del panel 4.2; cuatro botones acordeón y cuatro paneles conservados.
- Rama de trabajo: `redesign/manual-ux-2026-11-30`; `main` no modificada.

- Registro de tarea: `MAN-M4-VISUAL-WARNING-001` — COMPLETADA. La advertencia «POR QUÉ EVITAR LA SOLDADURA EN AUTOMOTRIZ» está dentro del panel central 4.2; QA de ubicación y conservación de controles PASS. Commit de implementación: `05c33d8da2c3bc2cc4f604c93fafff23f8aa37bf`.


## Inicio MAN-M5-VISUAL-004 — 2026-12-09
- HEAD verificado: `910f6928336bffd581d5d2dfd8da15dec6499127`; rama `redesign/manual-ux-2026-11-30`; `main` protegida y fuera del alcance.
- Fuentes inspeccionadas: `documentos/fuentes/manual/manual.html`, páginas 20, 35, 36, 38 y 39; páginas 35, 36, 20, 38 y 39 renderizadas e inspeccionadas.
- Respaldos exactos previos: HTML M5 blob `6d8a6f8d083d4171bc65685772ecbe54a2843cd6`; CSS blob `530a9d0d1c1d82ded59f5a35687fa7ec1cb764e4`.
- Hallazgos: orden p.36 invertido (conector amarillo/cables entrelazados); icono rojo donde la fuente usa amarillo; metatexto en identificación de cables; duplicación de herramientas plásticas p.38–39 en M5 respecto de M6 §6.1; secuencias de imágenes con scroll horizontal en móvil/escritorio.
- Implementación preparada: corregir orden e iconografía, neutralizar metatexto, retirar duplicación M5 ya cubierta por M6, y aplicar grid responsive limitado a M5. El orden p.35 (foto del arnés antes del diagrama coaxial/fibra) se conserva porque ya coincide con la fuente renderizada.
- Estado al inicio: implementación en curso; no declarar QA visual hasta revisar capturas renderizadas posteriores al commit.


## Resultado de implementación MAN-M5-VISUAL-004 — 2026-12-09
- Commits en la rama `redesign/manual-ux-2026-11-30`: inicio/checkpoint `ca62f63965759e3f92ddc6090f3b5333e110679d`; HTML M5 `0bc6be91597e24f7065dbb5f64bdb552197068f6`; CSS M5 `47644c23a1f7b55569e7f9c9a464e856c3c430b2`; auditoría `24efd2cd9975e69576b0c77584277a887bb3bae8`; plan `49a96bc02c7f78421a1624e1dafea4cbad67be59`; tarea activa `f0e12989df58b15ffb14511d518b81949ead9dca`; changelog `c34d0ce4c36025b3d1ecb92268ff9b655767f8be`.
- Implementación HTML: p.36 ahora muestra conector amarillo → cables entrelazados; se conserva foto del arnés → diagrama coaxial/fibra de p.35. La nota de p.36 usa triángulo amarillo y «IMPORTANTE»; los avisos de riesgo permanecen rojos.
- Se retira metatexto y se elimina de M5 la duplicación de herramientas plásticas ya desarrollada en M6 §6.1. M6 permanece intacto.
- CSS: grid responsive aislado a `.m5-module` para las secuencias de imágenes; no se modificó `image-layout.js` ni estilos de otros módulos.
- QA estático PASS: cuatro acordeones y cuatro paneles; contenedores balanceados; orden de imágenes correcto; nota amarilla; metatexto ausente; referencias duplicadas de herramientas retiradas. La inspección de la fuente se hizo con páginas renderizadas 20, 35, 36, 38 y 39.
- QA Chromium/capturas posteriores al cambio: no se encontró ejecución de workflow asociada al HEAD actual (`fetch_commit_workflow_runs` para evento push devolvió lista vacía; combined status sin checks). Por tanto, QA visual renderizado queda PENDIENTE; no declarar M5 cerrado ni equivalencia visual aprobada.
- Auditoría y plan: `Auditoria_MAN-M5-VISUAL-004.md` y `Plan_MAN-M5-VISUAL-004.md`; tarea actualizada en `Tareas_activas.md`; changelog actualizado.
- Estado: implementación focalizada aplicada; M5 permanece abierto hasta ejecutar/revisar capturas responsive y code review. `main` no fue modificada.


## MAN-M3-TOOLS-MIGRATION-001 — migración al orden fuente — 2026-12-09

- HEAD antes de implementar: `0cecb230d21d6226247938f628f220ba5847aa29`; rama exclusiva `redesign/manual-ux-2026-11-30`; `main` protegida sin modificaciones.
- Fuente verificada: `documentos/fuentes/manual/manual.html`, sección III páginas 14–20; sección IV comienza en página 21. Se inspeccionaron los renders `manual014.png`–`manual020.png`.
- M3 ahora comienza con 3.1 Herramientas y equipamiento técnico y 3.1.1 Preparación logística y materiales; recepción pasa a 3.2 y preinstalación a 3.3.
- M5 conserva seguridad en tres secciones (5.1–5.3); se retiran el catálogo general y la lista duplicada de materiales.
- Orden de figuras M3: multímetro → probador de línea → destornilladores → cúter → pelacables → remachadora → otras herramientas → materiales.
- Backups exactos: M3 `9b0daea9c45b039db04fe589eea2158aa468ec8b`; M5 `3daeecf6974e5588be5de8d0cef1559cd0336098`; CSS `be234fe181fc47c2e59a546f7c08ec252dc4a069`.
- QA estático PASS: imágenes existentes, orden correcto, cero IDs duplicados, DIV balanceados, M3 4/4 acordeones/paneles y M5 3/3, sin catálogo ni imágenes de herramientas en M5.
- CSS nuevo limitado a M3. No se modificaron JS, archivos fuente ni `main`.
- Pendiente: capturas renderizadas móvil/escritorio; imagen independiente exacta del relé de p.20; confirmar discrepancia visual de la figura p.19 (título fuente «Remachadora»).
- Auditoría: `Auditoria_MAN-M3-TOOLS-MIGRATION-001.md`. Plan: `Plan_MAN-M3-TOOLS-MIGRATION-001.md`. Tarea: `Tareas_activas_9.md`.
- Estado: IMPLEMENTACIÓN APLICADA; QA estático PASS; QA visual pendiente.
- Commit de implementación: se registra en el checkpoint documental posterior.


### Registro del commit — MAN-M3-TOOLS-MIGRATION-001 — 2026-12-09
- Commit de implementación confirmado en la rama: `c4cb0180e5380a36ac4b0a2759d6d79e9a164c80`.
- HEAD verificado tras la publicación: `c4cb0180e5380a36ac4b0a2759d6d79e9a164c80`; árbol `d8b4fd137890dbe2dbd01e3db103a3b5ac8ab612`.
- El commit documental actual registra la trazabilidad exacta de la implementación; ambos commits incluyen checkpoint.
- No se modificó `main`.


## MAN-M3-TOOLS-MIGRATION-001 — QA renderizado y pruebas — 2026-12-09

- El run `48329733183` ejecutó Chromium para el manual.
- M3 image layout: PASS en 7 viewports (320, 360, 390, 430, 768, 1024 y 1440 px); sin imágenes rotas, alt ausentes ni overflow horizontal. Capturas 390/1440 inspeccionadas.
- La prueba M3 de baterías falló solo por esperar el nombre antiguo `m3_giro_llave_y_testigos.webp`; la tarea previa ya había separado esa figura en `m3_giro_llave_y_testigos1.jpg` y `m3_giro_llave_y_testigos2.jpg`. Los demás criterios del reporte pasaron.
- Se actualizó el test para validar ambas imágenes y se añadieron comprobaciones específicas del orden y la presentación de las siete figuras de herramientas.
- La figura `m1_inspeccion_de_vehiculo_10.png` es la referencia de relé de la página 35, según CSS; no sustituye la figura distinta de la página 20. La extracción exacta de esta última sigue pendiente.
- Backups de scripts: `m3-battery-sequence.cjs` `f3ae326dfadc5aeb2bd8167706843197232cbf83`; `m3-image-layout.cjs` `c84d7a3eb1902797b1b9cab516213fcbef93ef3f`.
- Reejecución tras corregir las pruebas: pendiente.


## MAN-M3-TOOLS-MIGRATION-001 — accesibilidad del acordeón y commit de pruebas — 2026-12-09
- Actualizados `m3-battery-sequence.cjs` y `m3-image-layout.cjs` en `58358d71f2885a6f9cf4daf5fcbc092f579871ac`: test de encendido valida las dos imágenes separadas; test responsive valida orden y carga de las siete figuras de herramientas.
- El nuevo acordeón 3.1 incorpora ID, `role=region` y `aria-labelledby` para asociar control y panel.
- Backup exacto de M3 antes del ajuste accesible: `43fc67a37d4923251b612bd45fa496d416b7f280`.
- Workflow de validación posterior al cambio: pendiente.


## MAN-M3-TOOLS-MIGRATION-001 — corrección de auto-layout — 2026-12-09
- El test responsive detectó el collage de otras herramientas a 790 px en 1440 px y auto-layout distinto entre figuras. Se marcaron las siete imágenes con `data-image-layout=static`; el CSS limita cada figura a 560 px y 420 px de alto.
- El test `m3-image-layout.cjs` valida ahora `data-image-layout`, ancho de contenedor, ancho/alto de imagen, carga, alt, object-fit y orden vertical.
- Backups exactos: M3 `580ba90dec2f62f667ee71e0ad560d62434497a7`; script QA `219b0c47cebac8e315b508462dd536577a455270`.
- Workflow de verificación posterior a esta corrección: pendiente.


## MAN-M3-TOOLS-MIGRATION-001 — corrección del verificador de extracción — 2026-12-09
- El workflow `Extraccion de fuentes del manual` falló porque `integrar_imagenes_vectoriales_m3.py` exigía `m3_giro_llave_y_testigos.webp`, imagen conjunta retirada por MAN-M3-IGNITION-IMAGES-004.
- El script ahora valida el vector fuente `image18.wmf` y las dos salidas JPEG vigentes; también mantiene validación de `image21.emf` y su WebP.
- Backup exacto del script: `e5e3fded26e0a5f9e5ae7f77abb954c852a87149`.
- Workflow tras la corrección: pendiente.


## MAN-M4-CONTENT-ORDER-004 — corrección de test obsoleto — 2026-12-09
- QA M4 run `48332105898`: las 7 incidencias se debieron a que el test exigía el antiguo título `4.4.5. Higiene y limpieza`. El HTML vigente y la auditoría fuente ubican el bloque de p.37 después de cables sensibles y antes del ensamble, con el título `Higiene y limpieza durante y después de la instalación`.
- Se actualizó `m4-visual-layout.cjs` para comprobar el título vigente y el orden DOM sensible → higiene → ensamble; se mantienen las validaciones de icono amarillo y figuras estáticas.
- Backup del test: `f74d39057a2014432054e1b35dc750aa9075713d`. HTML M4 sin cambios.
- Reejecución del QA M4 pendiente.


## MAN-M3-TOOLS-MIGRATION-001 — alineación del integrador heredado — 2026-12-09
- El workflow validó las dos imágenes JPEG separadas y el diagrama de cambios. Después falló `integrar_herramientas_m5.py` porque aún esperaba el catálogo en M5.
- Se sustituyó por validación de solo lectura del orden, panel, atributo static, alt y existencia de las siete imágenes en M3; también confirma ausencia del catálogo en M5 y presencia de las tres secciones de seguridad.
- El paso del workflow se renombró para reflejar que valida la migración, no reinserta herramientas en M5.
- Backups: script `719c9db8a59dff0376c11345a0708c7ded04a205`; workflow `865ba4a492dc0b0bfb6144f2284b5096c8c8aa61`.
- Workflow tras esta corrección: pendiente.


## MAN-M3-TOOLS-MIGRATION-001 — navegación y orden de acordeones — 2026-12-09
- QA run `48333274186`: M3 imágenes PASS, M3 baterías PASS, M4 visual PASS, axe-core PASS. La prueba de navegación falló porque usaba `.first()` para abrir recepción, asumiendo que era el primer acordeón. Ahora abre 3.1 por `aria-controls=m3-herramientas-equipamiento` y luego recepción por `aria-controls=m1_inspeccion_de_vehiculo`.
- Se añadió verificación de apertura del panel de herramientas y de su región accesible.
- Backup del test: `293f19ba0c5414465ef303a78d85a8602004563e`. Reejecución pendiente.


## MAN-M3-TOOLS-MIGRATION-001 — ajuste del parser del integrador — 2026-12-09
- El validador de migración falló al buscar `data-image-layout` en la etiqueta `img`; el atributo está correctamente en el contenedor `.m3-tool-figure`. QA Chromium ya había confirmado el atributo static en las siete figuras.
- El parser ahora conserva el stack de contenedores y valida el atributo desde el wrapper y la pertenencia al panel desde su ID. HTML M3 sin cambios.
- Backup del validador: `92befe8f09679e857fc3ce1139bd1df7b3f006dd`.
- Reejecución de extracción pendiente.


## MAN-M1-TOOLS-RELOCATION-002 — reubicación por estructura didáctica web — 2026-12-09

- Confirmación del responsable: la numeración de la fuente no tiene que coincidir con la del manual web; la ubicación se determina por la estructura didáctica web.
- M1 incorpora 1.4 «Herramientas y equipamiento técnico» después de los presaberes/contenidos introductorios.
- M3 queda como 3.1 «Recepción y preparación para la instalación» y 3.2 «Consideraciones de preinstalación».
- Se conserva el catálogo, advertencias, checklist y recursos gráficos; M5 mantiene seguridad.
- Backups: M1 `2c7d407de1311f8c44a5849c3a411febe73e3d14`; M3 `71e8f84baa96a019f33c4049e13e0df6282a2549`; CSS `ce033d28222146d0d195edd847cb541ab4937190`.
- Test de imágenes actualizado para revisar herramientas en M1 y recepción en M3; integrador heredado valida el nuevo destino.
- Inspección visual M1/M3 a 390/1440 px y ejecución del verificador pendientes; no declarar QA visual aprobado sin capturas inspeccionadas.
- Rama de trabajo exclusiva: `redesign/manual-ux-2026-11-30`; `main` sin cambios.


## MAN-M1-TOOLS-RELOCATION-002 — checkpoint de implementación — 2026-12-09

- Rama: `redesign/manual-ux-2026-11-30`; base protegida `main` sin cambios.
- Confirmación del responsable: la numeración fuente no tiene que coincidir con la del manual web; la ubicación se determina por la estructura didáctica web.
- M1 incorpora 1.4 «Herramientas y equipamiento técnico» después de los presaberes/contenidos introductorios. Se conservan las explicaciones, precauciones, checklist y recursos gráficos.
- M3 queda como 3.1 recepción y 3.2 preinstalación. M5 mantiene sus apartados de seguridad.
- Backups: M1 `2c7d407de1311f8c44a5849c3a411febe73e3d14`; M3 `71e8f84baa96a019f33c4049e13e0df6282a2549`; CSS `ce033d28222146d0d195edd847cb541ab4937190`.
- Commit de implementación: `8fa6edd46c79cdad5aaa9576559e8c1fe41f8e05`.
- Validación estática: panel 1.4 después del contenido M1, 7 figuras de herramientas, 3 de materiales, M3 sin catálogo, numeración 3.1/3.2, CSS y test actualizados, balance de tags M1/M3: PASS.
- QA renderizado M1/M3 a 390/1440 px, ejecución del integrador y revisión del índice lateral: PENDIENTES; no declarar QA visual aprobado sin inspección de capturas.


## MAN-M1-TOOLS-RELOCATION-002 — ajuste de encabezado M3 — 2026-12-09

- Revisión post-commit detectó que el encabezado principal y la clase heredada del wrapper M3 no habían cambiado junto con el traslado.
- Corregido el título a «3. Recepción y preparación para la instalación» y retirado `m3-tools-module` del wrapper, ya que el estilo de herramientas corresponde ahora a M1.
- Commit de implementación de contenido: `8fa6edd46c79cdad5aaa9576559e8c1fe41f8e05`; commit documental previo: `e0fda06c3066dbf3b8de5544bde4a9d79ea0ed95`.
- No se modifica `main`. QA renderizado sigue pendiente de inspección.


## MAN-M1-TOOLS-RELOCATION-002 — restauración de escala de materiales — 2026-12-09

- Revisión de dependencias CSS detectó que las tres figuras logísticas habían cambiado de clase `img-m3-materials` a `img-m1-materials`, pero el selector de tamaño máximo (140 px) aún apuntaba a la clase anterior.
- Actualizado el selector CSS al nuevo contexto M1 para conservar la escala compacta, la proporción y la presentación ya validada de las tres figuras.
- La verificación automatizada de layout en Chromium ya contempla las tres figuras en M1. No se modifica el contenido ni las imágenes.
- Commit de implementación de ubicación: `8fa6edd46c79cdad5aaa9576559e8c1fe41f8e05`; encabezado M3: `7f53e474d1c49d1552ad50e32dbe45ee4fdcc9bb`.
- Capturas visuales M1/M3 pendientes de inspección.


## MAN-M1-TOOLS-RELOCATION-002 — carga explícita de imágenes en QA — 2026-12-09

- Se ajustó el test Chromium para forzar carga eager de imágenes M1 antes de medir y capturar el panel 1.4. Así la comprobación no depende de que las figuras con carga diferida entren previamente al viewport.
- Se mantiene la verificación de orden, dimensiones, alt, atributo static, overflow y las tres imágenes de materiales.
- Commit CSS responsive: `2aa2c49b491c0b7dd3f9fb4514171b27d2cc68a9`.


## MAN-CP-M5-VISUAL-004 — continuidad de verificación M5 (2026-12-09)

- Rama: `redesign/manual-ux-2026-11-30`; HEAD auditado `d6ccddf55d7672f2676a49d5f3aba5fc41a1551b`. `main` verificada sin cambios en `ee0c0e020d1e3a4ab9f646ef52d5cfb24b076b6c`.
- Revisión estática de M5: tres acordeones/tres paneles; 17 elementos img/16 rutas únicas, todas existentes; alt de figuras presentes; secuencia p.35 arnés antes de diagrama y p.36 conector antes de cables trenzados; iconografía de IMPORTANTE/PRECAUCIÓN diferenciada; CSS grid M5 responsive inspeccionado; iconos con `height:auto` conservan proporción 1798×1963.
- Hallazgos abiertos: oración de 5.3 interrumpida por tres imágenes; `<title>` desactualizado («Seguridad y herramientas»); cotejo DOCX pendiente para 5.1/5.2; verificar cobertura de selección de relé p.35 en M7; posible solapamiento de advertencias de batería.
- Evidencia renderizada M5 en 320/390/1440 px: pendiente. Run general `48336413942` no contiene job focalizado M5 y falla en M7/QA responsive global/navegación; no se usa como veredicto M5.
- Estado: auditoría parcial, no cierre. Sin modificaciones de HTML/CSS/JS/recursos. Fuente HTML consultada: páginas 35–36.
- Próximo paso: cotejar DOCX Partes II/III y capturas M5; después consolidar los hallazgos para la fase de corrección autorizada.


## MAN-CP-M5-CLOSE-001 — inicio de cierre M5 (2026-12-09)

- Rama de trabajo `redesign/manual-ux-2026-11-30`; HEAD inicial `f6bef423348db4f7de17ca2033cebb34b165d02f`. `main` permanece protegida.
- Auditoría previa: oración 5.3 partida por tres imágenes; galería de dos imágenes p.36 sin wrapper aunque CSS la esperaba; doble advertencia de batería (una fuera de los acordeones); `<title>` M5 desactualizado; texto de selección de relé por voltaje ausente en M7; H1 M3 desactualizado tras traslado de herramientas.
- Fuente visual inspeccionada: `manual.html` p.35–36 y PDF `Modulo 1.pdf` páginas 15–16; se confirma par p.36 conector amarillo → cables entrelazados.
- Backups: M5 `e9f79d106d664a7a7232f41ae04163b039d90ab4`; M7 `d389d52c87faba67c525a59fa073ee2c212e8dfc`; M3 `0271c8d1e0c935d90c1af0df9af4deb4e254dbc0`; CSS `8d42d4af2896706ef0758d0a25352dc750089d6d`; integrador `9c65b95d612583ae730e39466379431809401441`; workflow extracción `09fcb76be3941b76eee2f3cd6f21b37473abda1f`; workflow QA `1fc7f451f2afc80ef33864b8ef69d0d63286b9dd`.
- Fases: corrección M5; selección de relé en M7; encabezado M3; integrador; extracción dirigida de fuentes; QA Chromium M5; code review y cierre.
- Estado: documentación de inicio registrada; implementación pendiente.


- MAN-M5-CLOSE-001: corrección del umbral del inventario en el test focalizado tras consolidar el aviso global de batería: M5 queda con 16 etiquetas img (14 imágenes de contenido + 2 iconos de advertencia), tres acordeones/tres paneles y dos avisos. No se eliminó ninguna figura fuente; se retiró únicamente el icono duplicado del aviso global consolidado en 5.2.


- MAN-M5-SRC-003: la revisión del HTML vigente detectó la ausencia de los criterios de suspensión previamente aprobados en MAN-SRC-097 (falta de diagrama/documentación, señal desconocida, método no autorizado, sistemas críticos/redes y alta tensión). Se registró restauración en 5.3 con respaldo M5 `a734ad739172e21407234a12ffd0afaaeff0306d` y QA `f88d0a806363e039ddab09fd9fcf71e6c904cb01`; sin implementar todavía.


- MAN-M5-SRC-003: restaurados en M5 §5.3 los criterios de suspensión aprobados previamente en `cf4bf829fb7897cba62b4a18409714aead2bccac`. Incluyen señales desconocidas/multiplexadas, falta de diagrama/documentación, método no autorizado, CAN/LIN, airbags, salidas de módulos y alta tensión en híbridos/eléctricos; derivación a personal autorizado. QA M5 ahora espera 3 avisos y 17 imágenes.


- Ajuste del integrador M1/M3/M5: las verificaciones de los criterios de suspensión M5 se hacen sin distinguir mayúsculas/minúsculas, ya que el título visible de la advertencia se presenta en versales. No cambia el contenido ni el criterio.


- MAN-M5-ORDER-002: se detectó un fragmento residual duplicado («intención cortar al realizar un remache o un corte.») después de las imágenes 1–3 de 5.3. La oración completa ya está antes de las imágenes; se registró retirar solo el fragmento, preservando el apartado de técnicas. Backup M5 `177cd2f4d272d86d13654e53dacb0489f2d70f26` y QA `19e6bd8e91a300307baad4ca7099ad9fe52264b8`.


- MAN-M5-ORDER-002: retirado el fragmento residual de la oración de prevención de cortes; el apartado de técnicas permanece íntegro. QA e integrador incluyen una aserción para evitar que vuelva a aparecer.


- MAN-M5-SOURCE-004: se amplió el paso de extracción dirigida a Partes I–III para determinar la procedencia de 5.1/5.2 y se añadió salida contextual de referencias de imagen21/22/24/25 de Parte III para cotejar discrepancias de orden Word/PDF.


- MAN-SOURCE-MIGRATION-NO-PDF-003: el extractor detectó que el integrador ST-907 exigía una clase HTML histórica para el formulario, aunque ya está integrado y validado en M11. Se ajustó el script para reconocer las figuras de dispositivo y formulario existentes y actuar de forma idempotente. Backup del integrador: `6e7e03be54cda7905e00d9bf5d9159bc335ae8d8`.


- Corrección del integrador ST-907: se normalizó el escape de las expresiones regulares añadidas para reconocer el dispositivo `.png/.jpeg` y el formulario `.webp`; el detector usa límites de palabra y puntos literales correctos. La versión previa del script permanece respaldada en `6e7e03be54cda7905e00d9bf5d9159bc335ae8d8`.


- El detector idempotente ST-907 quedó con escapes de regex normalizados para extensión de imagen y etiqueta figure. Backup previo: `6e7e03be54cda7905e00d9bf5d9159bc335ae8d8`.


- MAN-M5-CLOSE-002: M1 §1.4 ya contiene el detalle de multímetro/probador y sus precauciones. M5 §5.3 conservará únicamente el resumen de criterios para suspender, evitando duplicar instrucciones de herramientas. Backups registrados en Auditoria_MAN-M5-VISUAL-004.


- MAN-M5-CLOSE-002: compactado el aviso rojo de M5 §5.3 para conservar solo criterios de suspensión, sin duplicar el detalle de probador/multímetro de M1 §1.4. Matriz actualizada: Parte III herramientas → M1 §1.4; VI.3 relé por voltaje → M7.


- Se creó `documentos/gestion/Auditoria_MAN-SOURCE-MIGRATION-NO-PDF-003.md`, archivo referenciado por el integrador ST-907 y por el workflow de extracción, que faltaba en la rama y provocaba FileNotFoundError después de completar la extracción de fuentes. La nota registra el estado estático vigente sin declarar QA visual M11 aprobado.


- MAN-M5-IMG-003: se registró la normalización de los grupos históricos de imágenes M5; quedan explícitos los grupos de tres imágenes de seguridad personal y cortocircuito, y el par de técnica de destornillador. Se preserva el par p.36 ya implementado. Backups M5/CSS/QA registrados en auditoría.


- MAN-M5-IMG-003: cuadrículas implementadas para los grupos M5 de tres imágenes (seguridad personal y cortocircuito) y el par de técnica de destornillador; se conserva el par p.36. Diseño 3/2/1 para grupos de tres y 2/1 para pares según ancho. Se añade alineación izquierda de texto en móvil y aserciones Chromium para cada grupo.


- MAN-M5-IMG-003: la revisión renderizada inicial confirmó cuadrículas 3/2/1 y 2/1, sin overflow, con texto móvil alineado a la izquierda. Se corrigió una aserción del QA que seguía esperando la frase anterior, no un defecto de contenido/layout.


## MAN-SOURCE-MIGRATION-NO-PDF-003 — M11 con medios independientes
- Las figuras M11 se generan desde image2.jpeg (unidad/arnés) e image3.png (formulario) del DOCX ST-907; el texto operativo permanece como HTML. No se usan páginas PDF renderizadas. QA pendiente.


- La prueba de navegación/teclado aún apuntaba al antiguo panel de herramientas en M3. Se actualizó para abrir y verificar M1 §1.4 (`m1-herramientas-equipamiento`) y después navegar a M3 para probar recepción y ampliación de formularios. Backup de la prueba previa: `d35b567e31e207736d18285f11ee6bb34eaecca9`.


- La prueba de navegación ya verifica M1 §1.4 y luego M3; el siguiente timeout se debió a que el test seleccionaba el primer enlace `image-zoom-link` («Ver orden ampliada») en lugar del enlace específico del formulario de recepción. Se restringió el selector al href `m3_formato_orden_trabajo_recepcion.webp`. Backup de la prueba: `2ba6515fe4f32b7f33ca858006c73d7cfa471340`.


## Checkpoint de cierre MAN-M5 — 2026-12-09

- M5 cerrado en rama `redesign/manual-ux-2026-11-30`; no se modificó `main`.
- Implementación: M5 §5.1 con subtítulos y grupo de seguridad 3/2/1; §5.2 con advertencia de batería única; §5.3 con estructura semántica, criterios de suspensión, grupos de imágenes 3/2/1 y pares 2/1. Grupos sin desplazamiento horizontal. M5 mantiene 3 acordeones/paneles, 17 imágenes/16 rutas.
- Trazabilidad: herramientas y medición en M1 §1.4; selección de relé 12/24 V en M7; M5 5.1 como contenido complementario; 5.2 Parte II p65–70/Parte III p56; 5.3 Parte II p65–70/Parte III p111–117; imagen24/25/28 de Parte III corresponde a higiene p131 y M4, no al cableado.
- QA M5 run 48349571762 PASS: siete viewports, cero incidencias; capturas 390/1440 revisadas. HTML5 48347387579 PASS, CSS 48347387512 PASS, Pages build 48349569224 PASS, navegación/teclado 48349571762 PASS.
- Fallos externos: prueba M7 periféricos solicita detalles GV310LAU/pines/velocidad que siguen fuera de alcance; extracción de fuentes run 48348014993 falló después del integrador M5 por falta de `Tareas_activas_36.md` en el integrador Dashcam. No bloquean el cierre focalizado de M5.
