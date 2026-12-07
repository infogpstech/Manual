# Plan — MAN-HISTORICAL-PDF-MIGRATION-001

- Rama de trabajo: `redesign/manual-ux-2026-11-30`; base `main` protegida.
- Fuentes: `documentos/fuentes/historico/Manual Borrador I.pdf` (26 páginas) y `Manual Borrador II.pdf` (28 páginas).
- Fuentes vigentes de contraste: `Manual Borrador_parte I–VII.docx` y módulos M1–M12.

## Objetivo
Determinar qué contenido textual y gráfico de los dos PDF históricos sigue vigente y no está representado en las fuentes Word actuales ni en el manual web. No duplicar versiones anteriores ni reintroducir instrucciones reemplazadas.

## Revisión textual inicial
- Se recuperaron 54 páginas con capa de texto; el informe OCR no reporta páginas sin texto ni necesidad de OCR en estos dos archivos.
- La comparación página→DOCX vigente vincula el PDF histórico I con Partes I–III y el histórico II con Partes II–VII.
- Los casos de menor similitud se contrastaron manualmente: inspección exterior (histórico I p.25) ya está en M3; prevención de cortocircuito y técnica de herramientas (histórico II pp.3–4) están en M5; empalme Wester Short (histórico II p.15) está en M4.
- La versión histórica incluye medidas y procedimientos anteriores que no deben reintroducirse si la fuente Word vigente los actualizó (por ejemplo, longitud fija de pelado en el Wester Short).

## Medios gráficos
- Inventario: histórico I, 11 medios PDF únicos; histórico II, 26 medios PDF únicos. Otros recursos se registran como duplicados reutilizados o páginas sin figuras independientes.
- No se declara la migración visual completa hasta inspeccionar los 37 medios únicos y cotejarlos con los assets Word/HTML actuales.

## Criterios de decisión
1. Migrar solo contenido vigente y exclusivo, con trazabilidad de página y contexto.
2. Registrar como supersedido lo que ya está representado o fue reemplazado por la fuente Word vigente.
3. No reutilizar diagramas eléctricos históricos si la variante/modelo no es identificable o el recurso puede inducir a una conexión universal.
4. No publicar fotografías con datos personales/IMEI/SIM ni recursos sin derechos/procedencia suficiente.

## Estado
- Cotejo textual preliminar: completado a nivel de página/sección; sin nuevas instrucciones exclusivas confirmadas.
- Cotejo visual: pendiente de artefacto selectivo de 37 medios únicos.
- No se inicia aún auditoría visual/editorial global.


## Preparación de medios (2026-12-06)
- Se añadió al workflow el artefacto historical-pdf-media para publicar exactamente 37 medios PDF únicos (11 del histórico I y 26 del histórico II), con índice TSV y verificación de archivos.
- La inspección visual de los 37 medios queda pendiente; no se declara la migración histórica completa.


## Incidencia de ejecución del artefacto (2026-12-06)
- El run 47681791751 se detuvo en el integrador M4/M7 por un NameError en el log del QR, antes de preparar/publicar los 37 medios históricos.
- Se corrigió la variable de dimensiones y el siguiente run debe publicar el artefacto historical-pdf-media.


## Corrección de nombres del artefacto histórico (2026-12-06)
- El primer artefacto registró 37 filas pero publicó 36 archivos: el sufijo endswith("I.pdf") asignó ambos documentos al prefijo historico_I y una imagen se sobrescribió.
- Workflow corregido para comparar el nombre completo del documento, comprobar nombres únicos y exigir que el número de archivos publicados coincida con el inventario.
- Se repetirá la publicación antes de iniciar el cotejo visual; el artefacto anterior no se considera completo.


## Comparación cruzada de imágenes preparada (2026-12-06)
- Workflow ampliado para publicar 221 medios DOCX verificados, 10 medios DOCX no estándar (8 WDP y 2 WMF/EMF) y todas las imágenes referenciadas actualmente por M1–M12 con índice de módulo/alt/hash.
- Estos artefactos se compararán contra los 37 medios PDF históricos (11 del histórico I y 26 del histórico II) para identificar duplicados, omisiones reales y recursos obsoletos.
- No se declarará la migración histórica cerrada hasta clasificar los 37 recursos y revisar los 10 formatos no estándar.


## Primera pasada visual — artefacto histórico (2026-12-06)
- Run fuente: `47682674969` SUCCESS. Artefacto `historical-pdf-media`: 37 archivos de imagen únicos + índice; hoja de contacto revisada.
- Mapeo preliminar: histórico I → M2 (dispositivos/pines), M5 (herramientas/simbología), M4/M7 (referencia técnica/relés) y M3 (inspección interior). Histórico II → M3 (recepción e inspección), M5 (herramientas), M4 (empalmes/arnés), M6 (botón de pánico/ubicaciones) y M7 (fusilera/ignición).
- La hoja de contacto permite reconocer el tema, pero no demuestra duplicación exacta. No marcar los 37 recursos como migrados ni como obsoletos todavía.
- Próximo: comparación individual contra 221 medios Word verificados y referencias HTML actuales; revisar también 8 WDP y 2 WMF/EMF.


## Resultado adicional — medios PDF M4/M7
- Se integraron dos imágenes originales en M7: fotografía del interruptor de encendido histórico II p.25 y diagrama de relé del PDF consolidado p.73.
- Se verificaron páginas completas 41/42/67/68/72/73; los cuatro recursos oscuros extraídos no aparecen como figuras visibles.
- La migración de los medios PDF queda completada; los ajustes de orden/presentación pasan a la fase auditor/editor.


## Cierre del lote de medios PDF históricos
- [x] Recuperar el artefacto selectivo de 37 medios.
- [x] Comparar SHA-256 individual con 221 medios DOCX y assets vigentes.
- [x] Confirmar 37/37 coincidencias exactas con recursos de M1/M2/M7.
- [x] Confirmar que no hay medio histórico exclusivo que requiera publicación.
- **Resultado:** lote de medios históricos cerrado; no se modifican HTML/assets.
- **Siguiente:** resolver formatos Word no estándar (8 WDP, 2 WMF/EMF) y continuar la matriz global de trazabilidad.
