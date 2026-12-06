# Tareas activas — continuación 36

Repositorio: infogpstech/Manual  
Rama: `redesign/manual-ux-2026-11-30`  
Base protegida: `main` (NO MODIFICAR).

## MAN-WORD-MIGRATION-002-GV58LAU-VOLTAGE-001 — Parte I a M2
- **Estado:** MIGRACIÓN TEXTUAL IMPLEMENTADA; inspección visual y validación OEM pendientes.
- **Fuente:** `documentos/fuentes/Manual Borrador_parte I.docx`, blob `49f85292df0ae2eabe6e7ec538f9025ef462ce84`; tabla 4 del apartado GV58LAU, extracción run `47522657129`, artifact `15933674195`.
- **Hallazgo:** M2 ya enumeraba blanco/ignición, rojo/positivo, negro/negativo, naranja/pánico, amarillo/apertura y verde/bloqueo; faltaba el rango 8–32 V que la tabla fuente asocia al positivo rojo.
- **Implementación:** se añade el rango al elemento «Rojo» en M2, limitado al bloque GV58LAU y acompañado de confirmación obligatoria en etiqueta/ficha técnica de la revisión exacta.
- **Ambigüedad de origen:** el párrafo 373 introduce la tabla como «GV50Lau», mientras el encabezado/contexto identifica GV58LAU. Se conserva la discrepancia y no se presume equivalencia.
- **Respaldo exacto:** blob previo de M2 `0273c2f491102fe0b8b45c172f0004f8bc6d76e1`.
- **Auditoría:** `Auditoria_MAN-WORD-MIGRATION-002-GV58LAU-VOLTAGE-001.md`; **Plan:** `Plan_MAN-WORD-MIGRATION-002-GV58LAU-VOLTAGE-001.md`.
- **Code Review:** focalizado, sin bloqueantes; una frase en un único elemento de lista.
- **Pendiente:** inspección visual móvil/escritorio y confirmación OEM del rango para la revisión física; no se declara prueba práctica.


## MAN-WORD-MIGRATION-002-PARTEII-V6-V8-TEXTO-001 — conciliación textual
- **Estado:** COBERTURA TEXTUAL CONFIRMADA; cotejo visual pendiente.
- Fuente: Parte II DOCX, párrafos 248–259; run `47522657129`, artifact `15933674195`.
- Destino: M3, bloque de testigos del tablero/funciones eléctricas anterior a §3.1.7.
- V.6: siete categorías de testigos y registro de los que persisten tras el arranque ya están en M3.
- V.7: revisar componentes eléctricos, comunicar anomalías y registrarlas ya está en M3.
- V.8: revisar funciones disponibles y registrar anomalías ya está en M3.
- Medios fuente: image25/image26 y grupos duplicados image27=image29, image28=image30. Hashes y tamaños registrados en la auditoría.
- Auditoría/plan: `Auditoria_MAN-WORD-MIGRATION-002-PARTEII-V6-V8-TEXTO-001.md` / `Plan_MAN-WORD-MIGRATION-002-PARTEII-V6-V8-TEXTO-001.md`.
- **Siguiente:** cotejar visualmente los originales contra los recursos M3; no añadir texto redundante ni duplicar imágenes.



## MAN-ELECTRICAL-CONTENT-102-PARTEII-V5-IMG-001 — revisión estática y cotejo primario pendiente
- **Estado:** revisión estática del destino M3 completada; cotejo visual de image18–image24 pendiente.
- M3 §3.1.6 ya contempla freno de estacionamiento, P/neutral, llave mecánica START, Smart Key según fabricante, freno/embrague cuando corresponda y registro de testigos persistentes.
- Se detectó una diferencia con la diapositiva 8 de una presentación derivada: esta muestra una secuencia Smart Key concreta. No es fuente primaria y no autoriza cambiar el procedimiento vigente.
- No reintentar GitHub Actions; las ejecuciones previas fallaron antes de crear jobs. Obtener DOCX localmente, extraer siete medios y verificar sus hashes.
- Auditoría/plan: `Auditoria_MAN-ELECTRICAL-CONTENT-102-PARTEII-V5-IMG-001.md` / `Plan_MAN-ELECTRICAL-CONTENT-102-PARTEII-V5-IMG-001.md`.


## MAN-WORD-MIGRATION-002-PARTEII-V6-V8-TEXTO-001 — contraste visual secundario
- **Estado:** cobertura textual confirmada y revisión temática de la presentación derivada completada; paridad visual primaria pendiente.
- Diapositivas 9–10 revisadas: los grupos de testigos y funciones tienen correspondencia temática con el texto y los recursos referenciados por M3.
- La presentación derivada no sustituye el DOCX ni permite declarar paridad exacta de image25–image30. Resolver el grupo «Rayo / sistema eléctrico» únicamente con la fuente primaria.
- Siguiente: cotejo binario/visual de los originales DOCX con assets M3 y revisión responsive focalizada.



## MAN-ELECTRICAL-CONTENT-102-PARTEII-V2-IMG-001 — identidad del vehículo / referencia secundaria
- **Estado:** cobertura semántica confirmada; inspección visual secundaria completada; cotejo primario de image15 pendiente.
- La diapositiva 4 de la presentación derivada muestra marca, modelo, color, año, placa y VIN, además de la regla de comparar con el vehículo físico y detener/reportar discrepancias.
- M3 §3.1.6.1 ya cubre los seis campos y exige detener recepción, registrar/reportar y no intervenir hasta confirmar los datos.
- No copiar datos ilustrativos de la diapositiva ni sustituir `m3_identificacion_vehiculo.webp`.
- Auditoría/plan: `Auditoria_MAN-ELECTRICAL-CONTENT-102-PARTEII-V2-IMG-001.md` / `Plan_MAN-ELECTRICAL-CONTENT-102-PARTEII-V2-IMG-001.md`.
- Siguiente: recuperar el PNG original image15, validar hash y cotejarlo gráficamente con el WebP publicado.



## MAN-ELECTRICAL-CONTENT-102-PARTEII-V2-IMG-001 — cotejo visual cerrado
- **Estado:** COTEJO VISUAL PRIMARIO COMPLETADO; Beta responsive/práctica pendiente.
- Artifact selectivo `15950883092`, run `47563230602`; PNG 1,386,998 bytes, 1047 × 1203 px; SHA-256 `3be90545ca18e2fae785c240b3384671308d2721b20f3c1ee37f910ccba312e3`.
- Comparación directa con `m3_identificacion_vehiculo.webp` (blob `95cf1e1c30e5e83c949f73a2da30f256ef61b82c`): seis bloques, textos, iconos, vehículo, marca, regla y distribución coincidentes; no se observan omisiones/añadidos relevantes.
- Los datos de ejemplo de año/placa/VIN se mantienen como ilustrativos.
- Sin cambios productivos. Auditoría/plan actualizados.
- **Siguiente:** continuar V.5 cotejo primario image18–image24; mantener V.6–V.8 en espera de comparación de image25–image30.



## MAN-WORD-MIGRATION-002-PARTEII-V6-V8 — inspección visual secundaria
- **Estado:** recursos M3 12/14/15 contrastados visualmente con presentación derivada; image25 y paridad primaria DOCX pendientes.
- `m1_inspeccion_de_vehiculo_12.png` coincide con la lámina de tablero/mandos de la diapositiva 9.
- `m1_inspeccion_de_vehiculo_14.png` y `m1_inspeccion_de_vehiculo_15.png` corresponden visualmente a los grupos de funciones de la diapositiva 10.
- `m3_testigos_tablero_compacto.webp` no pudo visualizarse por respuesta base64 truncada; no se declara revisada.
- No se declaran cotejados los originales image25–image30 del DOCX. Sin cambios productivos.



## MAN-ELECTRICAL-CONTENT-102-PARTEII-V5-IMG-001 — inspección visual secundaria
- **Estado:** assets M3 §3.1.6 inspeccionados; cotejo de image18–image24 del DOCX primario pendiente.
- Se visualizaron freno de estacionamiento, selector P, palanca manual, giro de llave/testigos, diagrama LOCK/ACC/IGN/START, pedal y botón Start/Stop.
- Los recursos corresponden temáticamente a la secuencia de la presentación derivada. Esta no sustituye el DOCX original ni permite cerrar la fidelidad de los siete medios.
- Se mantiene Smart Key sujeto al fabricante; no se adoptan pulsaciones fijas de la presentación.
- Sin cambios productivos. Auditoría/plan actualizados.



## MAN-IMG-ASSET-TESTIGOS-001 — recurso WebP truncado en M3
- **Estado:** INCIDENCIA CONFIRMADA; reparación pendiente de recuperar el PNG original.
- Archivo afectado: `assets/images/m3_testigos_tablero_compacto.webp`, blob `662b9d5544cebf14fe07e9a6ccd186e1a5241c43`, tamaño 5,817 bytes. La cabecera RIFF/WebP declara 9,044 bytes y el decodificador rechaza el archivo.
- Destino: `modulos/modulo3.html`, bloque de testigos (§3.1.6).
- Fuente primaria: Parte II DOCX `word/media/image25.png`, 148,181 bytes, SHA-256 `e465472c14e16dfd91019d3e76a0aa5ad5bb30ba39c7db5e65540183e3444609`.
- No reemplazar por recorte de presentación secundaria ni por imagen aproximada.
- Auditoría/plan: `Auditoria_MAN-IMG-ASSET-TESTIGOS-001.md` / `Plan_MAN-IMG-ASSET-TESTIGOS-001.md`.
- Siguiente: recuperar image25 original, verificar hash, reconstruir WebP, validar decodificación y revisar M3 móvil/escritorio.



### Actualización de auditoría — etiqueta GV58LAU (2026-12-05)
- La imagen M2 `m1_modelos_de_gps_y_sus_funciones_8.png` muestra rojo/VIN, pero no rango numérico. El rango 8–32 V procede de la tabla textual; la etiqueta no lo confirma por sí sola.
- Se mantiene la advertencia de verificar la ficha técnica de la revisión física exacta. La discrepancia «GV50Lau»/«GV58LAU» sigue abierta.
- Sin cambio productivo; no se declara validación OEM.


## MAN-IMG-ASSET-TESTIGOS-001 — recuperación local del recurso M3 (2026-12-05)
- **Estado:** ARCHIVO RECONSTRUIDO LOCALMENTE; publicación y cotejo primario pendientes.
- Fuente secundaria: `Modulo 1.pdf`, página física 8 / impresa 28, xref125; JPEG 889×377, 36,320 B, SHA-256 `d2638c1b65e617ce9131689da65145745265692b3f38394ec0cca10c33ca931c`.
- WebP generado: 889×377, 20,056 B, SHA-256 `ab7603ac32f8837ac490716fc2358f88b9e1599c8d410ceae2dcca35eb2b4fc2`; decodificación y RIFF PASS. Siete símbolos/rótulos revisados visualmente.
- Blob dañado original conservado: `662b9d5544cebf14fe07e9a6ccd186e1a5241c43`. El nuevo binario aún no está publicado en GitHub; no se afirma reparación productiva.
- HTML M3 sin cambios. DOCX image25 prevalece y queda pendiente de recuperación/cotejo.
- **Siguiente:** publicar el binario, recuperar/cotejar image25 y revisar Beta móvil/escritorio.


## MAN-IMG-ASSET-TESTIGOS-001 — fuente primaria recuperada (2026-12-05)
- **Estado:** FUENTE PRIMARIA RECUPERADA Y CANDIDATO WEBP VALIDADO LOCALMENTE; publicación y Beta pendientes.
- Artifact de medios GitHub Actions: `15933803623`; fuente `Manual Borrador_parte II.docx_media/image25.png`.
- image25: 148,181 B, 889×523, SHA-256 `e465472c14e16dfd91019d3e76a0aa5ad5bb30ba39c7db5e65540183e3444609`; verificado contra inventario y auditoría.
- Candidato WebP derivado de la fuente primaria: 33,328 B, SHA-256 `34993f9c6f61961aa42478df4864379851365a22d39e49cac8fdfd3e0f1231ae`; decodificación/RIFF PASS. Aún no publicado; asset productivo sigue truncado.
- image26: 306,804 B, 923×635, SHA-256 `c2f882e0a7381f5717e4fbce3f929041151517e7bfcd9bc88e07035d61bb7d69`.
- image27=image29 (622,800 B, 979×567, SHA-256 `f41d1f489e5a24a39fb2495b0c3e6949c725616e4666148bf081e8735cb2cf02`); image28=image30 (334,942 B, 711×403, SHA-256 `10f1e7f6c980d443cb2e0d8d7213f03510e41cd9c3d67892fa891a0ad045dab9`).
- Siguiente: publicar image25 WebP primario; cotejar image26–30 con M3 evitando duplicados; Beta responsive.


## MAN-ELECTRICAL-CONTENT-102-PARTEII-V5-IMG-001 — cotejo visual primario cerrado (2026-12-05)
- **Estado:** COTEJO VISUAL PRIMARIO COMPLETADO; sin cambios productivos. Beta responsive/práctica pendiente.
- Se extrajeron image18–image24 del DOCX Parte II y los siete tamaños/SHA-256 coinciden con el inventario de auditoría.
- Correspondencias verificadas: image18 llave/tablero → `m3_giro_llave_y_testigos.webp`; image19 freno de estacionamiento → `m3_freno_estacionamiento.webp`; image20 pedal → `m3_pedal_freno_arranque.webp`; image21 cambio manual → `m3_cambio_manual_velocidades.webp`; image22 selector automático → `m3_selector_cambios.webp`; image23 posiciones LOCK/ACC/IGN/START → `m1_inspeccion_de_vehiculo_7.png`; image24 botón Start/Stop → `m3_boton_start_stop.webp`.
- WMF/EMF se rasterizaron solo como copias de inspección. No se observaron marcas de agua ni omisiones visuales relevantes.
- No se duplican ni reemplazan figuras; M3 §3.1.6 conserva las referencias actuales.
- Smart Key continúa sujeto al procedimiento OEM; no se adopta la secuencia de pulsaciones de la presentación derivada.
- **Pendiente:** revisión responsive real móvil/escritorio y validación práctica supervisada. No se afirma ejecución Beta.


## MAN-CONTENT-PARITY-PART-III-INSPECTION-001 — inspección y comunicación (2026-12-05)
- **Estado:** COBERTURA TEXTUAL COMPLETA; sin cambios productivos.
- Fuente: Parte III DOCX, párrafos 1–49, §§9–12; artifact `15933803623`.
- Destino: M3 §3.1.7–3.1.10. Se confirmó paridad de inspección interior (paneles, parabrisas/polarizado, tapizados/asientos, herramientas y repuesto), exterior (carrocería, faros, retrovisores, insignias y neumáticos), comunicación al cliente, teléfono, firma y condición previa al inicio de instalación.
- M3 incluye además elementos de inspección exterior complementarios, sin omitir contenido de la fuente.
- Auditoría/plan: `Auditoria_MAN-CONTENT-PARITY-PART-III-INSPECTION-001.md` / `Plan_MAN-CONTENT-PARITY-PART-III-INSPECTION-001.md`.
- No se modifica HTML/CSS/assets. Beta visual y práctica siguen sujetas a validación independiente.
- **Siguiente:** Parte III, sección VI — consideraciones pre-instalación: voltaje, baterías, relé y precauciones de cableado.


## MAN-CONTENT-PARITY-PART-III-PREINSTALL-001 — correcciones de seguridad textual (2026-12-05)
- **Estado:** IMPLEMENTACIÓN Y CODE REVIEW ESTÁTICO COMPLETADOS; Beta OEM/práctica pendiente.
- M3: se reemplazó la instrucción absoluta de no desconectar la batería por el criterio OEM no automático. Se distingue entre comprobaciones que requieren alimentación y tareas que exigen aislamiento; se conservan advertencias Honda y límites SRS/airbag/líneas sensibles.
- M5: se añadió que CAN/coaxial/fibra óptica no se identifican únicamente por apariencia; se exige confirmar con etiquetas/conectores/diagrama OEM y detener/escalar si no hay certeza.
- Respaldos: M3 blob `5973ec12135cc5ed603680f1ee6393ad7cf44d41`; M5 blob `94901a907a0986001a7b9e0efb8d795a68903040`.
- Commits productivos: M3 `a0cea03696a62249ccd1bdbb789096dfbc3574fb`; M5 `620c60ecf4136b7b28571f7e50cfa7a9c7f2ca4e`.
- Code Review y HTMLParser de los fragmentos: PASS. No se ejecutó Beta real ni validación OEM de vehículo concreto.
- Auditoría/plan: `Auditoria_MAN-CONTENT-PARITY-PART-III-PREINSTALL-001.md` / `Plan_MAN-CONTENT-PARITY-PART-III-PREINSTALL-001.md`.
- **Siguiente:** continuar Parte III, sección VII (desmontaje de paneles y ensamble de arnés), revisar riesgos de SRS, conectores, clips y distribución de componentes sin generalizar cableados.


## MAN-CONTENT-PARITY-PART-III-INSTALL-001 — desmontaje y arnés (2026-12-05)
- **Estado:** COBERTURA REVISADA; ajuste puntual en M5 completado; Beta práctica pendiente.
- M5 cubre herramientas plásticas, clips/tornillos ocultos, desmontaje gradual, fotografías de conectores, almacenamiento de piezas y reporte de daños.
- M4 cubre ensamble del arnés, agrupación funcional, selección de calibre según corriente/especificación, tendido, protección, holgura, fijación y empalmes. No se importan colores/calibres/puntos de conexión de la fuente como reglas universales.
- M5 commit `d7f076c334f9f18e201599455d3dc1ca027272b5`: se sustituyó el consejo genérico de aerosol para clips rígidos por uso exclusivo de método/producto compatible y aprobado por fabricante.
- Respaldo M5: blob `19eb8df5ee828ddcea4113bdab1b4d9175c38b21`. Code Review y HTMLParser PASS.
- Auditoría/plan: `Auditoria_MAN-CONTENT-PARITY-PART-III-INSTALL-001.md` / `Plan_MAN-CONTENT-PARITY-PART-III-INSTALL-001.md`.
- **Pendiente:** Beta real de desmontaje/reensamble y confirmación OEM de productos compatibles.


## MAN-M7-IMG-SOURCE-001 — continuidad BCM/ignición (2026-12-06)
- [x] Incorporar en M7 los ejemplos nominales Toyota Tacoma y Buick Envision (BCM), y Ford Territory híbrido (terminal negativo de la bobina del relé de ignición), limitados a sus casos y variantes documentados.
- [x] Registrar que los ejemplos no constituyen asignaciones universales de pines o terminales.
- [ ] Recuperar e integrar las figuras originales de BCM y las figuras pendientes de bomba, ignición, Push Start, fusilera Ford Territory, START y motocicletas.
- [ ] Auditar la disposición de cada figura contra la fuente: dimensiones, proporción, orientación, alineación, orden y ubicación contextual; prohibido agrupar figuras originalmente independientes.
- [ ] Revisar presentación móvil/escritorio sin scroll horizontal y ejecutar Beta visual real cuando esté disponible.
- Estado: migración visual ABIERTA. Commit M7 asociado: 1deb23a7c035fe126ab6c733a18c847c4c85ec2f. No se declara validación OEM ni prueba física.


## MAN-M7-IMG-LAYOUT-002 — corrección de presentación RY02 (2026-12-06)
- [x] Eliminar el recorte CSS/inline de la tabla RY02 Ford Territory 2025; mostrar el recurso completo y mantener proporción.
- [x] Registrar respaldo previo del módulo 7: blob `e93a153508d801d67eafd0d5a0418a404bf59aef`.
- [ ] Inspección visual real móvil/escritorio pendiente.
- [ ] Incorporar la fotografía física original de la fusilera (image17) cuando el binario esté disponible; no crear una ruta rota.
- [ ] Continuar cotejo y migración de figuras originales restantes.


## MAN-MIGRACION-INTEGRAL-PDF-DOCX-001 — prioridad y secuencia (2026-12-06)
- **Estado:** ABIERTA — PRIORIDAD PRINCIPAL.
- **Alcance:** los 14 PDF/DOCX del árbol `documentos/fuentes/`: siete DOCX de partes I–VII, PDF consolidado, dos PDF históricos, GPS Tracker ST DOCX/PDF y Dashcam JC371 DOCX/PDF.
- **Requisito del responsable:** terminar primero la migración del contenido de todos los archivos fuente; después verificar integridad completa; solo entonces entrar en modo auditor/editor para comparar contenido, imágenes y aspecto visual contra PDF y Word.
- **Criterio:** registrar por archivo/sección/página/bloque/tabla/figura el destino o justificación. Distinguir MIGRADO, YA_CUBIERTO, PARCIAL, PENDIENTE_DE_VALIDACION, DUPLICADO_CONFIRMADO, OBSOLETO_CONFIRMADO y NO_APLICABLE. Similitud automática no aprueba cobertura.
- **Fuentes históricas:** no excluir por ser históricas; comparar antes de declarar duplicadas/obsoletas.
- **Pendiente inicial:** extracción ligera actualizada desde HEAD `1d6c2805c609986fbe6af338eb8723beb97dcfeb`; el artefacto conocido run 46871152142 procede de HEAD anterior y no acredita el estado actual.
- **Siguiente:** Lote A, matriz de cobertura de texto, tablas, listas, notas y figuras para siete partes Word frente a M1–M12; continuar luego PDF consolidado, PDFs históricos, ST y Dashcam.
- Auditoría: `Auditoria_MAN-MIGRACION-INTEGRAL-PDF-DOCX-001.md`; plan: `Plan_migracion_completa_Word_y_auditoria_imagenes.md`.


## MAN-M7-IMG-SOURCE-001 — image17 Ford Territory (2026-12-06)
- **Estado:** integración preparada; ejecución de extracción/publicación pendiente de confirmar.
- Fuente: Parte V DOCX, `word/media/image17.png`, párrafo 151; SHA-256 `f1c89c5d4dc981ccd2d375139a0dacc01bce748d80de321da736fad4d3ecd131`, 1,105,773 bytes, 755×947 RGB.
- Destino: M7, inmediatamente después de la figura F29 y antes de la guía «Cómo leer este ejemplo», según el contexto de la fuente.
- Se corrigió el integrador para incluir el recurso y para insertar la figura aunque las otras imágenes del bloque ya existan.
- Respaldo del integrador previo: blob `57a140ad19ad761e1f7e8e960f9c62906eba0012`.
- Pendiente: confirmar commit del workflow y asset publicado; seguir con las demás figuras fuente. No iniciar auditoría visual global.


## MAN-M7-IMG-SOURCE-001 — corrección publicación image17 (2026-12-06)
- **Hallazgo:** el workflow completó la conversión de image17, pero no publicó el WebP porque su lista explícita de `git add` no incluía el archivo nuevo. La ruta HTML quedó preparada pero sin binario en el commit automático.
- **Corrección aplicada:** incluir `assets/images/ford-territory-2025-fusilera-fisica.webp` en la lista de archivos del workflow.
- **Estado:** pendiente confirmar publicación en la siguiente ejecución; no marcar como migrado hasta verificar blob y referencia.


## MAN-M7-IMG-SOURCE-001 — extracción selectiva de medios Parte V
- **Cambio:** el workflow publicará `parte-v-m7-media-selective` con los binarios originales de la carpeta de medios Parte V.
- **Motivo:** evitar descargar el artefacto global de extracción; disponer de los recursos fuente pendientes para completar la migración de imágenes M7.
- **Estado:** paso añadido; confirmar artefacto en la ejecución siguiente.


## MAN-MIGRACION-INTEGRAL-PDF-DOCX-001 — incidencia de concurrencia M12 (2026-12-06)
- **Hallazgo:** el workflow `47668423722` extrajo correctamente las fuentes, pero falló al publicar M12 porque el integrador Dashcam hizo push sin rebase y la rama había avanzado.
- **Corrección:** añadir pull --rebase y reintentos acotados al integrador; respaldo previo blob `1c1da3d559de30c356b7c03c417547aca9ce50ce`.
- **Estado:** corrección pendiente de confirmar en el siguiente workflow. La migración de Dashcam no se marca como completada hasta confirmar M12 en la rama.


## MAN-M7-IMG-SOURCE-001 — lote integral de medios Parte V (2026-12-06)
- **Estado:** HTML e integrador preparados; publicación binaria pendiente de confirmar.
- Se añadieron al M7 las figuras originales image1–13 e image18–30 (26 recursos). El integrador copia los bytes originales desde la extracción y valida SHA-256; no los recrea ni los recorta.
- image14 (testigo motor), image15/16/17 (Ford Territory) e image31 (Honda Africa Twin) ya tenían cobertura verificada. El objetivo es comprobar 31/31 recursos fuente representados.
- Se conservan las apariciones repetidas image4, image13 e image24. Se conserva image13 compuesta además de los iconos lock/unlock separados.
- Los QR 10/11/12/29 se mantienen como imágenes escaneables y enlaces a sus destinos decodificados.
- Se amplió el ejemplo Ford Territory híbrido para incluir el acceso a la fusilera y la referencia del negativo de bobina IG1, limitada al caso documentado.
- Próximo: confirmar ejecución del integrador y commit con los 26 archivos; revisar referencias rotas estáticamente y continuar con otras fuentes. No iniciar todavía auditoría visual global.


## MAN-M7-IMG-SOURCE-001 — cierre de medios Parte V (2026-12-06)
- **Estado: MEDIOS COMPLETADOS.** 31/31 imágenes fuente de Parte V están representadas en M7; 26 nuevos recursos publicados en `9c933f6bbe47d19066338f135c2effcc0760c3a4`, cinco recursos ya existentes verificados en sus auditorías.
- Verificación estática: 48 referencias de imagen, 44 nombres únicos, cero rutas requeridas ausentes. Se conservan las repeticiones de origen y los cuatro QR.
- HTML5 conformance SUCCESS (`47669742505`); extracción SUCCESS (`47669742439`).
- No equivale a paridad textual completa ni a auditoría visual final. Continúan pendientes el cotejo de texto Parte V con DOCX/PDF y la migración de las otras fuentes.


## MAN-MIGRACION-EXTRACT-ALL-001 — corregir extracción y paridad de las 14 fuentes (2026-12-06)
- **Estado:** corrección preparada; workflow pendiente de confirmación.
- **Problema 1:** el informe anterior solo contaba 35 bloques de Partes I y VII; el comparador descartaba los renglones `[PARRAFO N]` de Partes II–VI.
- **Problema 2:** los PDF históricos en la subcarpeta `historico/` no se extraían porque el recorrido no era recursivo.
- **Corrección:** cuatro scripts actualizados para extracción recursiva, nombres de salida seguros, mapa de imágenes recursivo y paridad PDF/Word→HTML que elimina marcadores.
- **Siguiente:** confirmar un run exitoso con los 14 archivos; revisar reporte por fuente, páginas OCR sin texto, figuras PDF no exportadas y referencias DOCX no resueltas. Después crear matriz de cobertura por archivo/sección/página/bloque/tabla/figura.
- No iniciar modo auditor/editor global hasta completar la matriz y resolver omisiones confirmadas.


## MAN-BATTERY-CONSISTENCY-M3-M5-001 — armonizar recomendación de batería (2026-12-06)
- **Estado:** corrección editorial aplicada; verificación estática pendiente.
- M3 y M5 ahora expresan la misma política que M4 y `Normas_repositorio.md`: el manual no recomienda desconectar la batería de forma general durante la instalación ni como alternativa para identificar líneas.
- Solo se contempla aislar un circuito si el procedimiento OEM específico lo exige; se mantienen las advertencias SRS/airbag/CAN/LIN y el caso Honda sin indicar que el técnico conduzca el vehículo.
- Respaldos: M3 blob `31a1530b2c68670fc5b420b7687b8fa7fd1432db`; M5 blob `d8e01bf6fb5d5a3eb582b9a4c6216fb832903d71`.


## Cierre de auditorías de cobertura M2 — Parte I (2026-12-06)
- MAN-CONTENT-PARITY-PART-II-002: cobertura confirmada en M2 para retiro de catálogo y obsolescencia de red (ejemplo 2G); flujo de reemplazo/reporte presente.
- MAN-CONTENT-PARITY-PART-II-003: cobertura confirmada en M2 para cotejar el arnés con la infografía lateral exacta antes de energizar y confirmar etiqueta/ficha de variante.
- Ambas auditorías se cierran como cobertura textual presente; no se alteran pinouts ni imágenes. La comparación visual global sigue pospuesta.


## MAN-DASHCAM-PDF-P15-001 — completar cotejo del PDF Dashcam (2026-12-06)
- **Estado:** pendiente de inspección del recurso PDF único.
- PDF página 15 contiene `p015_img002_xref146.png`, 7,885 bytes, SHA-256 `544394cb2c45fbfdb46d2379b43570b352d65b6c41d0b1f277bd7ed0e2bb14aa`.
- El integrador M12 no procesa el PDF; el texto `Consideraciones finales` fue añadido manualmente y no está verificado contra la imagen.
- Workflow actualizado para publicar 14 medios PDF únicos de GPS Tracker ST/Dashcam en artefacto selectivo.
- Próximo: inspeccionar los medios; integrar el contenido útil de la página 15, si lo hay, y documentar duplicados/elementos decorativos con evidencia.

## MAN-DASHCAM-STRUCTURE-001 — restituir encabezados fuente (2026-12-06)
- Se preparó M12 con los encabezados fuente 01–06, 1.2 Indicación de luces LED, 4.1 Avisos y 4.7 Pruebas de funcionamiento, que faltaban como encabezados explícitos aunque parte del contenido estaba presente.
- Pendiente confirmar publicación del HTML y verificar que todos los bloques de prueba permanezcan bajo la sección 4.7.


## Seguimiento workflow de medios PDF únicos — corrección delimitador (2026-12-06)
- Workflow `47672550114`: extracción e inventario SUCCESS (752 filas; 330 PDF únicos; 261 DOCX medios; 156 duplicados; 0 errores).
- El paso de publicación selectiva ST/Dashcam falló por usar `"\\t"` como delimitador literal. Se corrigió a `delimiter=chr(9)`; falta confirmar artefacto en el siguiente run.
- M8: se aplicó lote textual PDF pp.110–115 (batería interna, reubicación autorizada, antena externa si procede, aislamiento GPS/restauración, 30/87a condicionados, cable blanco/café-pin85 condicionado, botón de pánico). Publicación pendiente de commit actual.


## MAN-DEVICE-PDF-MEDIA-001 — cotejo de imágenes PDF de ST-907 y Dashcam (2026-12-06)
- **Estado:** comparación parcial; M11 recibe una imagen nueva; M12 pendiente de cotejo integral.
- Inventario corregido: 43 medios PDF únicos (38 Dashcam + 5 ST-907), no 14.
- M11: integrar fotografía interna del ST-907 PDF p.1 image1, SHA-256 `a8101bdd233c87bfbb40dcd78e097a94d3822a21c8c8bc729d40f56fd1af7b61`; verificar visualmente que el arnés existente corresponde a PDF p.1 image2; conservar formulario sin datos manuscritos; omitir logo y recurso negro sin contenido.
- M12: cotejar los 38 medios PDF únicos con los medios DOCX y las 29 referencias actuales del módulo. Priorizar diagrama de componentes p.2, diagramas eléctricos/accesorios p.6, fusilera/instalación pp.7–9, cámaras adicionales pp.10–11 y registros/LED pp.12–14. No declarar migración PDF completa hasta resolver cada recurso.
- Artefacto `device-docx-media` pendiente de publicación para cotejo directo.


### MAN-SOURCE-MIGRATION-NO-PDF-003 — M11 con medios PDF independientes
- Estado: imagen interna del ST-907 incorporada desde un recurso incrustado independiente del PDF; QA visual pendiente.
- M11 conserva el diagrama de arnés y el formulario de orden de trabajo; la imagen de unidad interna se verifica por SHA-256.


### MAN-MODULE-JC371-001 — M12 integrado
- Estado: implementación generada desde DOCX; QA pendiente.
- Texto, tablas e imágenes se trasladan en contexto; 29 referencias visuales, 28 medios WebP únicos.
- Auditoría: documentos/gestion/Auditoria_MAN-MODULE-JC371-IMPLEMENTATION-001.md.
- Ubicación de montaje pendiente de validación; OBD2 opcional; SOS/relé remoto excluidos.


## MAN-DEVICE-PDF-MEDIA-001 — cierre migración ST-907 / Dashcam (2026-12-06)
- **Estado: MIGRACIÓN DE MEDIOS COMPLETADA.** Run `47674695819` SUCCESS; artefactos selectivos PDF, DOCX y trazabilidad publicados.
- M11: imagen interna ST-907 incorporada desde PDF p.1 image1 (SHA-256 verificado); diagrama de arnés y formulario representados. Se excluyen logo, recurso negro y formulario manuscrito duplicado. Commit `0472e663a16711a89f550e21023afbfdd470a45d`.
- M12: 28 recursos visuales técnicos del PDF representados en 28 assets WebP únicos (29 referencias HTML); se excluyen dos logos y ocho recursos negros/transparentes sin contenido. Texto final de PDF p.15 integrado. Commit `e492fe9ab3497bdeefd7510997113395890f898f`.
- Dashcam DOCX 69 bloques / PDF 56; candidatos automáticos de omisión 1.2 LED presentes en M12. ST DOCX 7 / PDF 8; contenido cubierto en M11.
- Pages build/deploy run `47674857613` SUCCESS. No iniciar todavía auditoría visual/editorial global; continuar con las fuentes generales e históricas pendientes.


## MAN-PDF-MEDIA-M4-M7-001 — medios PDF exclusivos (2026-12-06)
- **Estado:** artefacto selectivo preparado; inspección y migración pendientes.
- Páginas objetivo: 41–42, 67–68 y 72–73 del PDF consolidado; 14 medios PDF únicos asociados.
- Destinos candidatos: M4 (rutas/tendido del arnés) y M7 (ejemplos de fusilera/ignición, Yamaha WR155 y señal Shock/CDI).
- Workflow publica `main-pdf-m4-m7-media`; no descargar el artefacto global.
- No publicar diagramas ni métodos de corte como universales. Ver plan/auditoría específicos.


## MAN-PDF-MEDIA-M4-M7-001 — cotejo preliminar de 14 medios (2026-12-06)
- Run `47678069602` SUCCESS; artefacto selectivo `main-pdf-m4-m7-media` publicado.
- p.41 img003 (diagrama de ubicaciones) y p.42 img001 (ruta de cableado) son posibles omisiones de M4.
- Los recursos Ford Territory de pp.67–68 y los recursos de motocicleta de pp.72–73 se corresponden visualmente con assets existentes; se documentan como duplicados, añadiendo el contexto Yamaha WR155 a la figura ya representada.
- Cuatro recursos (p.41 img001, p.68 img002, p.72 img002, p.73 img001) aparecen completamente negros al extraerlos. Se añadió al workflow render de página completa de las seis páginas para confirmar si el PDF original también los muestra así.
- No cerrar hasta revisar los renders y, si procede, integrar los dos medios nuevos.


## MAN-ELECTRICAL-CONTENT-102-LOTE30 — complemento PDF p.115 (2026-12-06)
- Estado: texto adicional implementado en M8; revisión HTML5/Pages pendiente.
- Se detectó omisión en el diagnóstico externo de PDF p.115: el HTML solo enumeraba causas, sin desarrollar batería descargada, terminales defectuosas, batería dañada y compresión/sincronización.
- M8 §8.3 incorpora esas descripciones y la comprobación inicial de voltaje en reposo sin desconectar la batería.
- Backup M8: 9253ec5865d662d2ad2ae57d55162f21aef7c125; nueva versión 8e2760edec760546ff3ef772affdaad57bae9bb1.

## MAN-PDF-MEDIA-M4-M7-001 — cierre de migración (2026-12-06)
- Estado: migración textual y gráfica completada; Beta visual pendiente.
- M4: añadidos extensión del arnés, cuatro puntos de localización, planificación de longitud y dos imágenes PDF originales.
- M7: añadidos contextos Yamaha WR155 e Italika DM150; QR recuperado del render PDF y enlazado.
- Recursos Ford Territory y motocicleta ya representados se mantienen sin duplicar; los XObjects negros no visibles en página se documentan.


## MAN-PDF-MEDIA-M4-M7-QR-CORRECTION-001 — corrección en curso
- Se detectó que el primer asset QR Yamaha era la fotografía y no el código. El integrador fue corregido para recortar la región QR desde el render completo de p.72.
- Pendiente confirmar el nuevo PNG, su hash y escaneo desde la versión desplegada.

## MAN-HISTORICAL-PDF-MEDIA-001 — siguiente lote
- Workflow actualizado para publicar 37 medios PDF únicos de los dos históricos (11 + 26). Inspección pendiente.


## MAN-PDF-MEDIA-M4-M7-QR-CORRECTION-001 — incidencia del workflow
- Run 47681791751: el recorte QR se generó, pero el integrador falló al registrar dimensiones por NameError (referencia residual a pix.width/pix.height). Script corregido a qr.width/qr.height; pendiente repetir.
- El artefacto historical-pdf-media quedó omitido por el fallo anterior; volverá a generarse tras corregir.


## MAN-HISTORICAL-PDF-MEDIA-001 — corrección de artefacto
- El primer ZIP tenía 37 filas en el índice, pero solo 36 archivos por colisión de nombre entre p009_img002 de ambos históricos.
- Workflow corregido con prefijos exactos I/II y comprobación de unicidad; repetir antes de revisar.

## MAN-PDF-FORD-TERRITORY-CAPTION-001
- [x] Añadir rótulo de procedencia del manual de usuario Ford Territory 2025 a la figura F29.
- [ ] Revisar en auditoría visual la diferencia de orden PDF (F29→RY02) y Word/M7 (RY02→F29).


## MAN-HISTORICAL-PDF-MEDIA-001 — comparación cruzada pendiente
- Workflow añadirá artefactos: docx-media-verified (221), docx-media-nonstandard (10: 8 WDP y 2 WMF/EMF) y manual-assets-current (imágenes referenciadas por M1–M12).
- Comparar los 37 medios PDF históricos contra Word y assets actuales; clasificar cada uno como duplicado, único para integrar o no vigente.


## MAN-DOCX-NONSTANDARD-OOXML-002 — extracción completa pendiente
- [x] Ejecutar auditoría OOXML de relaciones: 11 medios no estándar relacionados, todos REFERENCED.
- [x] Convertir/renderizar 10 archivos publicados para inspección visual.
- [ ] Corregir selección: el artefacto contiene 10 de 11; falta Parte II `hdphoto2.wdp` (rId16).
- [ ] Inspeccionar el recurso faltante y cotejar los 11 contra M1–M12.
- [ ] Documentar equivalencias, exclusiones justificadas y cualquier omisión que deba integrarse.


## MAN-HISTORICAL-PDF-CROSSCHECK-002 — cotejo gráfico histórico (2026-12-06)
- [x] Confirmar 37/37 medios PDF históricos y contrastarlos con los 166 medios actuales M1–M12.
- [x] Confirmar 36 coincidencias binarias SHA-256 con recursos web existentes.
- [x] Confirmar que el único recurso distinto (histórico II p.25 img001) ya fue integrado en M7 y validado por hash.
- [x] Documentar recursos negros no visibles y no duplicar figuras ya representadas.
- [ ] Completar contexto OOXML de las fotografías WDP de relés y lámpara de prueba de Partes II/III.
- [ ] Decidir con evidencia si el relé gris de Parte II y la foto de dos relés de Parte III aportan una vista técnica distinta que deba integrarse.
- **Auditoría:** `Auditoria_MAN-HISTORICAL-PDF-CROSSCHECK-002.md`.
- **Estado:** cotejo de PDF históricos cerrado a nivel de cobertura de medios; decisión semántica de WDP pendiente.

## MAN-DOCX-NONSTANDARD-OOXML-002 — extracción completa y cotejo (2026-12-06)
- [x] Corregir extracción para leer todos los medios WDP/WMF/EMF directamente de los paquetes DOCX.
- [x] Confirmar 11/11 relaciones OOXML en estado REFERENCED y 11/11 archivos publicados.
- [x] Confirmar que Parte II `hdphoto2.wdp` es duplicado binario exacto de Parte I `hdphoto1.wdp` (SHA-256 documentado).
- [x] Resolver visualmente logo, formulario diligenciado, formularios de marca y advertencia repetida sin publicar duplicados ni datos manuscritos.
- [ ] Recuperar contexto exacto de rId13, rId23, rId25 y rId27; cerrar decisión de imágenes de relés y pruebas eléctricas.
- **Auditoría:** `Auditoria_MAN-HISTORICAL-PDF-CROSSCHECK-002.md`.
- **Estado:** extracción completa; cotejo semántico pendiente de cuatro relaciones.


## MAN-OOXML-CONTEXT-001 — ubicar medios WDP/WMF/EMF en el texto fuente (2026-12-06)
- [x] Añadir extracción de contexto por párrafo para cada relación de medio no estándar.
- [x] Registrar cantidad de usos y texto de los párrafos que contienen cada rId en el TSV OOXML.
- [ ] Ejecutar workflow y revisar contexto exacto de rId13/rId23/rId25/rId27.
- [ ] Resolver integración o exclusión de cada recurso con evidencia contextual.
- **Estado:** instrumentación implementada; extracción/decisión pendientes.


## MAN-DASHCAM-PUSH-002 — eliminar rebase interno del integrador
- [x] Reproducir y diagnosticar conflicto de `CHANGESLOGS.md` durante el run 47695257183.
- [x] Retirar `git pull --rebase` del integrador `scripts/integrar_dashcam_jc371.py`.
- [x] Mantener push fast-forward; ante rechazo, fallar de forma segura sin resolver conflictos automáticamente.
- [ ] Repetir extracción y confirmar éxito de integración M12 y publicación de artefactos.
- **Estado:** corrección aplicada; prueba de repetición pendiente.


## MAN-DASHCAM-PUSH-003 — reintento de integración sin cambios concurrentes
- [x] Confirmar que el run 47695486153 falló únicamente porque el HEAD local quedó detrás del remoto.
- [x] Confirmar que el push fast-forward rechazado no sobrescribió la rama.
- [x] Incorporar previamente la entrada de changelog que el integrador esperaba añadir.
- [ ] Repetir el workflow desde el HEAD actualizado y verificar que M12 no requiera un commit adicional.
- [ ] Confirmar extracción y publicación del informe OOXML con contexto.


## MAN-DOCX-WDP-M7-003 — instrumentar integración de medios WDP
- [x] Recuperar el contexto de los cuatro rId pendientes.
- [x] Seleccionar tres imágenes adicionales y pertinentes para M7; excluir duplicados y equivalencias.
- [x] Crear integrador reproducible con verificación SHA-256 y conversión desde WDP original.
- [x] Añadir el integrador al workflow y a su prueba de compilación.
- [ ] Confirmar ejecución del integrador y publicación de los tres PNG.
- [ ] Verificar HTML5/Pages y revisión Beta de M7.


## MAN-WDP-WORKFLOW-YAML-001 — corrección de trigger y compilación
- [x] Diagnosticar fallo de parseo YAML: secuencia literal `\\n` en `paths`.
- [x] Corregir el salto de línea real entre las rutas del workflow.
- [x] Añadir el nuevo integrador WDP a `py_compile`.
- [ ] Repetir workflow y confirmar integración de los tres medios.


## MAN-WDP-M7-004 — corregir detección y verificación del integrador
- [x] Detectar discrepancia entre el mensaje «sin cambios» del paso y la ausencia de referencias en el HEAD remoto.
- [x] Cambiar detección idempotente para comparar referencias HTML y archivos de imagen por separado.
- [ ] Repetir workflow y verificar los tres assets en el árbol remoto y sus referencias en M7.


## MAN-WDP-M7-005 — asegurar staging real de imágenes
- [x] Confirmar que el run 47697038182 no publicó los tres medios pese a completar el paso.
- [x] Añadir git add forzado y diagnóstico de archivos/referencias/diff staged.
- [ ] Repetir workflow y comprobar commit real con M7 y los tres PNG.


## MAN-DOCX-WDP-M7-006 — integración publicada
- [x] Integrar relé de carcasa sellada de Parte II.
- [x] Integrar probador de línea con brillo alto de Parte III.
- [x] Integrar pareja de relés ProLink de Parte III.
- [x] Verificar los tres archivos en el árbol remoto y sus referencias en M7.
- [x] Confirmar workflow de extracción 47697403455 SUCCESS y commit 132b794.
- [ ] Confirmar Pages build y revisión Beta responsive.
- [ ] Mantener señalada para revisión técnica editorial la relación entre brillo del probador y estimación de voltaje.


## MAN-PARIDAD-PARTE-I-001 — triage de candidatos y término faltante
- [x] Contrastar los grupos de definiciones operativas, modelos GPS, herramientas y medición.
- [x] Confirmar cobertura equivalente en M1/M2/M5 de los conceptos ya presentes.
- [x] Incorporar «Datos de instalación» como término 19 del glosario M10.
- [ ] Confirmar en fuente técnica primaria si GV50Lau es modelo independiente o error de rotulación frente a GV58LAU.
- [ ] Validar la explicación sobre diodo LED en probadores digitales antes de incorporarla.
- [ ] Continuar el triage de los demás candidatos de Parte I y de las restantes fuentes.
- **Auditoría:** `Auditoria_MAN-PARIDAD-PARTE-I-001.md`.


## MAN-PARTE-III-CABLES-001 — instrumentar migración a M4
- [x] Crear integrador reproducible para image41/image42 con hashes SHA-256.
- [x] Incorporar el script al trigger del workflow y a py_compile.
- [x] Añadir paso de integración posterior a los recursos WDP de M7.
- [ ] Ejecutar workflow y verificar M4, dos PNG y auditoría en el HEAD remoto.


## MAN-WDP-YAML-006 — corregir separador del trigger M4
- [x] Corregir secuencia literal `\\n` en la lista `paths` antes de la ejecución.
- [x] Mantener el nuevo script en py_compile.
- [ ] Confirmar workflow y migración M4.


## MAN-PARTE-III-CABLES-002 — corregir push y registrar cierre
- [x] Confirmar que las imágenes se extraen, validan y se insertan localmente.
- [x] Corregir import `os` faltante en el integrador.
- [x] Cambiar los marcadores para que el commit final actualice checkpoint/tareas/Beta/changelog.
- [ ] Repetir workflow y verificar push fast-forward con M4 y ambos PNG.


## MAN-MIGRACION-WDP-M4-M12-007 — cierre de lote técnico y siguientes verificaciones
- [x] Ejecutar extracción completa y publicar 11/11 medios WDP/WMF/EMF no estándar con contexto OOXML.
- [x] Resolver las 11 relaciones por contexto y equivalencia; excluir duplicados, formularios diligenciados y logotipos.
- [x] Verificar los tres recursos WDP integrados en M7 y sus referencias HTML.
- [x] Integrar en M4 el texto de calibres 16/22, la advertencia y las dos figuras de Parte III.
- [x] Confirmar la integración del manual Dashcam JC371 en M12.
- [ ] Confirmar Pages build/deploy de los commits más recientes.
- [ ] Continuar triage de texto y cobertura de las fuentes Word/PDF restantes; los conteos automáticos de POSIBLE_OMISION son candidatos, no omisiones confirmadas.
- [ ] Tras completar la migración de las 14 fuentes, iniciar modo auditor/editor visual global.


## MAN-PARIDAD-PARTE-VI-001 — criterios de viabilidad del bloqueo
- [x] Confirmar omisión del criterio en M4/M7/M9.
- [x] Migrar los criterios de evaluación y exclusión de bloqueo desde Parte VI a M4.
- [x] Separar expresamente instalación de ubicación GPS y función de bloqueo.
- [x] Evitar instrucciones universales de conexión directa a batería.
- [ ] Confirmar HTML5/Pages y revisión Beta responsive.
- [x] Completar el triage textual restante de Parte VI: cobertura equivalente confirmada en M4/M7/M8/M2 para ignición independiente, apertura, pruebas, antenas y micrófono; no duplicar.
- [ ] Continuar el triage de Parte VII y del PDF consolidado.
- **Auditoría:** `Auditoria_MAN-PARIDAD-PARTE-VI-001.md`.


## MAN-PARIDAD-PARTE-VII-001 — triage de periféricos y empalmes
- [x] Confirmar cobertura equivalente de micrófono y privacidad en M2.
- [x] Confirmar cobertura de parlante, ubicación/fijación y referencia de pines condicionada al modelo.
- [x] Confirmar cobertura de buzzer y sensor de temperatura.
- [x] Identificar discrepancia de la unión «cola de rata» frente al estándar mecánico actual de M4.
- [x] Resolver la discrepancia: excluir «cola de rata» como método general del arnés automotriz; conservar las uniones mecánicas aprobadas y el aislamiento/protección descritos en M4.
- [ ] Continuar triage de los demás candidatos de Parte VII; no declarar cerrada la fuente.
- **Auditoría:** `Auditoria_MAN-PARIDAD-PARTE-VII-001.md`.


## MAN-QA-PAGEDOWN-001 — robustecer prueba de panel extenso
- [x] Identificar único fallo 229/230: PageDown no alcanzó el segundo acordeón en ocho pulsaciones.
- [x] Ajustar prueba para paneles largos, hasta 24 pulsaciones, con verificación de progreso y límite de documento.
- [ ] Repetir QA visual y confirmar el autoavance real.


## MAN-A11Y-M7-M12-001 — semántica de listas y encabezados
- [x] Corregir ocho figuras que eran hijas directas de listas en M7, ubicándolas dentro del `li` correspondiente.
- [x] Corregir los nueve encabezados de sección M12 para mantener jerarquía semántica desde h1.
- [ ] Repetir axe-core y confirmar que desaparecen las violaciones `list` y `heading-order`.
- [ ] Revisar los resultados incompletos de iframes y contraste.


## MAN-PARTE-III-HARNESS-ROUTING-002 — completar distribución y sujeción del arnés
- **Fase:** migración textual Parte III → M4.
- **Requisitos iniciales:** cotejar bloques 114 y 122–124 de Parte III con M4.
- **Requisitos derivados:** nombrar fajillas/sujetadores adecuados; conservar recorrido del arnés original; indicar que GPS, alimentación, conexiones, relé y botón de pánico no queden visibles ni fácilmente accesibles, sin impedir mantenimiento.
- **Auditoría:** `Auditoria_MAN-PARTE-III-HARNESS-ROUTING-002.md`.
- **Plan:** `Plan_implementacion_MAN-PARTE-III-HARNESS-ROUTING-002.md`.
- **Backup:** blob previo M4 `1b2f52a41fa7363d0f4e1e8e6f424346154a7e60`.
- **Estado:** auditoría y plan completados; implementación pendiente.


### Cierre MAN-PARTE-III-HARNESS-ROUTING-002 — migración Parte III a M4
- [x] Especificar fajillas/sujetadores adecuados para fijar el arnés.
- [x] Completar la condición de discreción: componentes no visibles ni fácilmente accesibles.
- [x] Mantener el recorrido original y la compatibilidad con mantenimiento.
- [x] Comparación contra backup y Code Review focalizado PASS.
- [ ] Validación Beta visual pendiente.
- **Estado:** migración textual completada.


## MAN-PARTE-III-HARNESS-CONFIG-003 — completar planificación de funciones del arnés
- **Fase:** migración textual Parte III → M4.
- **Requisitos iniciales:** cotejar bloque 106 con el párrafo de introducción del ensamble en M4.
- **Requisitos derivados:** explicitar que se define modelo GPS y funciones (bloqueo/apertura de seguros) y accesorios (micrófono, altavoz, antenas, botón de pánico) antes de integrar físicamente el arnés.
- **Auditoría:** `Auditoria_MAN-PARTE-III-HARNESS-CONFIG-003.md`.
- **Plan:** `Plan_implementacion_MAN-PARTE-III-HARNESS-CONFIG-003.md`.
- **Backup:** blob M4 `037b06fb830b5264a76cb4562a22b60938ec8ef0`.
- **Estado:** auditoría y plan completados; implementación pendiente.


### Cierre MAN-PARTE-III-HARNESS-CONFIG-003 — planificación de funciones del arnés
- [x] Añadir selección previa del modelo GPS.
- [x] Enumerar bloqueo, apertura de seguros y accesorios (micrófono, altavoz, antenas, botón de pánico).
- [x] Mantener intactos los pasos posteriores del ensamble.
- [x] Comparación contra backup y Code Review focalizado PASS.
- [ ] Beta visual pendiente.
- **Estado:** migración textual completada.


## MAN-PARTE-III-RELAY-MARKING-004 — completar identificación del conductor del relé
- **Fase:** migración textual Parte III → M7.
- **Fuente:** Parte III, párrafo 294 / bloque 152.
- **Brecha:** M7 ya indica identificar y señalizar las líneas switch/arranque, pero no incorpora el método fuente de retirar parcialmente el aislante y marcar un solo conductor, preferentemente pin 30.
- **Auditoría:** `Auditoria_MAN-PARTE-III-RELAY-MARKING-004.md`.
- **Plan:** `Plan_implementacion_MAN-PARTE-III-RELAY-MARKING-004.md`.
- **Backup:** M7 blob `409d3d06c6b680bc30f291d7fa4a3b0b3c36afff`.
- **Estado:** auditoría y plan completados; implementación pendiente.


### Cierre MAN-PARTE-III-RELAY-MARKING-004 — identificación de conductor en M7
- [x] Incorporar retirada parcial del aislante y marcado de un solo conductor, preferentemente pin 30.
- [x] Mantener la instrucción dentro del contexto L200 GL 2025 y sin cambiar topología.
- [x] Comparación contra backup y Code Review focalizado PASS.
- [ ] Beta visual pendiente.
- **Estado:** migración textual completada.


## MAN-PARTE-V-PUSHSTART-ACCESS-001 — advertencia de acceso al conector Push Start
- **Fase:** migración textual Parte V → M7.
- **Fuente:** Parte V, bloque 3.
- **Brecha:** M7 describe configuraciones de señal Push Start, pero no advierte que acceder al conector puede requerir desmontar paneles interiores.
- **Migración prevista:** añadir advertencia contextual y remisión a técnicas de desmontaje de M5; no duplicar el procedimiento.
- **Auditoría:** `Auditoria_MAN-PARTE-V-PUSHSTART-ACCESS-001.md`.
- **Plan:** `Plan_implementacion_MAN-PARTE-V-PUSHSTART-ACCESS-001.md`.
- **Backup:** M7 blob `654329e9450fd770f1ecb6036f846a51c5d38475`.
- **Estado:** auditoría y plan completados; implementación pendiente.


### Cierre MAN-PARTE-V-PUSHSTART-ACCESS-001 — acceso al conector Push Start
- [x] Advertir que el acceso puede requerir desmontar paneles interiores.
- [x] Remitir a técnicas de desmontaje/protección de M5 sin duplicarlas.
- [x] Mantener intactas las salvaguardas eléctricas de M7.
- [x] Comparación contra backup y Code Review focalizado PASS.
- [ ] Validación Beta visual pendiente.
- **Estado:** migración textual completada.


## MAN-PARTE-IV-CRIMP-TERMINAL-002 — no recortar hebras para ajustar dos conductores
- **Fase:** migración textual Parte IV → M4.
- **Fuente:** Parte IV, párrafo 107.
- **Brecha:** M4 explica cómo entrelazar y peinar dos conductores para el remachado, pero no advierte expresamente que no deben cortarse hebras para hacerlos caber.
- **Migración prevista:** añadir criterio de terminal compatible con cantidad/calibre y prohibición de forzar el ajuste mediante recorte de hebras.
- **Auditoría:** `Auditoria_MAN-PARTE-IV-CRIMP-TERMINAL-002.md`.
- **Plan:** `Plan_implementacion_MAN-PARTE-IV-CRIMP-TERMINAL-002.md`.
- **Backup:** M4 blob `f50d296ecfc5500c8b4bfd3b29784e28b5710185`.
- **Estado:** auditoría y plan completados; implementación pendiente.


### Cierre MAN-PARTE-IV-CRIMP-TERMINAL-002 — conservación de hebras al remachar
- [x] Incorporar la prohibición de cortar hebras para forzar conductores.
- [x] Condicionar la unión a terminal dimensionado/especificado para cantidad y calibre.
- [x] Excluir el esquema específico blanco/café y pines 85/30 por falta de contexto universal.
- [x] Comparación contra backup y Code Review focalizado PASS.
- [ ] Validación Beta visual pendiente.
- **Estado:** migración textual completada.


## MAN-PARTE-VI-MOTO-CDI-AC-001 — advertencia sobre señal CDI AC/pulsante
- **Fase:** migración textual Parte VI → M7.
- **Fuente:** Parte VI, párrafos 3–5.
- **Brecha:** M7 ya advierte sobre el apagado inesperado y exige interfaz/diagrama específico, pero no distingue señales CDI–bobina de alta que pueden ser AC y pulsantes, con frecuencia variable según RPM.
- **Migración prevista:** advertencia breve para no tratar estas señales como DC constante ni aplicar relés genéricos sin validar compatibilidad.
- **Auditoría:** `Auditoria_MAN-PARTE-VI-MOTO-CDI-AC-001.md`.
- **Plan:** `Plan_implementacion_MAN-PARTE-VI-MOTO-CDI-AC-001.md`.
- **Backup:** M7 blob `e5d6dcbb1d7c6c84c4e3a210d36791a56e2db57d`.
- **Estado:** auditoría y plan completados; implementación pendiente.


### Cierre MAN-PARTE-VI-MOTO-CDI-AC-001 — señal CDI AC/pulsante
- [x] Añadir advertencia sobre señales AC/pulsantes y frecuencia variable según RPM.
- [x] Prohibir tratarlas como DC constante o usar interfaz genérica sin validar compatibilidad.
- [x] Mantener los procedimientos de corte y asignación de pines fuera de una regla universal.
- [x] Comparación contra backup y Code Review focalizado PASS.
- [ ] Validación Beta visual pendiente.
- **Estado:** migración textual completada.


## MAN-PDF-PANEL-REASSEMBLY-001 — checklist de reinstalación de paneles
- **Fase:** migración textual PDF consolidado → M6.
- **Fuente:** `Manual Borrador.pdf.txt`, bloque de paridad 548.
- **Brecha:** M6 cubre desmontaje, pero no una lista explícita para reinstalar paneles, clips, grapas, tornillos y conectores sin dañar ni presionar el arnés.
- **Migración prevista:** checklist compacto dentro del panel 6.2; remitir a 6.4 para higiene final.
- **Auditoría:** `Auditoria_MAN-PDF-PANEL-REASSEMBLY-001.md`.
- **Plan:** `Plan_implementacion_MAN-PDF-PANEL-REASSEMBLY-001.md`.
- **Backup:** M6 blob `6c9104e99cd06d92386bca2686b8bd5415f2d28c`.
- **Estado:** auditoría y plan completados; implementación pendiente.


### Cierre MAN-PDF-PANEL-REASSEMBLY-001 — reinstalación de paneles
- [x] Añadir checklist de fijaciones, tornillos, alineación y encaje sin fuerza.
- [x] Incluir control de presión sobre arnés/conectores y reconexión de periféricos.
- [x] Incluir inspección de daños visibles y remisión de limpieza a 6.4.
- [x] Mantener numeración y acordeones; comparación contra backup y Code Review focalizado PASS.
- [ ] Validación Beta visual pendiente.
- **Estado:** migración textual completada.


## MAN-PARTE-VII-RELAY-CHATTER-001 — diagnóstico de zumbido del relé
- **Fase:** migración textual Parte VII → M7 §7.1.
- **Fuente:** Parte VII, bloques de paridad 509–521.
- **Brecha confirmada:** M7 describe terminales y configuraciones, pero no explica el zumbido/vibración causado por un ciclo repetitivo cuando la bobina depende de la alimentación que el propio relé conmuta.
- **Requisitos derivados:** explicar el ciclo; detener la prueba ante vibración o calentamiento; revisar la conexión con el sistema apagado; condicionar cualquier corrección al diagrama y topología exactos; verificar conmutación estable y recuperación del funcionamiento.
- **Auditoría:** `Auditoria_MAN-PARTE-VII-RELAY-CHATTER-001.md`.
- **Plan:** `Plan_MAN-PARTE-VII-RELAY-CHATTER-001.md`.
- **Backup:** M7 blob `26dad755f40d03a6dba967e23123c6d09deea433`.
- **Estado:** auditoría y plan completados; implementación pendiente.


### Cierre MAN-PARTE-VII-RELAY-CHATTER-001 — diagnóstico del relé
- [x] Añadir explicación del zumbido/vibración por ciclo repetitivo de la bobina.
- [x] Condicionar la corrección al diagrama y configuración real; sin inversión universal de terminales.
- [x] Incorporar criterios de conmutación estable, ausencia de vibración/calentamiento y recuperación del circuito.
- [x] Comparación exacta contra respaldo PASS; Code Review focalizado PASS.
- [ ] Validación Beta visual/práctica pendiente.
- **Implementación:** commit `63973e5c3e0af8fa024ff0a49a2a563cb90ac96a`.
- **Estado:** migración textual implementada.
