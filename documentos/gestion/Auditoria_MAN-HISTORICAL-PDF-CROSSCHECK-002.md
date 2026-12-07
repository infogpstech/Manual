# Auditoría MAN-HISTORICAL-PDF-CROSSCHECK-002 / MAN-DOCX-NONSTANDARD-OOXML-002

Fecha: 2026-12-06  
Rama: `redesign/manual-ux-2026-11-30`  
Alcance: cotejo de los 37 medios gráficos de los dos PDF históricos y de los 11 recursos WDP/WMF/EMF relacionados por OOXML en los DOCX.  
Fuentes de evidencia: artefactos `historical-pdf-media`, `manual-assets-current`, `docx-media-nonstandard`, `docx-nonstandard-reference-audit`; hojas de contacto y manifiestos de extracción del run `47693991502`.

## 1. PDF históricos — 37/37 recursos cotejados

El ZIP corregido contiene 37 PNG únicos: 11 del PDF histórico I y 26 del histórico II. Se contrastaron visualmente con los 166 medios publicados en `manual-assets-current` y con las referencias de imagen de M1–M12.

| Fuente | Recursos | Cobertura / destino actual | Decisión |
|---|---:|---|---|
| Manual Borrador I, p.7 | 2 | Dispositivos GPS, modelos y arneses de referencia en M2/M11 | Equivalencias visuales ya representadas |
| Manual Borrador I, p.9–10 | 2 | Dispositivo, esquema de conexiones y símbolo de tierra; M2/M7 | Equivalencias ya representadas |
| Manual Borrador I, p.14 | 3 | Herramientas de corte y crimpeado; M5 | Imágenes ya representadas |
| Manual Borrador I, p.17 | 1 | Formato de orden de trabajo; M3 | Formato limpio ya representado |
| Manual Borrador I, p.21 | 1 | Relés automotrices; M7 | Familia visual ya representada |
| Manual Borrador I, p.24 | 2 | Inspección del habitáculo; M3 | Imágenes ya representadas |
| Manual Borrador II, p.1–2 | 4 | Aproximación, guantes, uniforme y objetos personales; M2/M3 | Imágenes ya representadas |
| Manual Borrador II, p.3–5 | 6 | Comprobador eléctrico, herramientas y revisión de tablero/interior; M2/M3/M5 | Imágenes ya representadas |
| Manual Borrador II, p.8–9 | 3 | Herramientas plásticas y acceso a fusilera; M3/M7 | Imágenes ya representadas |
| Manual Borrador II, p.11 | 1 | Esquema de funcionamiento de relé; M7 | Esquema equivalente ya representado |
| Manual Borrador II, p.15 y 17–19 | 7 | Preparación, empalmes, aislamiento y tendido del arnés; M4/M5 | Equivalencias ya representadas |
| Manual Borrador II, p.20–22 | 4 | Botón de pánico y ubicación/ruta de instalación; M2/M4 | Imágenes ya representadas |
| Manual Borrador II, p.25 | 1 | Conector del interruptor de encendido; M7 | Recurso exclusivo ya integrado como `m7_interruptor_ignicion_conectores.png` |

**Resultado:** 36 de los 37 medios coincidían por SHA-256 con recursos web existentes. El recurso restante, histórico II p.25 img001, fue integrado en M7 y validado por tamaño y SHA-256 en el registro `MAN-CP-PDF-MEDIA-M7-UNIQUE-002`. Por tanto, los 37 recursos tienen una decisión trazable; no se requiere añadir duplicados. Los XObjects negros se mantienen excluidos porque no aparecen como contenido visible en los renders completos de página.

Esta verificación es de cobertura de recursos y equivalencia de imagen; no sustituye la auditoría editorial posterior de orden, tamaño, pies, proporción ni comportamiento responsive.

## 2. DOCX — extracción completa de medios no estándar

La auditoría OOXML identifica 11 relaciones, todas con estado `REFERENCED`. El ZIP corregido incluye los 11 archivos. Se comprobó que `Manual Borrador_parte_II__hdphoto2.wdp` tiene SHA-256 `8bc29505ea87bb8c6b759b513c9e41aa89b4a45598773f846fa717b026e3cebf`, idéntico a `Manual_Borrador_parte_I__hdphoto1.wdp`; es un duplicado binario exacto.

| Documento / recurso | Hallazgo visual | Decisión |
|---|---|---|
| Dashcam JC371 — `hdphoto1.wdp` | Logotipo Tracklink | No duplicar: el identificador de marca ya está presente en la interfaz/documentación |
| GPS Tracker ST — `hdphoto1.wdp` | Formulario de orden con datos manuscritos | No publicar la copia diligenciada; M11 ya dispone de formato limpio |
| Parte I — `hdphoto1.wdp` | Icono de advertencia | Reutilización del icono existente |
| Parte II — `hdphoto2.wdp` | Mismo icono de advertencia que Parte I | Duplicado binario exacto; no añadir |
| Parte II — `image18.wmf` y `image21.emf` | Ilustraciones pequeñas asociadas a verificación de testigos y selector/transmisión | Equivalencias ya cubiertas por las figuras y pasos de inspección M3; conservar el material vectorial fuente como evidencia |
| Parte II — `hdphoto3.wdp` | Formato Tracklink anotado | No duplicar: M3 contiene el formato de referencia limpio |
| Parte II — `hdphoto1.wdp` | Fotografía de un relé automotriz gris | **Pendiente de decisión final:** requiere recuperar su posición exacta en el flujo OOXML y verificar si aporta una vista física distinta de las fotografías/diagramas de relé ya presentes en M7 |
| Parte III — `hdphoto1.wdp` y `hdphoto2.wdp` | Fotografías de comprobación eléctrica con lámpara de prueba | Equivalencias visuales en el material de prevención/diagnóstico de M2/M5; no duplicar hasta confirmar el contexto de cada aparición |
| Parte III — `hdphoto3.wdp` | Fotografía de dos relés | Familia de relés representada en M7; pendiente confirmar si el ángulo/modelo aporta información distinta |

**Estado de cierre:** extracción corregida y completa (11/11). Las decisiones de no duplicación están justificadas para marca, formulario diligenciado, formulario ya limpio e icono repetido. No se declara cerrado el cotejo semántico de WDP: queda pendiente recuperar el contexto OOXML del relé gris de Parte II y confirmar el contexto de las tres fotografías de relé/prueba de Parte III antes de decidir si alguna debe integrarse.

## 3. Próximas acciones

1. Obtener el contexto exacto de los `rId13`, `rId23`, `rId25` y `rId27` en los DOCX correspondientes, vinculando cada dibujo con su párrafo y texto adyacente.
2. Comparar el relé gris y la foto de los dos relés con las figuras ya presentes en M7; integrar solo si aportan información visual distinta y contextualizada.
3. Confirmar si las dos fotos de lámpara de prueba aportan una vista adicional a M2/M5.
4. Completar la matriz global de cobertura textual de las 14 fuentes.
5. No iniciar todavía la auditoría visual/editorial global; esa fase comienza únicamente después de resolver la cobertura textual y gráfica de todas las fuentes.

## 4. Límites de esta auditoría

- Una equivalencia visual no implica que los procedimientos, modelos o conexiones sean intercambiables.
- Ningún diagrama de relé, fusilera, encendido o cableado debe presentarse como pinout universal.
- No se publican formularios con datos personales manuscritos.
- No se altera el contenido de las fuentes originales.


## Cierre de comparación SHA de los PDF históricos — 2026-12-07

Se comparó el índice de 37 medios del artefacto `historical-pdf-media` (run `47682674969`, artifact `16001766070`) contra el inventario de medios DOCX y el manifiesto de assets vigentes:

- 37/37 archivos tienen coincidencia SHA-256 exacta con un asset existente de M1, M2 o M7.
- 0 medios históricos exclusivos pendientes de migración.
- No se detectó recurso histórico sin correspondencia ni se creó un asset duplicado.
- La comparación se realizó por SHA-256; el nombre de archivo no se utilizó como criterio de identidad.
- Las coincidencias se distribuyen entre M1 (11 recursos) y M2/M7 (26 recursos), de acuerdo con el `indice.tsv` del artefacto.
- Los elementos vectoriales de páginas sin archivo raster independiente permanecen fuera del conteo de los 37 medios; no se deben confundir con archivos faltantes.

**Estado:** cotejo de los 37 medios históricos completado; sin cambios productivos.
