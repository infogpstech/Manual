# Tareas activas — continuación 33

Repositorio: infogpstech/Manual  
Rama: `redesign/manual-ux-2026-11-30`  
Base protegida: main (NO MODIFICAR).  
Fecha: 2026-12-04.

## MAN-UX-DASHCAM-LOGO-ALT-013 — corregir texto alternativo del logotipo M12
- **Fase:** corrección editorial/accesibilidad puntual.
- **Estado:** COMPLETADA para corrección y QA automatizado; lector de pantalla manual pendiente en Beta.
- **Hallazgo:** `modulos/modulo12.html`, línea 117, publica `dashcam_f13fc07518582860.webp` (logotipo TRACKLINK) con un alt que copia texto de «Consideraciones finales».
- **Requisito:** cambiar únicamente el atributo `alt` a «Logotipo Tracklink.».
- **Restricciones:** conservar la imagen y su ruta; no sustituirla por image33, cuya variante oficial no está confirmada.
- **Auditoría:** `Auditoria_MAN-UX-DASHCAM-LOGO-ALT-013.md`.
- **Plan:** `Plan_MAN-UX-DASHCAM-LOGO-ALT-013.md`.
- **Respaldo exacto de M12:** blob `3b8b18632e4621cbaebe9a1a3ca3a4046a946c4e`.
- **Aceptación:** diff de M12 limitado al alt; comparación inversa, revisión de HTML/atributos y Code Review favorable; responsive, navegación, axe y Pages revisados.
- **Commit de auditoría/plan:** `f04af6f4bf53ab89bbc8a32ded8455fce2c665f5`.
- **Commit funcional:** `43c806bf43d6afc613acce30a753679831f988e6`.
- **QA:** run `47360317030` SUCCESS; responsive 84/84, navegación 156/156, axe 26 escaneos/0 violaciones/0 críticos-serios. REVIEW global por incomplete en otros módulos y M12 móvil; sin violación axe.
- **Code Review:** favorable. Diff productivo limitado al atributo alt.
- **Pendiente externo:** prueba manual de lector de pantalla en Beta. Pages no tuvo workflow asociado confirmado.


## MAN-UX-DASHCAM-AI-010 — revisión ampliada y alt de ilustración
- **Fase:** cotejo visual/procedencia y corrección editorial puntual.
- **Estado:** COMPLETADA para corrección, Code Review y QA automatizado; lector de pantalla manual pendiente en Beta.
- **Evidencia:** artefactos de medios 15802034200 y trazabilidad 15801679217; 33 medios raster revisados en hoja de contacto y 11 inspeccionados individualmente.
- **Hallazgo corregido:** image27/image29 es una ilustración pixelada de carretera, duplicada por SHA; M12 conserva una sola referencia y el alt ahora la identifica como ilustración.
- **Figuras técnicas retenidas:** image9, image13, image14, image15, image23 e image30 tienen advertencia IA en el alt de origen y carecen de validación OEM independiente. No usarlas como autoridad técnica ni eliminarlas/sustituirlas sin una fuente aprobada.
- **Logotipo:** image32 ya corregido por MAN-UX-DASHCAM-LOGO-ALT-013; image33 variante no confirmada, no usar.
- **Auditoría:** `Auditoria_MAN-UX-DASHCAM-AI-010.md`; **Plan:** `Plan_MAN-UX-DASHCAM-AI-010.md`.
- **Respaldo exacto M12:** blob `0bc2931355a29cf754bd3b92e165fa17cc261a54`.
- **Implementación:** cambio exclusivo del alt a «Ilustración de una carretera sinuosa entre árboles y montañas.»; referencia única y asset preservados.
- **QA:** run `47361529170` SUCCESS; responsive 84/84, navegación 156/156, axe 26 escaneos/0 violaciones/0 hallazgos fatales; estado REVIEW por 7 escaneos con comprobaciones incomplete no confirmadas (M2, M7, M8, M10 y M12).
- **Code Review:** favorable; diff productivo limitado al atributo alt.
- **Pendiente:** validación técnica/procedencia OEM de seis figuras; prueba manual de lector de pantalla en Beta.


## MAN-UX-ST907-IMG-014 — corregir correspondencia de imagen del arnés M11
- **Fase:** corrección visual/editorial puntual.
- **Estado:** COMPLETADA para implementación, Code Review y QA automatizado.
- **Hallazgo:** la figura anterior mostraba la unidad ST-907, pero su alt y pie describían unidad y arnés. El diagrama existente `assets/images/imagen st907_referencia_arnes2.png` representa el conector y sus conductores, por lo que corresponde a la sección 11.2.
- **Alcance aplicado:** cambio de `src`, alt y pie de la figura, y separación del cuadro flex para permitir escala completa en móvil. Se conservan texto y tabla de pines; no se añaden ni modifican assets.
- **QA:** run `47365727349` SUCCESS; responsive 84/84, navegación 156/156, axe 26 escaneos/0 violaciones/0 fatales; M11 sin incomplete. Pages build/deploy SUCCESS.
- **Code Review:** favorable; diff de producción limitado a la figura y su presentación.
- **Respaldo M11:** blob `582d4efd6328fbd3798a626bc1bced54266d6ec9`.
- **Auditoría:** `Auditoria_MAN-UX-ST907-IMG-014.md`; **Plan:** `Plan_MAN-UX-ST907-IMG-014.md`.


## MAN-UX-DASHCAM-ALT-015 — normalizar alt de figuras M12
- **Fase:** accesibilidad editorial.
- **Estado:** COMPLETADA para implementación, Code Review y QA automatizado; prueba manual con lector de pantalla pendiente en Beta.
- **Alcance:** corregir exclusivamente los alt de image9, image13, image14, image15 e image23; image30 ya tiene una descripción adecuada y no se modifica.
- **Criterio:** descripciones visuales breves, específicas y sin duplicar el texto técnico contiguo.
- **Resultado:** diff de M12 limitado a cinco atributos alt; assets y rutas preservados.
- **QA:** run `47365406208` SUCCESS; responsive 84/84, navegación 156/156, axe 26 escaneos/0 violaciones/0 fatales; REVIEW por 7 incomplete en M2/M7/M8/M10/M12. Pages build/deploy SUCCESS.
- **Code Review:** favorable. Prueba manual con lector de pantalla pendiente en Beta.
- **Auditoría:** `Auditoria_MAN-UX-DASHCAM-ALT-015.md`; **Plan:** `Plan_MAN-UX-DASHCAM-ALT-015.md`.


## MAN-ELECTRICAL-CONTENT-102 — migración prioritaria de electrónica vehicular y procedimientos
- **Fase:** migración documental prioritaria, antes de la auditoría editorial final.
- **Estado:** EN EJECUCIÓN; lote 1 de fundamentos conceptuales de M1 COMPLETADO tras QA y Code Review. Migración documental integral sigue abierta.
- **Requisitos iniciales:** ampliar fundamentos de corriente continua, voltajes habituales, batería, fusileras, fusibles, relés, alimentación, masa, ignición y componentes relevantes; explicar función y ubicación habitual. Migrar contenido faltante de PDF/DOCX, especialmente identificación de líneas y tipos de corte documentados.
- **Requisitos derivados:** cotejo por párrafo/figura; no duplicar contenido; preservar diagramas y orden de fuente; no universalizar colores/pines/ubicaciones; mantener procedimientos vigentes y recomendación de no desconectar batería; respetar compatibilidad y validación OEM.
- **Auditoría:** Parte I incluye fundamentos eléctricos y lista procedimientos de apagado; M4 cubre parcialmente 12/24 V, batería y relé; M5 cubre multímetro; M7 cubre relé de corte de ignición y advertencias de compatibilidad. Paridad total aún no demostrada.
- **Auditoría:** `Auditoria_MAN-ELECTRICAL-CONTENT-102.md`; **Plan:** `Plan_MAN-ELECTRICAL-CONTENT-102.md`.
- **Orden de ejecución:** fundamentos eléctricos → procedimientos faltantes y diagramas → disposición responsive de imágenes → acordeón automático → mockups editoriales M1–M12 → auditoría integral final.
- **Lotes completados:** M1 fundamentos; M8 diagnóstico de consumo/carga; M4 función de apertura GV300; M7 criterios de corte de bomba/ignición/motocicletas; M12 deduplicación. Todos con QA y Code Review documentados.
- **Lote 6 en ejecución:** M7 ampliado con guía de localización documental de fusibles/relés de bomba e ignición, señales de BCM y cierre centralizado. QA pendiente.
- **Pendientes prioritarios:** auditar e integrar con criterio las imágenes de Parte V (fusileras, BCM, relé IG1 y arneses); continuar paridad textual/visual del resto de DOCX/PDF y completar procedimientos específicos que falten.
