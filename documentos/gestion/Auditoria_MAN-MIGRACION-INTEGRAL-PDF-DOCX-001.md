# Auditoría de alcance — MAN-MIGRACION-INTEGRAL-PDF-DOCX-001

- Fecha: 2026-12-06.
- Repositorio: `infogpstech/Manual`.
- Rama: `redesign/manual-ux-2026-11-30`.
- HEAD auditado: `1d6c2805c609986fbe6af338eb8723beb97dcfeb`.
- Base protegida: `main` (no modificar).
- Alcance solicitado por el responsable: terminar primero la migración de todo el contenido de los PDF y Word existentes en el repositorio; solo después iniciar la auditoría/editoría comparativa de contenido, imágenes y presentación visual.

## 1. Regla de secuencia

1. Migración completa de contenido y recursos aplicables de todas las fuentes PDF/DOCX del inventario.
2. Verificación de integridad fuente→manual, por documento, sección, bloque, tabla, lista, pie y figura.
3. Solo cuando la matriz no tenga omisiones confirmadas sin resolver, iniciar modo auditor/editor: comparar texto, orden, imágenes, dimensiones relativas, orientación, alineación, ubicación, tablas, diagramas y aspecto general del manual con los originales.
4. Corregir diferencias detectadas y repetir la inspección focalizada.

No iniciar una auditoría visual global de cierre ni declarar integridad total antes de completar las fases 1 y 2. Las revisiones puntuales necesarias para integrar correctamente un recurso no equivalen a la auditoría comparativa final.

## 2. Inventario de fuentes presentes en HEAD

| Archivo | Git blob SHA | Bytes | Tratamiento |
|---|---|---:|---|
| `documentos/fuentes/Manual Borrador.pdf` | `2fb4f9e24421a53108803d5e1a4c140c560a8def` | 13,957,866 | Documento consolidado; cotejar contra las partes Word y registrar páginas/figuras que no estén representadas. |
| `documentos/fuentes/Manual Borrador_parte I.docx` | `49f85292df0ae2eabe6e7ec538f9025ef462ce84` | 2,213,477 | Fuente Word principal, Parte I. |
| `documentos/fuentes/Manual Borrador_parte II.docx` | `ca4b40a7f713224b93b77fc8923445afa6a94cf0` | 23,084,740 | Fuente Word principal, Parte II. |
| `documentos/fuentes/Manual Borrador_parte III.docx` | `3d1e74284d2afffedefe45fd91a540a8b7f69047` | 19,950,742 | Fuente Word principal, Parte III. |
| `documentos/fuentes/Manual Borrador_parte IV.docx` | `8cd3a2a4a845585b8d93b209df58bc72fbb9642e` | 22,324,821 | Fuente Word principal, Parte IV. |
| `documentos/fuentes/Manual Borrador_parte V.docx` | `74d3f58116a5b4f46ab42037edec2c91a651e80c` | 23,977,682 | Fuente Word principal, Parte V. |
| `documentos/fuentes/Manual Borrador_parte VI.docx` | `804fab4a4f43d580b198a750d0370ade2522cfed` | 22,243,863 | Fuente Word principal, Parte VI. |
| `documentos/fuentes/Manual Borrador_parte VII.docx` | `a1804cb21d53d25f32bb5affb9dc0c79935a5c12` | 12,177,399 | Fuente Word principal, Parte VII. |
| `documentos/fuentes/historico/Manual Borrador I.pdf` | `60b2ca325e36007d5d90df14514214547404542f` | 12,138,066 | PDF histórico; comparar versión, contenido e imágenes con fuentes vigentes antes de clasificar como duplicado/obsoleto. |
| `documentos/fuentes/historico/Manual Borrador II.pdf` | `83c679ce6bbd59bce5535ac03589343b3ac1ef0b` | 23,833,842 | PDF histórico; comparar versión, contenido e imágenes con fuentes vigentes antes de clasificar como duplicado/obsoleto. |
| `documentos/fuentes/GPS Tracker ST.docx` | `1db856a44cfb8308bf1c2f7ccf5c939341dafcdf` | 910,691 | Manual de dispositivo; migración de contenido aplicable a M11, sin depender de un visor PDF. |
| `documentos/fuentes/GPS Tracker ST.pdf` | `a001354044c4ae7455106a6ca83dfd636952e9ef` | 223,269 | Cotejo de páginas, diagramas y disposición frente al DOCX y M11. |
| `documentos/fuentes/Dashcam_JC371_Manual_v2.docx` | `f3af699eb8876715f2050c60f182b7ebf817ce67` | 11,023,868 | Manual de dispositivo; migración aplicable a M12, preservar discrepancias técnicas sin resolver por suposición. |
| `documentos/fuentes/Dashcam_JC371_Manual_v2.pdf` | `bb02346bc6031acc13570008828f895fd8aeb853` | 6,007,090 | Cotejo de páginas, diagramas y disposición frente al DOCX y M12. |

Total inventariado: **14 archivos (8 DOCX/PDF principales, 2 PDF históricos y 4 archivos de manuales de dispositivos)**. El inventario corresponde a las rutas PDF/DOC/DOCX existentes en el árbol Git consultado. Repetir verificación de SHA antes de usar extracciones antiguas.

## 3. Hallazgos y dependencias

- La migración Word de las siete partes sigue abierta; existen integraciones parciales en M1–M8 y lotes de contenido M7, pero los registros previos expresamente mantienen pendientes de paridad textual y de figuras.
- El PDF consolidado debe cotejarse con las siete partes. No asumir que es idéntico a la versión Word vigente.
- Los PDF históricos no pueden descartarse por su ubicación ni por similitud de nombre: primero se identifican diferencias textuales, gráficas y de versión. Toda exclusión debe justificarse en el registro interno.
- GPS Tracker ST: auditoría previa identificó dos visores PDF en M11 que deben sustituirse por contenido HTML y recursos estáticos pertinentes. Verificar estado actual antes de editar.
- Dashcam JC371: existe contenido M12 parcialmente integrado; quedan por cotejar todas las secciones y medios DOCX/PDF. La discrepancia de ubicación de montaje queda explícitamente pendiente y no se resuelve por inferencia.
- M7: se han recuperado bloques textuales sobre bomba, ignición, Push Start, BCM, START y motocicletas; las figuras originales correspondientes aún no están todas incorporadas.
- Los informes automáticos de similitud son únicamente candidatos; cada omisión, paráfrasis, duplicado o discrepancia exige cotejo humano contextual.
- Mantener la trazabilidad de archivo, versión/hash, sección/página, párrafo/tabla/figura, destino de módulo y decisión editorial exclusivamente en documentos de gestión. El manual publicado no debe exponer nombres de archivos fuente ni identificadores internos.

## 4. Criterios de clasificación por bloque

Cada elemento fuente debe marcarse como:
- **MIGRADO:** integrado en el destino adecuado, con sentido y detalle conservados.
- **YA_CUBIERTO:** existe cobertura equivalente verificada; registrar el destino exacto y evitar duplicar.
- **PARCIAL:** falta parte del procedimiento, detalle, tabla, nota, pie o recurso.
- **PENDIENTE_DE_VALIDACION:** discrepancia técnica o aplicabilidad específica; conservar el contenido fuente y documentar la ambigüedad, sin inventar una solución.
- **DUPLICADO_CONFIRMADO / OBSOLETO_CONFIRMADO:** solo con evidencia comparativa y justificación registrada antes de excluirlo.
- **NO_APLICABLE:** solo con motivo explícito, verificable y trazable.

La cobertura textual no implica cobertura de imágenes, ni viceversa. Un elemento no se marca migrado hasta registrar ambos aspectos cuando la fuente los contiene.

## 5. Plan de ejecución de la migración

- Lote A: reconciliar extracción/hash actual de las siete partes Word y generar la matriz de párrafos, tablas, listas, notas y pies de figura frente a M1–M12.
- Lote B: revisar el PDF consolidado completo por páginas y cotejar cada diferencia frente a las partes Word vigentes; identificar recursos gráficos que no existan en DOCX o HTML.
- Lote C: comparar los dos PDF históricos con las fuentes actuales; clasificar diferencias y migrar contenido histórico solo cuando siga vigente y no esté ya representado.
- Lote D: completar manuales GPS Tracker ST y Dashcam JC371 en M11/M12, incluyendo figuras, tablas y recursos; retirar cualquier dependencia de visor PDF.
- Lote E: resolver brechas confirmadas de Partes I–VII módulo por módulo; integrar figuras en su posición temática original, sin agrupar figuras independientes.
- Lote F: consolidar matriz final de cobertura por fuente y comprobar que todos los bloques tengan estado y destino/justificación.

## 6. Estado inicial de esta tarea

- Estado: **ABIERTA — MIGRACIÓN PRIORITARIA**.
- No hay evidencia suficiente para declarar que los 14 archivos estén completamente migrados.
- El último artefacto de extracción conocido corresponde al run `46871152142`, HEAD `7d65df3026b7e5e9a103c1510f003fd8fae4a54d`, anterior al HEAD auditado `1d6c2805c609986fbe6af338eb8723beb97dcfeb`; por ello no se acepta como extracción verificada del HEAD actual.
- En el run citado solo aparece el artefacto `fuentes-extraidas` de 167,212,039 bytes; no aparece el artefacto ligero `fuentes-texto-trazabilidad`. No descargar el ZIP voluminoso por defecto. Recuperar extracción selectiva o generar artefactos ligeros y verificables.
- No iniciar aún el modo auditor/editor global de presentación. Las revisiones visuales puntuales necesarias para insertar correctamente una figura son parte de la migración, no el cierre visual.

## 7. Próxima acción

Revisar el workflow de extracción y las herramientas ya existentes para producir, desde el HEAD vigente, un manifiesto ligero y selectivo con texto, tablas, referencias de figuras y hashes por fuente. A continuación iniciar Lote A y continuar automáticamente con las omisiones confirmadas, sin esperar al cierre visual global.


## Hallazgo de concurrencia — integrador Dashcam JC371 (2026-12-06)
- Workflow `47668423722` falló en `scripts/integrar_dashcam_jc371.py` después de generar un commit local M12: el push fue rechazado porque la rama remota avanzó durante la ejecución.
- Causa: el integrador ejecutaba `git push` sin sincronizar/rebasar previamente los cambios remotos. No se trata de una omisión de contenido del DOCX.
- Corrección preparada: pull --rebase antes de publicar y hasta tres intentos de push, con error explícito si no se puede completar. Respaldo previo del script: blob `1c1da3d559de30c356b7c03c417547aca9ce50ce`.
- La extracción de texto, el mapeo de imágenes y la auditoría de medios del workflow sí completaron correctamente. La etapa Dashcam no se considera publicada hasta confirmar el commit de M12 y su contenido.


## Actualización de alcance — figuras Parte V en M7 (2026-12-06)
- Subtarea de medios Parte V en M7 completada: 31/31 imágenes originales representadas; 26 recursos nuevos publicados y cinco recursos previos con trazabilidad. Commit de publicación: `9c933f6bbe47d19066338f135c2effcc0760c3a4`.
- Verificación estática de HTML: 48 referencias, 44 nombres únicos, cero referencias requeridas faltantes; repeticiones y QR conservados.
- HTML5 conformance SUCCESS. Esto no cierra la paridad textual de Parte V ni la migración integral de las 14 fuentes. La auditoría visual comparativa se mantiene pospuesta.


## Corrección de cobertura del extractor y paridad (2026-12-06)
- Hallazgo: el informe anterior `word_html_parity.tsv` solo contenía 35 bloques de Partes I y VII. La causa fue que el comparador descartaba todas las líneas que comenzaban con `[`, incluidas las etiquetas `[PARRAFO N]` que introducen el contenido de Partes II–VI.
- Hallazgo adicional: los extractores recorrían `documentos/fuentes/` con `iterdir()/glob` no recursivos. Los dos PDF históricos en `documentos/fuentes/historico/` quedaban fuera del texto y del inventario de medios.
- Corrección preparada en cuatro scripts: extracción PDF/DOCX recursiva con nombres de salida seguros para subcarpetas; mapa DOCX recursivo; inventario de medios recursivo; comparador que elimina marcadores DOCX y analiza todos los TXT PDF/DOCX.
- Respaldos exactos previos: `extraer_texto_fuentes.py` `1e657fa9e120b5241220e9e0b2519d990d228409`; `mapear_imagenes_docx.py` `ce84a097f42e0303261ae0ce0c19cf5ed72d0b97`; `extraer_medios_fuentes.py` `3e5f44394e58dcb26673a835609d10942ac7ed92`; `auditar_paridad_word_html.py` `da1b8fcf98d52ae86da5743376ecdec1616573f8`.
- Nuevas versiones: `ae8c13310a6586c6c3bd48ae21bd05fece269261`, `9e62a866c3ad5ececb3c3ed716a83ea2e8b6a8d8`, `fd56c24388a749aedf9e7f040b361e66983f1fb3`, `eb71a985b7c57ca3bed9090bbd89fcdd718e8323`.
- Estado: correcciones preparadas; el siguiente workflow debe demostrar extracción de los 14 archivos y generar candidatos de paridad para todas las fuentes. No declarar migración completa a partir del reporte anterior.


## Resultados de inventario de medios y fallo del artefacto selectivo (2026-12-06)
- Workflow `47672550114`: extracción recursiva y auditoría de medios SUCCESS; 752 filas de inventario, 330 medios PDF únicos, 261 medios DOCX auditados, 156 duplicados reutilizados y cero errores.
- Falló el paso adicional de publicación selectiva de medios PDF únicos de GPS Tracker ST/Dashcam por un delimitador TSV de dos caracteres (`"\\t"`), no por ausencia de imágenes ni por fallo de extracción.
- Corrección aplicada al workflow: usar `delimiter=chr(9)`. El siguiente run debe publicar el artefacto `device-pdf-unique-media` y confirmar las 14 imágenes únicas de ambos manuales.
- M8 recibió el lote de texto de PDF pp.110–115; M9 ya cubría la reactivación de p.109. Respaldo previo M8: `addddcfd0ea55a5155b927f14a82be13d93e7f7b`.


## Cotejo de medios PDF de manuales de dispositivo (2026-12-06)
- Corrección de inventario: el artefacto selectivo contiene 43 medios PDF únicos, 38 de Dashcam JC371 y 5 de GPS Tracker ST-907; el recuento inicial de 14 queda invalidado.
- M11: la fotografía interna del ST-907 (PDF p.1 image1) no estaba en el módulo; se integra como recurso incrustado independiente, con SHA-256 verificado. El diagrama de arnés ya está representado y el formulario lleno se considera cubierto por el formulario sin datos manuscritos.
- M12: los 38 medios únicos del PDF deben cotejarse con los medios DOCX y las 29 referencias actuales; varios son diagramas/fotos técnicos que podrían no estar representados.
- Se amplía el workflow para publicar también los medios DOCX originales de ST/Dashcam, permitiendo comparación directa sin descargar el artefacto completo.
- El integrador M12 fue actualizado para restituir la jerarquía fuente en cada ejecución; la generación anterior había reemplazado los encabezados insertados manualmente.


## Cierre de migración de manuales de dispositivo ST-907 / Dashcam (2026-12-06)
- Run `47674695819` generó extracción e inventarios selectivos con éxito; 43 recursos PDF únicos (38 Dashcam, 5 ST-907) y los medios Word originales están disponibles para comparación.
- M12: 29 referencias HTML / 28 recursos WebP únicos. Los 28 recursos técnicos del PDF Dashcam están representados; se excluyen dos logotipos y ocho recursos negros/transparentes sin información visual. El texto de Consideraciones finales del PDF p.15 sí está integrado.
- M11: imagen interna ST-907 extraída del PDF e integrada con SHA-256 verificado; el diagrama de arnés y formulario de orden ya estaban representados. Se excluyen logo, imagen negra y duplicación del formulario manuscrito.
- Cotejo textual: Dashcam DOCX 69 bloques / PDF 56; los candidatos de omisión 1.2 LED están en M12. ST DOCX 7 / PDF 8; no hay omisiones candidatas automáticas y los pines/registro/prueba de ubicación están en M11.
- Commits: M12 `e492fe9ab3497bdeefd7510997113395890f898f`; M11 `0472e663a16711a89f550e21023afbfdd470a45d`. Pages build/deploy `47674857613` SUCCESS.
- Esta evidencia cierra únicamente la migración de fuentes de dispositivo; no equivale al cierre de las 14 fuentes ni a la auditoría visual global.


## Siguiente lote de medios PDF — M4/M7 (2026-12-06)
- Se detectaron 14 medios PDF únicos en páginas 41–42, 67–68 y 72–73, no duplicados en medios Word.
- Contextos: localizaciones de instalación/tendido del arnés; ejemplo de caja de fusibles Ford Territory 2025; ejemplo Yamaha WR155 con QR; señal de ahogador/CDI.
- Se añadió artefacto selectivo al workflow para inspeccionar estos recursos sin descargar el ZIP completo.
- Estado: pendiente de inspección; no se declara que falten del manual hasta cotejar cada imagen con los assets existentes.


## PDF consolidado — lote de medios M4/M7, revisión preliminar
- 14 medios únicos revisados en páginas 41–42 y 67–73. Dos recursos aparentemente nuevos: diagrama de ubicaciones de instalación p.41 y fotografía de ruta de cableado p.42.
- Los recursos Ford Territory de pp.67–68 coinciden visualmente con las tres figuras actuales de M7. Los medios de motocicleta pp.72–73 coinciden con figuras existentes; se debe incorporar el contexto textual Yamaha WR155.
- Cuatro medios aparecen negros en extracción. El nuevo workflow genera renders de páginas completas para comprobar si la fuente PDF los presenta así antes de clasificarlos como vacíos.


## Corrección adicional de PDF p.115 — diagnóstico externo (2026-12-06)
- Se detectó que M8 enumeraba causas externas, pero omitía el desarrollo de batería descargada, terminales defectuosas y batería dañada, así como la referencia a compresión/sincronización.
- Se añadió a M8 §8.3 la explicación de estas causas y la medición de voltaje en reposo sin desconectar la batería.
- El texto mantiene la derivación a taller/agencia para causas fuera del alcance GPS.
- Backup: 9253ec5865d662d2ad2ae57d55162f21aef7c125; nueva versión: 8e2760edec760546ff3ef772affdaad57bae9bb1.

## Cierre de cotejo PDF M4/M7 — 2026-12-06
- Se completó el lote de medios y texto PDF pp.41–42 y 67–73. M4 incorpora el texto de extensión del arnés y dos imágenes; M7 añade contextos Yamaha WR155/Italika DM150 y QR recuperado.
- El QR se decodificó como https://youtu.be/IfSSr1jprfs?si=5DtpX2IAdShgsib6 y se conserva como imagen escaneable más enlace.
- Las imágenes Ford Territory y motocicleta restantes ya estaban representadas en M7; los XObjects sin contenido visible se documentan.
- Migración del lote cerrada; Beta visual pendiente.


## QA de base y corrección QR — 2026-12-06
- QA HTML5 run 47680583377: ejecución completada; el informe registra 9 errores existentes (8 de estructura de listas/figuras M7 y 1 de jerarquía de encabezados M12), sin errores CSS/ESLint/Stylelint.
- QA visual run 47680583399: navegación/teclado PASS; axe-core FAIL (4 violaciones); responsive FAIL (24 incidencias en 149 ejecuciones). El run precede a la integración final M4/M7.
- Se detectó que el primer recorte QR Yamaha seleccionó la fotografía; integrador corregido para recortar la región QR desde el render completo.
- Workflow añade artefacto selectivo de 37 medios PDF históricos para siguiente lote.


## Incidencia de integrador QR y artefacto histórico — 2026-12-06
- Run 47681791751: el integrador PDF M4/M7 generó el recorte QR y falló posteriormente por NameError en el log (pix.width/pix.height). El script se corrigió a qr.width/qr.height.
- El paso de publicación de 37 medios históricos quedó skipped debido al fallo. Se repetirá tras la corrección.


## PDF p.67 — caption y orden de imágenes Ford Territory (2026-12-06)
- M7 incorpora el rótulo de procedencia del manual de usuario Ford Territory 2025 junto a la figura F29.
- Se conserva el orden de Word/M7 (RY02→F29), aunque el PDF presenta F29→RY02. Esta diferencia queda pendiente para la fase de auditor/editor.


## Comparación cruzada de medios históricos — preparación (2026-12-06)
- 37 medios PDF históricos (11 + 26) extraídos y sin colisiones.
- Se añaden artefactos selectivos de 221 medios DOCX verificados, 10 medios no estándar y assets actuales referenciados por M1–M12 para cotejo visual/perceptual.
- La migración histórica sigue abierta hasta clasificar cada recurso.


## Adenda de continuidad — lote de contenido faltante y cotejo PDF (2026-12-06)

### Cambios productivos confirmados
- M2 §2.3.3–2.3.6: siete brechas puntuales de Parte VII migradas (preparación/aislamiento de micrófono; soporte metálico del parlante; ejemplo de buzzer por velocidad configurada; sensor de temperatura en tiempo real y variaciones de carga; aislamiento/verificación de parlante; alcance del sensor de combustible; preparación previa del arnés del parlante).
- M3 §3.1.3: saludo cordial y presentación profesional del técnico antes de la recepción.
- M5: prohibición expresa de cinceles y herramientas de impacto al desmontar paneles o clips.
- Parte II: ocho candidatos automáticos revisados manualmente; 8/8 triageados, con dos precisiones productivas (M3 saludo y M5 cinceles). Auditoría: `Auditoria_MAN-PARIDAD-PARTE-II-001.md`.

### Candidatos del PDF consolidado que no se migran sin OEM
- GV58LAU p.13: ausencia de fusible aéreo y orden «terminal negativa primero» en versiones sin conector. La frase es ambigua y no aclara si se refiere al arnés GPS o a bornes de batería. Auditoría: `Auditoria_MAN-PDF-GV58LAU-CONNECTION-SEQUENCE-001.md`.
- GV75W p.14: el PDF ordena empalmes directos por supuesta vulnerabilidad del conector de fábrica; M2 prohíbe esa solución como regla general y requiere validar el arnés/conector. No hay boletín/manual OEM ni revisión que respalde la excepción. Auditoría: `Auditoria_MAN-PDF-GV75W-CONNECTOR-001.md`.
- Ambos hallazgos permanecen abiertos y no alteran contenido productivo hasta obtener documentación OEM exacta.

### Trazabilidad y alcance
- Cada cambio productivo cuenta con respaldo exacto, auditoría/plan, tarea, changelog y checkpoint en el commit correspondiente; Code Review focalizado estático PASS.
- No se declara QA de navegador, prueba física ni Beta para estos cambios.
- La migración integral de las 14 fuentes sigue ABIERTA. La matriz automática mantiene candidatos que requieren triage humano; Parte VII conserva 231 candidatos no cerrados. No iniciar auditoría editorial/visual global hasta cerrar migración textual y gráfica.
- Próximo lote: continuar el cotejo de candidatos únicos del PDF consolidado y las fuentes generales, resolviendo solo omisiones confirmadas y dejando las discrepancias técnicas como pendientes OEM.


## Migración Parte III — distribución y sujeción del arnés (2026-12-06)
- Fuente: Parte III, bloques 114 y 122–124. Destino M4, «Distribución, tendido y protección del cableado».
- M4 ahora nombra fajillas/sujetadores adecuados para la fijación y completa la condición de que GPS, alimentación, conexiones, relé y botón de pánico no queden visibles ni fácilmente accesibles.
- Backup blob M4: `1b2f52a41fa7363d0f4e1e8e6f424346154a7e60`; auditoría/plan en `Auditoria_MAN-PARTE-III-HARNESS-ROUTING-002.md` y `Plan_implementacion_MAN-PARTE-III-HARNESS-ROUTING-002.md`.
- Diff y Code Review focalizado PASS. Beta visual pendiente.


## Migración Parte III — planificación de funciones del arnés (2026-12-06)
- Fuente: Parte III, bloque 106. M4 ahora explicita la definición previa del modelo GPS, bloqueo, apertura de seguros y accesorios micrófono/altavoz/antenas/botón de pánico.
- Backup M4: blob `037b06fb830b5264a76cb4562a22b60938ec8ef0`; auditoría y plan específicos creados.
- Diff y Code Review focalizado PASS; Beta visual pendiente.


## Migración Parte III — identificación del conductor del relé (2026-12-06)
- Fuente: Parte III, párrafo 294. M7 incorpora el método de marcar un único conductor, preferentemente pin 30, para distinguir las líneas switch/arranque en la configuración L200 GL 2025.
- Backup M7: blob `409d3d06c6b680bc30f291d7fa4a3b0b3c36afff`; auditoría y plan específicos creados.
- Diff y Code Review focalizado PASS; Beta visual pendiente.


## Migración Parte V — acceso al conector Push Start (2026-12-06)
- Fuente: Parte V, bloque 3. M7 advierte ahora que el acceso al conector puede requerir desmontar paneles y remite al procedimiento de M5.
- Backup M7 blob: `654329e9450fd770f1ecb6036f846a51c5d38475`; auditoría y plan específicos creados.
- Diff y Code Review focalizado PASS; Beta visual pendiente. Se excluyó la prueba genérica de aplicación de señal negativa de la fuente por riesgo y falta de especificidad OEM.


## Migración Parte IV — conservación de hebras al remachar (2026-12-06)
- Fuente: Parte IV, párrafo 107. M4 ahora prohíbe cortar hebras para forzar el ajuste de dos conductores y exige terminal compatible con cantidad y calibre.
- Backup M4 blob: `f50d296ecfc5500c8b4bfd3b29784e28b5710185`; auditoría y plan específicos creados.
- Diff y Code Review focalizado PASS; Beta visual pendiente. La asignación específica de cables blanco/café a pines 85/30 no se generalizó.


## Migración Parte VI — señal CDI AC/pulsante (2026-12-06)
- Fuente: Parte VI, párrafos 3–5. M7 advierte ahora que algunas señales CDI–bobina pueden ser AC pulsantes y variar con RPM; exige validar compatibilidad de interfaz para el modelo exacto.
- Backup M7 blob: `e5d6dcbb1d7c6c84c4e3a210d36791a56e2db57d`; auditoría y plan específicos creados.
- Diff y Code Review focalizado PASS; Beta visual pendiente. No se añadieron puntos de corte ni pines universales.


## Cierre de triage textual Parte VI — 2026-12-06
- Cobertura equivalente confirmada en M7 para IGN independiente, apertura negativa/positiva/resistiva y verificación de doble estado; en M2/M8 para periféricos y antena.
- Los procedimientos de manipular sensores/pestillos y usar lámparas incandescentes o pruebas invasivas no se migraron: M7 conserva procedimientos OEM/no invasivos más seguros.
- Se migró la advertencia CDI AC/pulsante a M7 (tarea `MAN-PARTE-VI-MOTO-CDI-AC-001`).
- Triage textual restante de Parte VI cerrado sin más omisiones seguras confirmadas. Recursos gráficos y Beta visual aún pendientes; migración integral de fuentes sigue abierta.


## Parte VII — resolución de discrepancia de empalme y triage complementario (2026-12-06)
- Se excluye el empalme «cola de rata» como alternativa general: la fuente no define retención mecánica, alivio de tensión ni resistencia a vibración; M4 conserva métodos mecánicos controlados.
- Sensor de combustible cubierto por M2 mediante compatibilidad y remisión a documentación específica; no se crea un procedimiento genérico.
- No se migran pruebas con lámpara incandescente como regla general ni cortes BCM sin validación OEM.
- Sigue abierta la lectura de los 231 candidatos automáticos de Parte VII y la paridad gráfica.


## Migración PDF consolidado — reinstalación de paneles (2026-12-06)
- Fuente: bloque de paridad 548. M6 §6.2 incorpora checklist de reinstalación de paneles, fijaciones, alineación, arnés/conectores y daños visibles; limpieza remite a 6.4.
- Backup M6 blob: `6c9104e99cd06d92386bca2686b8bd5415f2d28c`; auditoría y plan específicos creados.
- Diff y Code Review focalizado PASS; Beta visual pendiente.


## Triage focalizado del PDF consolidado — 2026-12-06

Se revisaron los candidatos de mayor extensión asociados a M3/M4/M6/M7/M8/M9/M12. Los conteos automáticos se trataron como candidatos, no como omisiones.

| Bloque de paridad | Hallazgo | Decisión |
|---|---|---|
| 548 | Checklist de reinstalación de paneles, fijaciones, conectores, arnés y daños visibles. | Omisión confirmada; migrada a M6 §6.2 mediante `MAN-PDF-PANEL-REASSEMBLY-001`. |
| 531 y 558 | Pruebas coordinadas con Monitoreo, ubicación, funciones instaladas, documentación y limpieza. | Cobertura equivalente en M4 §4.4.6 y controles de cierre; no duplicar. |
| 580 | Pruebas posteriores a la desinstalación/restauración de circuitos. | Cubierto por M6, pruebas posteriores y restauración; continuar revisión visual. |
| 616 y 642 | Diagnóstico inicial, verificación de accesorios y coordinación con Monitoreo. | Cobertura equivalente en M8; no duplicar. |
| 332 y 338 | Intervención de bobina de relé y corte en BCM. | No trasladar como procedimiento universal; la arquitectura y validación OEM son indispensables, M7 mantiene restricciones. |
| 69 | Uso de probador incandescente para señales de apertura. | No migrar como regla general; evitar carga de prueba en circuitos electrónicos sensibles y conservar métodos autorizados/no invasivos. |

El triage se limita a estos bloques prioritarios; no cierra todos los candidatos del PDF consolidado ni la paridad de medios gráficos.


## Avance de migración — 2026-12-06

### Migraciones textuales completadas en esta continuidad
- Parte VII → M4 §4.4.5: limpieza del área donde estuvo estacionado el vehículo y retiro de restos de cable. Commit `03a4fd57398948f9e80a6e35375fdfddea5ebb83`.
- Parte VII → M4 §4.4.2: puesta en marcha del GPS, conexión segura y espera de inicio/comunicación; indicadores condicionados al modelo/servicio. Commit `967e12dcde21b4acd4ab3d4726b74efcef181ae0`.
- PDF consolidado → M8 §8.1.2: confirmación con Monitoreo de solicitudes vigentes de bloqueo por usuarios/terceros autorizados según el servicio. Commit `6d99740d90377e58338dde17261284bbb8ca301b`.

### Cotejo inicial de medios Word
- 221 imágenes únicas de fuente frente a 170 recursos actuales.
- 18 coincidencias exactas SHA-256; 133 coincidencias perceptuales preliminares; 88 candidatos sin coincidencia cercana.
- Los 88 candidatos requieren cotejo visual/contextual y no se declaran faltantes automáticamente.
- Se abre `MAN-DOCX-MEDIA-CROSSCHECK-001`; auditoría y plan asociados en documentos de gestión.

### Siguiente prioridad
1. Implementar la clasificación textual de formatos físicos de fusibles en M7 (Parte VII, imagen 23).
2. Continuar el lote A del cotejo visual de medios (Partes VII y VI).
3. Continuar el triage de candidatos textuales restantes del PDF consolidado y Partes I–VII.

**La migración integral continúa abierta.**


## Estado de continuidad — 2026-12-06

### Migraciones implementadas
1. Parte VII → M4 §4.4.5: limpieza del área de estacionamiento y retiro de restos de cable — `03a4fd57398948f9e80a6e35375fdfddea5ebb83`.
2. Parte VII → M4 §4.4.2: puesta en marcha del GPS, conector asegurado y espera de inicio/comunicación — `967e12dcde21b4acd4ab3d4726b74efcef181ae0`.
3. PDF consolidado → M8 §8.1.2: confirmar con Monitoreo solicitudes vigentes de bloqueo — `6d99740d90377e58338dde17261284bbb8ca301b`.
4. Parte VII → M7: formatos físicos comunes de fusibles — `d3147433f112b90d6c2f90c0ddeaaa9f0a5d8220`.
5. Parte VII → M7: inspección y comprobación segura de fusibles, apagado antes de retirar, revisión de conexiones y suspensión si el fusible vuelve a fundirse — `f1374f98d475370a39e2f7f198b66e2e134fc611`, `bfa45b632714221fcd2bbb4db4f44107542c41bf`.

### Pruebas automatizadas
- HTML5 conformance: **PASS** en los commits de implementación verificados.
- axe-core WCAG y navegación/teclado: **PASS** en los workflows de M7/M8.
- QA visual responsive: **FAIL con 32 incidencias** en el commit `f1374f98`. Un workflow anterior del branch, commit `3672a913`, ya presentaba 32 incidencias; no se observa aumento del conteo, por lo que el fallo antecede a estas migraciones. La ejecución del commit `bfa45b6` estaba en curso en la última consulta.
- Diagnóstico de consola: errores observados proceden de un embed externo YouTube (`compute-pressure`); no se atribuyen a los cambios de texto. El detalle completo de las 32 incidencias permanece en el artefacto del workflow.

### Medios Word
- Inventario de 221 imágenes; 88/88 candidatos sin coincidencia cercana revisados y clasificados.
- Se migró a texto el contenido útil de las imágenes de fusibles; se documentaron las exclusiones y dependencias de modelo/privacidad.
- El cotejo inicial queda cerrado; la migración integral de texto sigue abierta.

### Siguiente prioridad
Continuar el triage de bloques restantes del PDF consolidado, validar cada posible omisión contra M1–M12 y migrar solo los contenidos realmente ausentes y técnicamente seguros. Después, ejecutar la Beta visual/manual pendiente.


## Candidato de modelo pendiente — GV50LAU

El PDF consolidado contiene precauciones y pinout del GV50LAU (bloques 54–56), pero M1–M12 no documenta este modelo. Se abrió `MAN-PDF-GV50LAU-VALIDATION-001`; no se incorporará su secuencia de conexión hasta confirmar vigencia, variante y ficha técnica OEM. La migración de otros bloques continúa.


## Progreso del triage textual Parte VII — lote 1

Se revisaron los primeros 60 de los 231 candidatos automáticos de Parte VII. Se confirmó cobertura o migración previa para 59; el bloque 9, que exige ocultar el micrófono a simple vista, queda retenido para revisión de privacidad/aviso. Quedan 171 candidatos para triage humano. La auditoría específica se actualizó en `Auditoria_MAN-PARIDAD-PARTE-VII-001.md`.


## Triage textual Parte VII — avance acumulado

- Lotes 1 y 2: 120/231 candidatos revisados.
- 119 cubiertos o migrados; 1 retenido por privacidad/aviso (instrucción de ocultamiento del micrófono).
- Quedan 111 candidatos; siguiente lote 121–180.


## Triage textual Parte VII — avance acumulado

- Lotes 1–3: 180/231 candidatos revisados.
- 179 cubiertos o migrados; 1 retenido por privacidad/aviso.
- Quedan 51 candidatos; siguiente lote 181–231.


## Cierre del triage Parte VII y primera pasada PDF

- Parte VII: 231/231 candidatos automáticos revisados; 230 cubiertos/migrados o clasificados por especificidad/no universalidad; 1 retenido por privacidad/aviso.
- PDF consolidado: primera pasada de 288 candidatos automáticos revisada en cinco lotes; se detectó el candidato de modelo GV50LAU (bloques 54–56), pendiente de confirmación operativa y ficha OEM. No se añadirá su pinout hasta resolver esa dependencia.
- El triage de las demás partes Word continúa; no se declara terminada la migración integral.


## Cierre del triage Parte I

- 52/52 candidatos vigentes revisados.
- 1 omisión confirmada (Datos de instalación) ya migrada a M10; 48 cubiertos/no técnicos; 2 validaciones técnicas pendientes: GV50Lau/GV50LAU frente a GV58LAU y función interna del diodo LED de probadores digitales.
- El conteo de 53 de una versión previa se corrige a 52 según el artefacto vigente.


## Parte III — cierre del triage textual (2026-12-06)

- 91/91 candidatos textuales revisados: 85 cubiertos o sin contenido técnico independiente, 4 migrados y 2 retenidos por conflicto técnico (brillo del probador y lubricante genérico).
- M6: candidatos 92–94 completados, commit `e067166158c9dc9b4aa1af0107749590048b843c`.
- M3: candidato 38 completado, commit `6e989bece93d5dfbfe91ddaf8a43e2e7a8f086fb`.
- Auditoría: `Auditoria_MAN-PARIDAD-PARTE-III-001.md`.
- Pendiente: cotejo visual de 13 medios fuente de Parte III; el triage textual no equivale a paridad visual.


## Parte III — inicio de cotejo visual de medios

- La revisión textual 91/91 quedó cerrada, pero 13 medios originales de Parte III siguen sin coincidencia perceptual cercana.
- Se abrió `MAN-PARTE-III-MEDIA-001` para extracción selectiva, inspección visual y eventual integración contextual.
- El workflow verifica SHA del DOCX, tamaño y SHA-256 de cada medio; conserva índice y contexto de párrafos.
- Auditoría: `Auditoria_MAN-PARTE-III-MEDIA-001.md`; plan: `Plan_MAN-PARTE-III-MEDIA-001.md`.


## Parte III — inspección de medios originales

- Artefacto selectivo `parte-iii-media-selective` generado con integridad y contexto: 49 medios únicos, 58 contextos.
- De los 13 candidatos sin coincidencia perceptual cercana, 11 figuras se seleccionaron para integración y 2 son equivalentes visuales ya representados.
- Integración preparada en M2/M3/M7 mediante script verificable; pendiente de ejecución y Beta.


## Parte III — integración visual verificada

- Workflow run `47740334163` finalizó correctamente.
- Commit: `6c3e22b9a7f8c396059b6075209b9791570941b0`.
- Se integraron 11 medios originales en M2/M3/M7; los bytes fueron verificados por SHA-256.
- 2 candidatos (coaxial/fibra y guantes) se clasificaron como equivalentes visuales existentes.
- La verificación automatizada de referencias de imágenes pasó; Beta visual móvil/escritorio pendiente.


## Parte IV — triage de candidatos de posible omisión (2026-12-07)

Se revisaron 20/20 candidatos POSIBLE_OMISION del informe automático. El resultado fue 11 bloques cubiertos, cinco migraciones/complementos, una referencia de página obsoleta y tres exclusiones/bloqueos por riesgo o falta de contexto técnico. No se declara cerrada la paridad textual integral de Parte IV: siguen pendientes los candidatos REVISAR_PARAFRASIS y PROBABLEMENTE_PRESENTE.
