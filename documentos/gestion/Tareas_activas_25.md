# Tareas activas — continuación 25

Repositorio: infogpstech/Manual  
Rama: redesign/manual-ux-2026-11-30  
Base protegida: main (NO MODIFICAR).

## Cierre anterior
- MAN-UX-TOOLS-IMG-001: COMPLETADA. M5 QA responsive PASS; multímetro SVG original de proyecto (commit 18f5897); no requiere licencia de tercero.
- La image8 de Parte V es una fotografía de caja de fusibles/conector y conductores, no un esquema de relé. Se asigna a M7 bomba/fusilera en MAN-UX-PARTV-IMG-006D, pendiente OEM/derechos; no publicar como pinout universal.

## MAN-UX-SOURCE-EXTRACT-TRIGGER-001 — activar extracción de nuevas fuentes
- Estado: implementación del trigger y artefacto de texto realizada; ejecución Actions pendiente.
- Los documentos Dashcam JC371 Manual v2 y GPS Tracker ST (DOCX/PDF) se añadieron en commit 8279f285, pero el workflow `.github/workflows/extraccion-fuentes.yml` no se ejecutó porque `documentos/fuentes/**` no está en `on.push.paths`.
- Cambio previsto: añadir `documentos/fuentes/**` al trigger.
- Añadir artefacto `fuentes-texto-trazabilidad` con `*.txt` y `*.tsv`, manteniendo `fuentes-extraidas` completo.
- Ejecutar el workflow y comprobar que los cuatro documentos nuevos aparecen en la extracción, que `docx_image_context.tsv`/`inventario_medios_fuentes.tsv` contienen sus medios y que los integradores idempotentes no alteran HTML/assets ya publicados.
- Aceptación: Actions SUCCESS; artefactos completos y texto/TSV accesibles; cero commits automáticos de cambios duplicados; rama base main intacta.


### Implementación del trigger — 2026-12-03
- `.github/workflows/extraccion-fuentes.yml` ahora incluye `documentos/fuentes/**` en `on.push.paths`.
- Se conserva `fuentes-extraidas` y se añade `fuentes-texto-trazabilidad` con `extraccion/*.txt` y `extraccion/*.tsv`.
- Backup workflow anterior: blob 9ae4722228b0f88e2a257ccbb61dd721c211e51b. Nuevo blob: 52476c81308b1f460aefac23f302eb1448edabe4.
- La ejecución del workflow y la comprobación de idempotencia quedan pendientes.

### Incidencia de QA — 2026-12-03
- Estado: EN CORRECCIÓN; extracción correcta, workflow bloqueado por falso negativo del integrador.
- Run: 47127959034. DOCX/PDF, mapeo e inventario completados; 296 referencias DOCX, 645 filas, 0 errores. Artefactos no publicados por fallo posterior.
- Hallazgo completo: documentos/gestion/Auditoria_MAN-UX-SOURCE-EXTRACT-TRIGGER-001.md.
- Respaldo del integrador: blob 7665a85d91621a108dc42854449b86d27defd14b.
- M3 ya contiene inserciones exactas de image16/image17; CSS tiene cada selector una vez y ambos assets existen. La comparación inversa del script retira RULE17 pero no RULE16; la condición de idempotencia no reconoce las reglas CSS existentes.
- Corregir detección de estado existente y comparación de cambios CSS sin duplicar reglas. No modificar contenido productivo si supera la verificación.
- Repetir workflow y comprobar artefactos completos y TXT/TSV; revisar que los integradores no generen commits duplicados.


### Corrección del integrador — 2026-12-03
- Estado: CORRECCIÓN IMPLEMENTADA; QA de repetición pendiente.
- Se actualiza scripts/integrar_infografia_m3.py para reconocer el estado actual de M3, comprobar los assets y selectores CSS únicos, y omitir la integración duplicada.
- Se evita anexar reglas CSS duplicadas; la comparación inversa elimina todas las reglas nuevas de la ejecución y verifica igualdad exacta del resto.
- Respaldo: blob 7665a85d91621a108dc42854449b86d27defd14b.
- No se modifica HTML/CSS/assets productivos. Ejecutar py_compile y workflow por push; comprobar artefactos y demás integradores.


### Activación de QA del integrador — 2026-12-03
- La corrección del integrador se publicó en d70e60c, pero no activó el workflow porque ese script no estaba en on.push.paths.
- Se incorpora scripts/integrar_infografia_m3.py al filtro de rutas y al comando py_compile del workflow.
- Respaldo workflow: blob 52476c81308b1f460aefac23f302eb1448edabe4.
- QA por push pendiente: compilación del integrador, ejecución completa, artefactos y verificación de idempotencia.


### Incidencia adicional — integrador de recepción/identidad M3 — 2026-12-03
- Estado: EN CORRECCIÓN.
- Run 47128863827: extracción y mapeo PASS; inventario 645 filas/0 errores; image16/image17 PASS; falla image14/image15 por comparación inversa HTML.
- Auditoría detallada: documentos/gestion/Auditoria_MAN-UX-RECEPTION-IMG-009C-INTEGRATOR.md.
- Respaldo del script: blob a08f828742611520ece101683ff01b07e1219dc0.
- Las dos inserciones ya existen exactamente una vez en M3. El script elimina también las inserciones preexistentes durante su comparación inversa; debe eliminar solo las agregadas durante esta ejecución.
- CSS tiene reglas existentes para ambos selectores; el selector de recepción aparece en reglas base, editorial y media query. No agregar reglas duplicadas ni alterar esos estilos.
- Corregir idempotencia y comparación; validar IDs, alt, referencias y WebP antes de omitir commit duplicado.


### Corrección del integrador image14/image15 — 2026-12-03
- Estado: IMPLEMENTADA; QA por push pendiente.
- El integrador ahora compara inversamente solo inserciones HTML nuevas, preservando las que ya pertenecen al archivo base.
- Reconoce los dos assets WebP existentes con dimensiones esperadas y selectores CSS preexistentes. No duplica selectores ni altera reglas responsive/editoriales.
- Respaldo exacto: blob a08f828742611520ece101683ff01b07e1219dc0.
- Se agrega scripts/integrar_imagenes_recepcion_m3.py al filtro de rutas y a py_compile del workflow.
- Ejecutar Actions; verificar paso de integrador, pasos restantes y artefactos.




### Resolución del bloqueo del integrador de seguridad/encendido — 2026-12-03
- Run 47129713277: extracción, mapeo (296 referencias) e inventario (645 filas, 0 errores) PASS; fallo por ancla HTML obsoleta en scripts/integrar_imagenes_seguridad_m3.py.
- M3 ya contiene las cuatro imágenes dentro de figuras semánticas, una referencia por recurso; los cuatro WebP existen. MAN-UX-RECEPTION-IMG-009D ya constaba cerrada en commit 80b045d y Actions 46794312159 SUCCESS.
- El integrador se convierte en auditor idempotente y deja de intentar insertar una cuadrícula duplicada. Valida hash/dimensiones fuente, WebP, alt, referencias únicas, figuras e IDs.
- Respaldo del script: blob 37c9cb2430992bf7eb4e1366e2b86d6ffb0c00cc.
- QA de repetición y revisión de los integradores restantes pendiente.



### Cobertura de CI del integrador de seguridad/encendido — 2026-12-03
- El script se había ejecutado por un push documental, pero no figuraba en on.push.paths ni en py_compile.
- Se incorpora scripts/integrar_imagenes_seguridad_m3.py a ambos bloques para que cambios futuros activen y validen el auditor.
- Backup workflow: blob 9f23e77fe9a97424a80f2e1ea394a8e23b304b4f.
- Repetir workflow completo pendiente.



### Corrección preventiva del integrador WMF/EMF — 2026-12-03
- La ejecución anterior de extracción no alcanzó este paso. La auditoría del código detecta que busca un grid/ancla antiguos aunque las dos imágenes ya están en figuras de M3.
- Tarea 009E cerrada históricamente (commit 48af679c; Actions 46795675689 SUCCESS). No se debe insertar otra copia.
- Script convertido en auditor idempotente; valida hash fuente, WebP, alt, referencia única, figure e IDs.
- Respaldo: blob 034debf0fdc7944fa39f164e1a7047c3044cdba3.
- Se incorpora a on.push.paths y py_compile. QA pendiente.



### Corrección preventiva del integrador del formulario — 2026-12-03
- El M3 actual contiene la imagen única y el enlace «Ver formulario ampliado»; la inserción HTML original no contemplaba ese enlace y podía fallar idempotencia.
- Tarea 009F ya cerrada: navigation 115/115, responsive 67/67, axe 0 violaciones y Pages SUCCESS.
- Se reemplaza el integrador por auditor de hash, dimensiones, WebP, alt, contenedor, enlace seguro, CSS e IDs; sin cambios productivos.
- Respaldo: blob 21417d5eec9bbe55ba8ceb05c1b2de216c62bed4.
- Se añade a on.push.paths y py_compile. QA pendiente.




### Incidencia del integrador de herramientas M5 — 2026-12-03
- Estado: CORRECCIÓN IMPLEMENTADA; QA de repetición pendiente.
- Run 47131638220: extracción/mapeo/inventario PASS; integradores M3 hasta formulario PASS; M5 falla por condición antigua de integración parcial.
- M5 ya contiene cutter, pelacables, crimpadora y otras herramientas en secciones actuales. Se sustituye la inserción por auditor idempotente de fuente, WebP, referencias, alt y encabezados.
- Respaldo: blob 455a7d37a73fa51bc92f863d1fe994572e3c927d.
- Se agrega script a on.push.paths y py_compile. Repetir workflow para llegar a M7 y publicar artefactos.



### Incidencia del integrador M7 Sleep Mode — 2026-12-03
- Estado: corrección implementada; QA por push pendiente.
- El integrador anterior intentaba regenerar el WebP compuesto de candados que ya fue retirado por indicación del usuario.
- M7 usa los dos PNG individuales lock/unlock inline y m7_testigo_motor.webp; se preservan sin cambios.
- El script se convierte en auditor idempotente que valida fuente image14, PNG/WebP, referencias únicas, alt, IDs y ausencia del WebP compuesto.
- Respaldo: blob 32ef4beddc6a1a65f8505f5ba91b7d411148b99c.
- Se añade a on.push.paths y py_compile. Ejecutar workflow completo y comprobar artefactos.


### Retirada de dependencia de LibreOffice — 2026-12-03
- Los integradores WMF/EMF ahora validan assets ya publicados y no ejecutan conversión vectorial.
- Se elimina el paso apt-get LibreOffice Draw del workflow; no afecta extracción DOCX/PDF ni rasterización PDF con PyMuPDF.
- Respaldo workflow: blob 268f9f938938f7e85fe7bbcdabbfe5c7b1dcb072.
- QA completo por push pendiente.



### MAN-UX-SOURCE-EXTRACT-TRIGGER-001 — CERRADA — 2026-12-03
- Run 47132772301 SUCCESS y dynamic 47132768904 SUCCESS.
- Prueba local del extractor PASS: 645 referencias, 524 archivos únicos, 97 referencias duplicadas reutilizadas.
- Extracción DOCX/PDF y mapa de imágenes PASS: 296 referencias DOCX.
- Inventario PASS: 645 filas; 293 PDF únicos nuevos; 24 páginas fallback; 261 medios DOCX; 97 duplicados; 0 errores.
- Todos los integradores 009C/009D/009E/009F, herramientas M5 e iconos M7 PASS; paridad Word/HTML PASS; artefactos publicados.
- Artefactos 15739955147 (texto/trazabilidad) y 15738585405 (fuentes extraídas).
- Se completó auditoría de fuente ST-907 y JC371; ver documentos/gestion/Auditoria_MAN-UX-ST907-JC371-SOURCES-001.md. M11/M12 tienen planes separados y no se han implementado todavía.
- Próximo: revisar/retirar contenido de programación SMS GPS y continuar las tareas editoriales y gráficas registradas.

