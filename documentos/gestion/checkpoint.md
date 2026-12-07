# Checkpoint de continuidad — Manual

## MAN-CP-MAN-PARIDAD-PARTE-V-001 — cierre POSIBLE_OMISION (2026-12-07)
- HEAD de referencia: `1a8d6f32d5135435ab5156d9d7538847eeffef17`; `main` permanece intacta.
- Se completó el contraste individual de 24/24 candidatos POSIBLE_OMISION de Parte V.
- No se confirmó una omisión textual nueva que requiera cambio de HTML.
- image28 (Yamaha WR155) coincide visualmente con `m7_moto_kill_switch_arnes.png` ya publicada; no se duplica.
- Se mantienen bloqueadas las instrucciones universales de corte en punto arbitrario, selección genérica de fusible/relé y uso de fuentes informales como sustituto OEM.
- M7 ya cubre condiciones de continuidad con circuito desenergizado, advertencias EPC, bomba, estribos y motocicletas; M2/M4 cubren salida negativa, Push Start y verificación de funciones.
- Próxima actividad: revisar por lotes los 70 candidatos REVISAR_PARAFRASIS, seguido de 28 PROBABLEMENTE_PRESENTE. Priorizar brechas reales y no modificar texto que ya conserva el sentido de la fuente.


















## MAN-CP-MAN-PARIDAD-PARTE-V-001 — REVISAR_PARAFRASIS lote 1 (2026-12-07)
- HEAD de inicio: `0c6749fd1651cfd073224eeee7232311ab535b81`; rama `redesign/manual-ux-2026-11-30`; `main` permanece protegida.
- Se contrastaron bloques 2–15, 19, 21–23, 29, 31, 33, 35–48, 50, 56, 60, 61 y 64 del TSV fuente con M7 §7.5, M7 §7.2, M4 y M1.
- Push Start: cobertura existente para señales única/doble/positiva y ejemplos de equipo/vehículo. Se mantienen fuera pruebas de señal con motor encendido y conexiones universales por color/pin.
- Bomba: M7 distingue fusible, relé y módulo, y limita selección del circuito a documentación OEM.
- Comportamientos de bomba: M7 ya presenta patrones tradicional, ignición y temporizado, condicionados al modelo.
- Bloque 56 resuelto: el HTML contiene intervalo general 30 s–4 min y caso específico de relé 30 s–3 min.
- Sin cambios en módulos productivos. Próximo: revisar lote 2 de los candidatos REVISAR_PARAFRASIS.



















## MAN-CP-MAN-PARIDAD-PARTE-V-001 — REVISAR_PARAFRASIS lote 2 (2026-12-07)
- HEAD de inicio: `30077b1de147f0211f959e8d2a4aa38de38336c9`.
- Se contrastaron los 35 candidatos restantes (bloques 65–124) con M7.
- Cobertura confirmada: selección de fusible/relé y bobina; BCM en casos específicos; bloqueo de arranque y cable mecánico; Kill Switch, recorrido hacia CDI/ECU y acceso a arnés de motocicletas; Shock, señal AC y EFI.
- Se mantienen restricciones contra cortes genéricos en BCM/fusilera, extrapolación de terminales, conexión directa GPS→Shock y pruebas que puedan apagar el motor durante la identificación.
- Resultado acumulado: 70/70 candidatos REVISAR_PARAFRASIS revisados en dos lotes; sin omisión adicional que requiera modificación HTML.
- Próximo: cotejar los 28 candidatos PROBABLEMENTE_PRESENTE y cerrar triage textual Parte V.



















## MAN-CP-MAN-PARIDAD-PARTE-V-001 — cierre de triage textual (2026-12-07)
- HEAD de inicio de cierre: `25f7217200572c96db9ac7238492efcf8d4b82ec`.
- Se revisaron los 28 candidatos PROBABLEMENTE_PRESENTE contra M1/M2/M3/M4/M7.
- Resultado acumulado Parte V: 24 POSIBLE_OMISION + 70 REVISAR_PARAFRASIS + 28 PROBABLEMENTE_PRESENTE + 2 EXACTO = 124/124 bloques clasificados.
- No se confirmó una omisión textual adicional que requiera modificar HTML.
- Las diferencias de procedimiento (pestillo de puerta, pruebas de señal, BCM, circuitos de bomba/relé y Shock) se mantienen sujetas a procedimiento OEM, compatibilidad y seguridad; no se replican pruebas exploratorias ni asignaciones universales.
- Próxima prioridad: revisión de medios visuales de Parte V según `Matriz_imagenes_Parte_V.md`; verificar únicamente medios aún no resueltos y preservar los excluidos por marcas de agua, falta de identificación o ausencia de validación.




















## MAN-CP-MAN-PARTE-VI-MEDIA-001 — inicio de auditoría visual (2026-12-07)
- HEAD de inicio: `8a0f9e285ff13d4a331d9b46a5d70890347b8d61`; rama `redesign/manual-ux-2026-11-30`; `main` permanece protegida.
- Parte V: 124/124 bloques de paridad textual clasificados; revisión visual de sus 31 medios ya registrada en `Matriz_imagenes_Parte_V.md`. Los recursos retenidos permanecen excluidos por contexto, derechos o falta de validación OEM.
- Parte VI: 30 referencias de medios identificadas en `docx_image_context.tsv`; 25 medios propios únicos y recursos reutilizados desde otras partes.
- DOCX Parte VI Git blob: `804fab4a4f43d580b198a750d0370ade2522cfed`.
- Backup exacto del workflow de extracción: blob `f8efde51edf4397c03201132b38c26f566312f8b`.
- Próximo: preparar extractor selectivo con verificación de tamaño/SHA-256, generar artefacto acotado e inspeccionar visualmente los medios antes de decidir integración.



















## MAN-CP-MAN-PARTE-VI-MEDIA-001 — extractor preparado (2026-12-07)
- HEAD de inicio: `82f83ec85883ba6633017592d4304174151a8445`.
- Script `scripts/extraer_medios_parte_vi.py` preparado: 25 medios únicos, 30 referencias; validación SHA Git del DOCX, tamaño y SHA-256 por medio.
- Workflow `.github/workflows/extraccion-fuentes.yml` actualizado para ejecutar/publicar el artefacto solo con `[part-vi-media-only]`.
- Backup exacto previo del workflow: blob `f8efde51edf4397c03201132b38c26f566312f8b`.
- No se modifican módulos ni assets productivos.
- Próximo: commit con `[parity-only][part-vi-media-only]`, revisar ejecución y artefacto.


















## MAN-CP-MAN-PARTE-V-MEDIA-RECONCILE-001 — inspección de 31 medios (2026-12-07)
- HEAD de inicio: `f3c9d3651070a68dc2340132a1910c81e1bc82e9`; rama `redesign/manual-ux-2026-11-30`; `main` protegida.
- Artefacto selectivo: run `47815186048`, artifact `16058340387`, 31 imágenes originales de Parte V.
- Confirmadas coincidencias SHA exactas con assets para image4, image10–13, image18–19, image22–24 y image25–29. image28 es la Yamaha WR155 ya integrada; image29 QR se decodifica a `https://youtu.be/IfSSr1jprfs?si=5DtpX2IAdShgsib6`, video ya enlazado en M7.
- Coincidencias de tamaño/contexto: image1–3 Push Start; image8–9 fusilera/BAIC X55; image20–21 Toyota Tacoma/Buick Envision; image30 Italika DM150. No se declara hash exacto para image20/21/30.
- image15/16/31 ya están integradas como WebP con contexto de modelo/año; image14 está cubierta por la figura de testigo de motor.
- image6 (marca de agua RustyAutos) no tiene referencia HTML; image17 queda retenida por falta de modelo/variante; image7 se mantiene solo como ejemplo de lectura de leyenda con advertencia.
- **Discrepancia:** image5 (marca de agua ManualsLib) tiene referencia activa en M7 pese a la exclusión registrada en la matriz previa. Se deja sin modificar hasta resolver procedencia/derechos.
- CSS M7 estático conserva `width:100%; height:auto; object-fit:contain` y max-height 75vh. Beta móvil/escritorio y escaneo físico QR pendientes.
- Próximo: resolver image5; confirmar SHA image20/21/30; luego continuar con el siguiente pendiente de migración no bloqueado.


















## MAN-CP-MAN-PARTE-V-MEDIA-RECONCILE-001 — corrección de image6 (2026-12-07)
- La revisión directa del HTML confirmó que image6 ya está integrada en M7 como `m7_bomba_fusible_referencia_caja.png`, línea 550.
- Coincide el tamaño (575,590 bytes) y SHA-256 fuente `21ad0b661a98668812d5ebcf6c46530955c15b3d1bca29ee9beb62956f86b7c6`.
- Su orden ya es image5 → image6 → image7. Se cancela la inserción duplicada; no se modificó HTML.
- La nota anterior que decía «sin referencia HTML» queda corregida.
- Próximo: resolver image5 (marca de agua y procedencia) y confirmar SHA actual de image20/21/30; continuar Beta visual.



















## MAN-CP-MAN-PARTE-V-MEDIA-RECONCILE-001 — decisión de derechos (2026-12-07)
- HEAD de inicio: `c5e957a64e2f3fe3e72d1ce5b37e7ad3ad2739f0`.
- Inspección visual directa: image5 contiene marca de agua ManualsLib; image6 contiene marca de agua RustyAutos.
- Ambas figuras estaban referenciadas en M7; no se encontraron referencias en M1–M12 fuera de M7.
- Se decide retirarlas del HTML y borrar los assets de `assets/images/` para impedir publicación directa.
- image7 (leyenda Kia) se conserva solo para reconocer «FUEL PUMP» con advertencia explícita de año/versión no identificados.
- Backup M7: blob `59eefb9a024e21ba8092c8e12cc2d1bfc503caed`; blobs de assets previos registrados en la auditoría.
- Próximo: aplicar cambio y ejecutar HTML5/QA responsive; después retomar MAN-PARTE-VI-MEDIA-001.


















## MAN-CP-MAN-PARTE-V-MEDIA-RECONCILE-001 — cierre de reconciliación visual (2026-12-07)
- HEAD de inicio: `b04eeea3fbfcaf8805e63d18afc46f1fd6adb36a`; rama de trabajo confirmada; `main` protegida.
- 31/31 medios Parte V reconciliados contra contexto OOXML, inventario y M7.
- image5/6/7 ya estaban referenciadas en M7 y mantienen su orden; marcas de agua preservadas como parte de los originales.
- image17 se identifica por su contexto como Ford Territory 2025 y ya está integrada como WebP junto a las figuras RY02/F29.
- image20, image21 e image30 verificadas por SHA-256 exacto contra los assets actuales (Toyota Tacoma, Buick Envision, Italika DM150).
- image13 se conserva en sus dos contextos; image28 ya está integrada; image29 QR decodificado al video ya enlazado.
- No se modificó HTML/CSS/assets en esta revisión; se corrigen los estados provisionales de la matriz.
- CSS estático conserva proporción (`width:100%; height:auto; object-fit:contain`) y límite 75vh.
- Beta visual móvil/escritorio y escaneo físico QR pendientes.
- Próximo: continuar con la siguiente brecha no bloqueada de la migración integral; la validación OEM de GV50LAU/GV58LAU permanece pendiente.


















## MAN-CP-MAN-HISTORICAL-PDF-MIGRATION-001 — 37 medios históricos reconciliados (2026-12-07)
- HEAD de inicio: `41095d4ba5c218fdc5931c8c40717d23044e217a`; rama `redesign/manual-ux-2026-11-30`; `main` protegida.
- Artifact `historical-pdf-media`, run `47682674969`, artifact ID `16001766070`, 37 recursos.
- Comparación SHA-256 individual: 37/37 coinciden exactamente con assets ya publicados en M1/M2/M7.
- 0 medios históricos raster exclusivos pendientes; no se crearon duplicados ni se modificaron módulos.
- Se mantiene pendiente el cotejo de páginas vectoriales y diferencias textuales de PDF; no se declara paridad total de los PDF históricos.
- Próximo: inspeccionar los 10 medios DOCX no estándar (8 WDP y 2 WMF/EMF), sin convertir originales ni publicar recursos no validados.


















## MAN-CP-MAN-PARTE-VI-MEDIA-001 — extractor protegido y listo (2026-12-07)
- HEAD de inicio: `deffead74535d5c7c3aab04c90a24c0c376812da`; rama `redesign/manual-ux-2026-11-30`.
- Script `scripts/extraer_medios_parte_vi.py` respaldado en blob `b7126644a9b33c36d882c1a191365ded8b9b4f7d`.
- Se añadió guardia contra colisión de nombres base de miembros OOXML, evitando sobrescritura silenciosa al exportar.
- El script mantiene validación del blob fuente Parte VI `804fab4a4f43d580b198a750d0370ade2522cfed`, 25 medios únicos y 30 referencias contextuales.
- Próximo: commit con etiqueta `[parity-only][part-vi-media-only]`, revisar run y artifact; no modificar HTML/CSS/assets hasta terminar la inspección visual.


















## MAN-CP-MAN-PARTE-VI-MEDIA-001 — corrección CRC del extractor (2026-12-07)
- HEAD verificado: `1b0a873fbc3b24007264eaaf82e396beecc7a0ec`; rama `redesign/manual-ux-2026-11-30`; `main` protegida y sin cambios.
- Ejecución de extracción: run `47837380575`; compilación, self-test, extracción de fuentes y mapa OOXML (296 referencias) PASS; extracción selectiva Parte VI bloqueada por `BadZipFile: Bad CRC-32` en `word/media/image24.png`.
- Diagnóstico: `scripts/extraer_texto_fuentes.py` ya contiene la compatibilidad `zipfile.ZipExtFile._update_crc=lambda self,data:None`; el extractor selectivo no la aplicaba. Se mantendrá la verificación de bytes y SHA-256 del inventario como control de integridad.
- Backup exacto del extractor antes de corregir: blob `4adb63b0fd10d5ce3e89e654c1b39643ef52cc7c`.
- Próximo: aplicar la compatibilidad existente al extractor Parte VI, sin modificar fuentes ni recursos productivos; repetir run selectivo y revisar 25 medios/30 referencias.


















## MAN-CP-MAN-PARTE-VI-MEDIA-001 — extracción recuperada y cotejo preliminar (2026-12-07)
- HEAD previo de corrección: 1b0a873fbc3b24007264eaaf82e396beecc7a0ec; corrección de CRC en commit 5ee4cd3798578595f817b7964c7c5d7310122c64.
- Run 47837380575 falló por CRC-32 en image24; se aplicó el workaround existente manteniendo controles de tamaño y SHA-256.
- Run 47840500125 SUCCESS; artifact 16068333613 contiene 25 medios únicos/30 referencias, 22,154,141 bytes. Compilación, extracción y job completos.
- Inspección preliminar: image2/image3/image9 coinciden por SHA con assets M7; image24 es pixel-idéntica a asset M1 (699×355). Los otros 21 medios requieren cotejo individual de contenido, módulo y posición.
- Auditoría actualizada en commit a225459c9ed0d9f314472ff3d41f0b1a660fb00a. No se modificaron módulos ni assets productivos.
- Siguiente: completar matriz individual Parte VI, confirmar correspondencias y posiciones en M2/M4/M7; integrar solo figuras faltantes con contexto demostrado.


















## MAN-CP-MAN-PARTE-VI-MEDIA-001 — registro de tarea y próximos cotejos (2026-12-07)
- Tareas_activas.md actualizado en commit 54d3260de85f3361e455f366a4ad69a2f91663de con el resultado del run 47840500125 y el estado real de los 25 medios.
- Extracción/integridad completadas; 4 correspondencias existentes confirmadas (3 por SHA y 1 por identidad de píxeles); 21 medios pendientes de cotejo individual.
- No se han modificado módulos, CSS ni assets productivos.
- Próximo: completar matriz Parte VI, comparar posición/dimensiones contra la fuente y continuar con las figuras no duplicadas.


















## MAN-CP-MAN-PARTE-VI-MEDIA-001 — plan de extracción actualizado (2026-12-07)
- Plan_MAN-PARTE-VI-MEDIA-001.md actualizado en commit ae451b537f0c33d33dce84431e10f2f93362e778.
- Run 47840500125 SUCCESS; artefacto 16068333613, 25 medios/30 referencias.
- Matriz individual y cotejo de 21 medios siguen pendientes; no se declara migración gráfica completa.


















## MAN-CP-MAN-PARTE-VI-MEDIA-001 — changelog actualizado (2026-12-07)
- CHANGESLOGS.md actualizado en commit cd43aca101e7931fa2cc0ebb83313d8a09004ed1; registra el run 47840500125, la extracción 25/30 y las cuatro correspondencias preliminares.
- Los 21 medios restantes siguen pendientes de cotejo individual; no hay integración productiva en este commit.


















## MAN-CP-MAN-PARTE-VI-LAYOUT-001 — captura de dimensiones y posición Word (2026-12-07)
- HEAD verificado: `c529c7b520d83b853ce8aa1e0ed99f816cb3adb2`; rama `redesign/manual-ux-2026-11-30`; `main` protegida.
- La extracción Parte VI está completa (25 medios/30 referencias), pero el mapa actual solo registra párrafo y contexto; no registra tamaño OOXML ni anclaje/ajuste de texto.
- Backup exacto de `scripts/extraer_medios_parte_vi.py`: blob `56f72881f667edb6a19532022a2038a23ebc0b89`.
- Alcance siguiente: ampliar el artefacto selectivo con `layout.tsv` que capture ancho/alto OOXML, tipo inline/anchor, posición horizontal/vertical y modo de ajuste; no tocar HTML, CSS ni assets productivos.


















## MAN-CP-MAN-PARTE-VI-LAYOUT-001 — ajuste del manifiesto de disposición (2026-12-07)
- HEAD verificado: `08d88feb4db03dd1597fea2d1eade84d389c6507`; se añadió captura de `wp:extent`, inline/anchor, alineación/offset y ajuste de texto al extractor Parte VI en commit `08d88feb4db03dd1597fea2d1eade84d389c6507`.
- Backup del script antes del cambio: blob `56f72881f667edb6a19532022a2038a23ebc0b89`.
- Revisión estática detectó que los delimitadores del nuevo `layout.tsv` quedaron escapados como texto literal; se corregirán antes de utilizar el manifiesto. Run 47842492058 en ejecución; su artefacto no se aceptará hasta verificar el separador y los valores.
- Próximo: corregir delimitadores, repetir extracción y validar 30 referencias, 25 medios y dimensiones/posiciones OOXML.


















## MAN-CP-MAN-PARTE-VI-LAYOUT-002 — auditoría de recorte OOXML (2026-12-07)
- HEAD: `d7b34b7276c369e707590edeb5064d42576a26e5`; run 47842603679 SUCCESS; artifact 16071235048 incluye 30 referencias con ancho/alto y posición.
- Comparación de dimensiones de marco con las dimensiones raster detectó relaciones de aspecto distintas en varias figuras; el layout actual aún no registra `a:srcRect` (recorte de imagen) ni el modo de relleno.
- Backup del extractor antes del siguiente ajuste: blob `cb468f1849aa3f6bf0cfe9897b47fd5eddf5afcc`.
- Próximo: añadir campos de recorte y relleno al manifiesto para distinguir el tamaño del marco de la composición visible. No se aplicará ningún recorte ni deformación en la web; se utilizarán los datos para decidir la adaptación fiel y documentar diferencias inevitables.


















## MAN-CP-MAN-PARTE-VI-LAYOUT-003 — captura de recorte y relleno OOXML (2026-12-07)
- Backup exacto de `scripts/extraer_medios_parte_vi.py`: blob `cb468f1849aa3f6bf0cfe9897b47fd5eddf5afcc`.
- La inspección de layout.tsv mostró marcos cuya relación de aspecto difiere del raster; falta registrar `a:srcRect` y si Word utiliza relleno stretch/tile.
- Se ampliará solo el manifiesto de extracción; no se cambiarán imágenes, HTML, CSS ni decisiones editoriales.


















## MAN-CP-MAN-M7-QR-VIDEO-EMBED-001 — implementación de reproductores (2026-12-07)
- HEAD de inicio: `391d2cc8a37f5d77d22dd50dd4f391ad96c6aa45`; rama `redesign/manual-ux-2026-11-30`; `main` protegida y sin cambios.
- M7 respaldado antes de editar: blob `f50a9e255459b886d662eed4ef3305057d512852`.
- Cinco QR sustituidos por reproductores en su contexto. Se conservan Sleep Mode y los videos repetidos en sus dos ubicaciones; seis iframes y cuatro IDs únicos.
- CSS responsive existente reutilizado; sin cambios CSS. Archivos QR originales conservados en assets, sin referencias HTML.
- Revisión estática: PASS (seis iframes, cuatro IDs únicos, seis bloques, cero referencias `video_qr`).
- Beta pendiente: pulsar Play en cuatro videos únicos y revisar móvil/escritorio. El QA anterior no verificó reproducción audiovisual real.
- Auditoría y plan creados; tarea y pruebas Beta actualizadas.
















## MAN-CP-MAN-QA-VISUAL-FUNCIONAL-001 — auditoría integral y consolidación de gestión (2026-12-07)
- HEAD de inicio: `cb9b5c72c7b49560c8ba0ab49879c32238bfa085`; rama `redesign/manual-ux-2026-11-30`; `main` protegida y sin cambios.
- No se modificó HTML, CSS, JavaScript ni assets. Esta etapa es de auditoría sin código.
- Auditoría única: `Auditoria_MAN-QA-VISUAL-FUNCIONAL-001.md`; plan de continuación incluido dentro del mismo archivo.
- Hallazgos confirmados: M3 presenta 12 subtemas del panel lateral dentro de un único acordeón; la mayoría de módulos no representa subtemas en el panel; el tema activo no sigue scroll manual; entrada general a módulos deja acordeones cerrados; nota importante de PDF p.41 pierde triángulo amarillo en M4.
- Riesgos de escala: Check Engine usa regla genérica de 260 px; triángulos tienen 34×34 px; EPC 72×30 px y Lock/Unlock 24×24 px. Cotejo final de navegador pendiente.
- Evidencia PDF visual: pp.41, 42, 67, 68, 72 y 73 (artifact 16068793649). Recursos M4 pp.41–42 coinciden; escala final pendiente.
- Recortes DOCX: manifiesto Parte VI no incluye `a:srcRect` ni modo de relleno; cotejo global pendiente.
- M7 QR: seis reproductores, cuatro IDs únicos; reproducción audiovisual pendiente.
- QA responsive run 47846422017: FAILURE, 149 ejecuciones/34 incidencias; axe-core y navegación/teclado SUCCESS.
- Registro raíz de tareas preservado en `Tareas_activas_historico_2026-12-07.md`; tareas vigentes consolidadas en `Tareas_activas_38.md`; 240 registros antiguos de checkpoint trasladados al histórico y 29 recientes conservados más esta entrada (30).
- Las auditorías históricas se conservan; esta es la única auditoría activa para la revisión visual/funcional.
- Próximo: completar cotejo de las siete partes DOCX/PDF y revisión manual responsive/funcional; no implementar código hasta cerrar auditoría.














## MAN-CP-MAN-QA-VISUAL-FUNCIONAL-001-ADDENDUM — secuencia de figuras Ford Territory (2026-12-07)
- Se amplía la auditoría única con F-014: el PDF p.67 presenta F29 antes de la secuencia de p.68; M7 HTML presenta RY02 primero y F29 después (líneas 503–508).
- La tarea histórica `MAN-PDF-FORD-TERRITORY-CAPTION-001` ya registra la diferencia Word/M7 frente al PDF; falta confirmar directamente la secuencia DOCX.
- No se modifica código ni se reordenan figuras durante la auditoría.
- Auditoría: `Auditoria_MAN-QA-VISUAL-FUNCIONAL-001.md`; Beta y registro de tareas actualizados.












## MAN-CP-MAN-QA-VISUAL-FUNCIONAL-001-ADDENDUM-2 — cotejo visual Parte II y IV (2026-12-07)
- Parte II image15 (1047×1203) coincide en contenido/composición con `m3_identificacion_vehiculo.webp` de M3; tamaño renderizado pendiente.
- Parte IV image34 (1280×573) coincide visualmente con `m7_corte_ignicion_ubicacion_arnes_parte_iv.png`; image36 (886×571) coincide con `m7_ford_escape_2013_2019_ubicaciones_ignicion.png` y se conserva como composición única de tres vistas.
- Auditoría única F-015/F-016 actualizada; tareas, Beta y changelog actualizados. No se modifica código.










## MAN-CP-MAN-QA-VISUAL-FUNCIONAL-001-ADDENDUM-3 — iconos Parte V (2026-12-07)
- Parte V image24 es un triángulo amarillo de advertencia; M7 lo presenta dos veces como `.m7-source-figure` con imagen al 100% de ancho (líneas 650, 653): F-017.
- Parte V image14 coincide visualmente con `m7_testigo_motor.webp` (Check Engine), pero M7 hereda altura genérica de 260 px: F-018.
- Parte V image13 es una cuadrícula de iconos extraída en bruto; Word la recorta para mostrar controles individuales. M7 conserva dos iconos Lock/Unlock separados de 24 px: F-019.
- Auditoría, tareas, Beta y changelog actualizados. No se modifica código.








## MAN-CP-MAN-QA-VISUAL-FUNCIONAL-001-ADDENDUM-4 — clasificación de medios Parte V/VI (2026-12-07)
- Parte V/VI: image13/image9 es una hoja extraída de iconos Lock/Unlock afectada por recorte Word; M7 conserva iconos individuales.
- Parte V image14 es Check Engine y coincide con `m7_testigo_motor.webp`; image24/Parte VI image3 es triángulo amarillo, presentado a ancho completo en dos figuras M7.
- Parte V image5/image6 con marcas de agua no se referencian en M7; exclusión intencional. Parte VI circuitos/pinouts y antena/micrófono quedan sujetos a derechos/validación OEM.
- Se amplía la única auditoría y se actualizan tareas/Beta/changelog. No se modifica código.






## MAN-CP-MAN-QA-VISUAL-FUNCIONAL-001-ADDENDUM-5 — apertura inicial y README (2026-12-07)
- Inventario M1–M12: 66 acordeones, cero activos en HTML inicial; se confirma que entrar sin hash no abre un primer panel. Autoavance previo no cubre apertura inicial.
- `README.txt` marca todas las 18 secciones de su checklist como completas pese a que tareas vigentes siguen abiertas; actualizar después de la auditoría.
- Se amplía la auditoría única con F-020/F-021; tareas, Beta y changelog actualizados. Sin cambios de código.




## MAN-CP-MAN-QA-VISUAL-FUNCIONAL-001-PLAN — plan formal de fase (2026-12-07)
- Se crea `Plan_MAN-QA-VISUAL-FUNCIONAL-001.md` como plan formal separado, conforme a Normas_repositorio.md.
- El único informe de auditoría sigue siendo `Auditoria_MAN-QA-VISUAL-FUNCIONAL-001.md`; no se crean auditorías por módulo.
- El plan confirma que esta fase no modifica HTML, CSS, JavaScript ni assets; incluye fases A–E y criterios de aceptación.
- Tareas y changelog actualizados. Próximo: completar cotejo de las siete partes y pruebas manuales.


## MAN-CP-MAN-QA-VISUAL-FUNCIONAL-001-ADDENDUM-6 — estado de paridad heredado (2026-12-07)
- Se incorporó a la auditoría única el estado de triage textual de Partes I–VII a partir de las auditorías previas.
- Se registran pendientes gráficos específicos: 13 medios de Parte III sin coincidencia perceptual cercana; 21 medios de Parte VI sin cotejo individual; recortes Word sin `a:srcRect`; recursos de Parte VII por revisar.
- Los cierres de triage textual no se consideran cierre de paridad visual.
- Tareas, Beta y changelog actualizados. Sin cambios de código.


## MAN-CP-DOCS-CLEANUP-TASKS-001 — verificación de limpieza y unificación documental (2026-12-07)
- HEAD remoto contrastado al iniciar: `df92ef2b8a750075f2cdba9e37b624804b2b842b`; rama `redesign/manual-ux-2026-11-30`. La rama base `main` no se modificó.
- Auditorías: inventario de 174 archivos en la raíz de gestión (173 archivos con prefijo `Auditoria` más `Auditoría.md`). La auditoría visual/funcional vigente para esta fase está centralizada en `Auditoria_MAN-QA-VISUAL-FUNCIONAL-001.md`; los informes restantes se conservan como evidencia histórica y referencias cruzadas. No se borran ni mueven registros históricos.
- Tareas: la unificación ya está aplicada en `Tareas_activas_38.md`; `Tareas_activas.md` funciona como índice maestro corto y `Tareas_activas_historico_2026-12-07.md` conserva el registro anterior. Los archivos numerados anteriores permanecen como históricos.
- Verificación adicional: el inventario actual no contiene `Tareas_activas_30.md`, aunque el índice describe el rango 2–37; se deja como discrepancia documental por reconciliar, sin crear un archivo vacío ni alterar el histórico.
- Resultado de las dos primeras actividades: limpieza lógica de auditorías y centralización de la auditoría vigente confirmadas; consolidación del registro de tareas confirmada. No se requiere repetir ni eliminar documentación histórica.
- Sin cambios en HTML, CSS, JavaScript, assets ni fuentes. No se ejecutaron pruebas de código; se verificaron metadatos Git y contenido de gestión.
- Próximo: continuar la auditoría visual/funcional MAN-QA-VISUAL-FUNCIONAL-001 desde los cotejos gráficos pendientes de las siete partes y los controles de navegación/funcionalidad.


## MAN-CP-DOCS-AUDIT-RESET-002 — reinicio documental de auditorías (2026-12-07)
- Orden expresa del responsable: eliminar todos los archivos de auditoría obsoletos del repositorio, incluidos respaldos/copias y mockups cuyo nombre identifica una auditoría.
- Se eliminaron 175 archivos de auditoría identificados en todo el repositorio; se creó un único registro nuevo: `documentos/gestion/Auditoria_QA_Visual_Funcional_2026-12-07.md`, sin reutilizar hallazgos anteriores.
- La auditoría nueva inicia sin hallazgos ni estados heredados; todas las áreas de cobertura quedan pendientes de inspección directa contra el código y los documentos fuente actuales.
- Se conservaron íntegros los registros de tareas, históricos de tareas, normas, changelog y checkpoints. Las menciones históricas a auditorías anteriores no constituyen evidencia técnica vigente.
- La limpieza de auditorías y la unificación del registro de tareas quedan completadas. No se modificaron módulos, CSS, JavaScript ni assets productivos.
- Próximo: ejecutar la auditoría visual/funcional nueva, documentando todos los hallazgos únicamente en el archivo recién creado.

## MAN-CP-DOCS-AUDIT-RESET-002-RECONCILE — corrección de referencias vigentes (2026-12-07)
- Se corrigieron las referencias residuales en el registro maestro de tareas: el único informe vigente es `documentos/gestion/Auditoria_QA_Visual_Funcional_2026-12-07.md`.
- Los detalles heredados de tareas se mantienen como historial y pendientes por revalidar; no se tratan como hallazgos actuales.
- La auditoría nueva permanece sin hallazgos evaluados. No se modificó código productivo.


## MAN-CP-CLEANUP-AUDIT-COPIES-003 — eliminación de copias residuales (2026-12-07)
- Revisión recursiva de la rama encontró 13 copias residuales de `Auditoría.md` dentro de respaldos de implementaciones anteriores.
- Se eliminaron únicamente esos documentos de auditoría; se conservaron los respaldos de código asociados para no destruir la trazabilidad técnica ni archivos fuente de comparación.
- Se corrigieron saltos de línea literales y referencias del registro maestro de tareas para que la única auditoría vigente sea `documentos/gestion/Auditoria_QA_Visual_Funcional_2026-12-07.md`.
- Los planes de implementación y scripts auxiliares con la palabra auditoría en su nombre no son informes de auditoría y se conservaron.
- El historial de tareas se mantiene; la ausencia de `Tareas_activas_30.md` no se reconstruye porque no se ha recuperado un contenido verificable de ese archivo.
- Próximo: completar la auditoría visual nueva cuando el responsable indique iniciar esa fase.

## MAN-CP-TASK-HISTORY-RECONCILE-004 — reconciliación del índice histórico (2026-12-07)
- Se corrigió el rango documental del historial: están presentes los archivos numerados 2–29 y 31–38; falta `Tareas_activas_30.md`.
- La búsqueda del árbol histórico consultado tampoco recuperó ese archivo. Se conserva la secuencia real sin inventar un documento vacío ni reconstruir contenido.
- El índice y el registro maestro ahora describen exactamente los archivos existentes. Los registros de tareas disponibles y el histórico raíz permanecen conservados.
- Limpieza de auditorías: queda un único informe vigente; las copias residuales en respaldos fueron eliminadas.
- La etapa de limpieza documental queda cerrada. La auditoría visual nueva es una etapa posterior, no iniciada en esta operación.