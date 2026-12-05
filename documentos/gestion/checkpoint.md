# Checkpoint de continuidad — Manual

## MAN-CP-MAN-ELECTRICAL-CONTENT-102-PARTEII-V5-V6V8 — continuidad y auditoría (2026-12-05)
- HEAD verificado al cierre: `e9c0b494e13aaeae9245e5919ced867c685c2acf`; rama `redesign/manual-ux-2026-11-30`; base protegida `main` permanece en `9371492ebe968f9b4f6913d1d6f5e319c5e063e9`. La comparación indica rama de trabajo divergida (2,489 commits ahead / 4 behind); no se modificó `main`.
- Normas y README revisados: `README.txt` es el README real; no existe `README.md` en la raíz. Se conservan los 30 registros activos y se archivaron 8 antiguos en `checkpoint_historico.md`.
- V.2 / image15: COTEJO VISUAL PRIMARIO COMPLETADO. Artifact `15950883092`, run `47563230602`; PNG 1,386,998 B, 1047×1203, SHA-256 `3be90545ca18e2fae785c240b3384671308d2721b20f3c1ee37f910ccba312e3`. Coincide visualmente con `m3_identificacion_vehiculo.webp`; sin cambios productivos. Beta responsive/práctica pendiente.
- V.5: M3 §3.1.6 y siete assets actuales revisados; coincidencia temática secundaria con la presentación derivada. Cotejo primario image18–image24 del DOCX sigue pendiente; no fijar pulsaciones Smart Key por inferencia.
- V.6–V.8: texto y assets M3 12/14/15 revisados secundariamente; originales DOCX image25–image30 aún no cotejados. La imagen compacta de testigos está dañada: `m3_testigos_tablero_compacto.webp`, 5,817 B frente a 9,044 B declarados por RIFF; no reemplazar sin image25 original (148,181 B, SHA-256 `e465472c14e16dfd91019d3e76a0aa5ad5bb30ba39c7db5e65540183e3444609`).
- GV58LAU: M2 incorpora 8–32 V únicamente en su bloque textual; la imagen de etiqueta muestra rojo/VIN sin rango numérico. Persiste «GV50Lau»/«GV58LAU»; validación OEM de revisión exacta pendiente.
- MAN-IMG-ASSET-TESTIGOS-001: se localizó el panel de siete testigos en `Modulo 1.pdf`, página impresa 28, objeto xref125 (JPEG 889×377, 36,320 B). Se usará como recuperación secundaria conservadora; DOCX image25 sigue siendo la fuente prioritaria para cotejo posterior.
- No se realizaron cambios productivos en HTML/assets durante esta continuidad; se actualizaron auditorías, planes, tareas, Beta, matriz y changelog. Los workflows V.5 fallaron antes de crear jobs; no se depende de Actions para aceptar trabajo.
- Commits de esta continuidad: `1c025ab568278b54e9984bd26493f066d69b2a23`, `f2121001edf782d3747f5c7dd1aa777343a719e3`, `a965426efe6aeee47786c0a6ba86484e8c3d4d1e`, `1799fc84498f8294c55721a89cd93508fbf8b04f`, `89cf9cc78c8fe00a267b29d3a973499be66a92cc`, `14882fb16dc463705299b81c876176ca425eaa68`, `aa555314bbe603e9c46e24774bd0e78b6ac8083a`, `d0ea5b720a9a9a8938d5e3626c92b31faae13063`, `142b16813bcfaf2a7bf7aead45a2da9b1cb89e14`, `eb1a84a58188ab6c55fbe531660c6e9713985d40`, `4a77cd762890e28f62d7cdab8c2ae722578b6836`, `8bab6f82283784a2380ab2708ac2d3cbf311ee76`, `a89035cdfa19ed92a232acd192012a1eefd896fe`, `3dc3c6be8ef26707c9ed7b575ab94b387520e36a`, `c2f272bd5a91e3e3a1131eced44410deb90a73a6`, `d43df39b30070c1bbb54b235496115aaa6805743`, `1f88123c56a185e6674ff9cceecf8ee0dc1ff7fe`, `0e3230942886d33d3eb4d1ff55d9f97d0eab2ce9`, `09121298185f5d3912212575c8234397701b32bd`, `0fccb35b3b39bdf19703bd2e3993911f6910af28`, `84abd8e4415a67f15b52ce5e8c2a37cdecd91d3d`, `787df9396630599ade9ac77b667f4cce3cffc99a`, `e9c0b494e13aaeae9245e5919ced867c685c2acf`.
- Siguiente: recuperar image18–image24 y image25 del DOCX mediante extracción local/selectiva; reparar el WebP de testigos desde su fuente original; después cotejar image26–image30, validar OEM GV58LAU y ejecutar Beta responsive real.


## Cierre — MAN-ELECTRICAL-CONTENT-102-PARTEII-V4-IMG-001 (2026-12-05)
- HEAD de inicio: `7d2a0013a51a04e3c8dcec56412f2a2b9d6c095a`; instrumentación: `47256df0271c0414e90407c79aed9d46e891e89c`.
- Workflow `47562891291` SUCCESS; artifact selectivo `15951076975`; PNG 9,103,894 bytes, 2398×3198 px, SHA-256 `95ea05805a1dd07ea80b10f4109e0a5242c2d566bb9bd77c868977fb1722666a`.
- Cotejo visual directo con WebP M3 blob `c3e71059d3939709c47431ac5ae56ef46aa4db50`: título, objetivo, ilustración, ocho componentes, pertenencias y registro obligatorio coinciden en contenido y orden; sin omisiones/añadidos observados.
- El OCR TSV mezclaba texto adyacente de encendido; no corresponde al contenido de image17 V.4. Encendido sigue en M3 §3.1.6/V.5.
- Decisión: conservar recurso actual; sin cambios productivos. Cotejo de figura V.4 cerrado; Beta responsive/práctica independiente pendiente.
- Próxima brecha: Parte II V.2 / M3 §3.1.6.1, figura `word/media/image15.png` contra `m3_identificacion_vehiculo.webp`; auditoría/plan iniciados.



## MAN-CP-MAN-EDITORIAL-GPS-COMMANDS-001 — cierre verificado (2026-12-05)
- HEAD de inicio: `91f344b289b4b3e9946c6e68c4f8df6887226813`; rama de trabajo `redesign/manual-ux-2026-11-30`; base protegida `main` sin modificaciones.
- Implementación original en commit `77b3320e5c31fe84950c327c3a074159463a5ec0`: retiro exclusivo del bloque de configuración SMS y comandos AT no universales de M1.
- Revisión del HEAD actual: M1 conserva continuidad entre «Diferenciación de Usos» y «GPS vs. Rastreador»; definiciones generales IMEI/ICCID y contenido posterior permanecen. Búsqueda literal en M1–M10: 0 ocurrencias de `AT+APN`, `AT+SERVER`, `AT+REPORT` y «Configuración vía SMS».
- QA del commit de implementación: workflow Chromium run `47135012339` SUCCESS; axe, navegación/teclado y responsive SUCCESS. Regresión posterior: Nu HTML Checker run `47522222484` SUCCESS (0 errores/0 warnings); QA visual run `47541808858` SUCCESS; Pages run `47542200843` SUCCESS.
- Auditoría y plan actualizados para corregir su estado contradictorio. MAN-EDITORIAL-GPS-COMMANDS-001 COMPLETADA. Sin cambios productivos adicionales en este cierre.
- Próximo: revisar la tarea Beta M11 y los demás pendientes manuales sin simular pruebas de navegador/dispositivo.


## MAN-CP-MAN-BETA-TESTS-M11-001 — reconciliación de alcance (2026-12-05)
- HEAD de inicio: `0e460f37c9f4ddc641883c86227653e1290bb4e2`; rama `redesign/manual-ux-2026-11-30`; `main` protegida.
- La auditoría del 2026-12-03 indicaba dos visores PDF embebidos. El historial de M11 muestra el commit `4063dceb7fcea7e2af7fe5077b604acb8c37a153` («retirar visor PDF del ST-907») el 2026-12-03; el HTML vigente no contiene `iframe`, `.pdf` ni enlaces de visor.
- M11 vigente contiene la figura local `../assets/images/imagen%20st907_referencia_arnes2.png`, con texto alternativo y pie descriptivos. La prueba Beta debe comprobar carga/legibilidad de esa figura, presentación responsive y continuidad del contenido, no el renderizado de PDFs inexistentes.
- QA automatizada actual: responsive 149/149 en matriz de ocho anchos (run `47527518399`); QA visual posterior run `47541808858` SUCCESS, incluyendo axe/navegación/responsive; Pages `47542200843` SUCCESS. Estas ejecuciones no sustituyen prueba manual en navegador/dispositivo.
- **Estado:** alcance estático reconciliado; aceptación Beta real pendiente de ejecución humana. No se sustituye la figura ni se modifica producción.


## MAN-CP-MAN-BETA-TESTS-M11-001 — reconciliación final de lista Beta (2026-12-05)
- HEAD base: `ad19a75696410d56364148a3b1f7b87c77ce2d4a`; rama `redesign/manual-ux-2026-11-30`; `main` no modificada.
- Corregida la lista Beta: M11 tiene una única figura local del arnés ST-907, no dos imágenes estáticas ni visor PDF. Se mantienen pruebas manuales de carga, ampliación, legibilidad, proporción, tabla de pines y responsive.
- Auditoría estática: cero iframe/rutas PDF en M11; una figura local con alt y figcaption.
- QA: responsive 149 ejecuciones/0 incidencias (run `47527518399`); QA visual `47541808858` SUCCESS; Pages `47542200843` SUCCESS.
- Estado: reconciliación documental completada; aceptación Beta física/navegador real pendiente. Sin cambios productivos.
- Próximo: continuar tareas activas no bloqueadas; no marcar como ejecutada la aceptación Beta manual.


## MAN-CP-MAN-ELECTRICAL-CONTENT-102-LOTE18 — Parte V / fusibles (2026-12-05)
- HEAD de inicio: `b61b4e5edef9037101d6a428448a7768e8621c76`; rama `redesign/manual-ux-2026-11-30`; `main` protegida.
- M7 §7.5 ampliado con pasos de localización de cajas, lectura de leyendas, distinción entre fusible/relé/módulo y límites del ejemplo Ford Territory 2025.
- Se cotejó con Parte V y PDF páginas 63–68. La información base de comportamiento de bomba y criterios de ignición ya estaba presente; se evitó duplicarla.
- Imágenes originales identificadas por metadatos, pero sus binarios no están disponibles en los medios de la rama. Integración visual pendiente de recuperación de originales.
- Revisión estática/manual focalizada; no se ejecutaron suites locales ni GitHub Actions.
- **Estado:** texto integrado; imágenes pendientes. Próximo: recuperar los binarios originales de Parte V y después continuar con el siguiente bloque fuente no integrado.


## MAN-CP-MAN-ELECTRICAL-CONTENT-102-LOTE19 — Parte V / bomba e ignición (2026-12-05)
- Sesión: MAN-20261205-S01. Rama: `redesign/manual-ux-2026-11-30`; base protegida `main` intacta (`9371492ebe968f9b4f6913d1d6f5e319c5e063e9`).
- HEAD de inicio real: `190b975bf6cafee581483eadbb11ec9879867439` (el checkpoint anterior apuntaba a un commit anterior; se verificó la referencia remota antes de continuar).
- Tarea: MAN-ELECTRICAL-CONTENT-102, lote 19. Fuente: Parte V DOCX §§6.5.2–6.5.3; artifact 15596249451 / run 46871152142 / SHA-256 `72f654a610a28087df2d87b1ddb1dd4345e880eee91f281812cc39e95504f375`.
- Archivo productivo: `modulos/modulo7.html`. Backup exacto previo: blob `ac6d43ff76d4df4b62e4322c9800601fd9c7e358`.
- Implementación: se añadieron los comportamientos de alimentación de bomba tradicional, tipo ignición y temporizada; reconocimiento de IGN/IG1/IG2; ejemplo Ford Territory 2025 limitado a RY02 y F29 10 A. No se añadieron procedimientos de corte exploratorio, puentes, pinouts ni colores.
- Medios: image5/image6 excluidas por marca de agua; image7 Kia sin año/modelo; image15–17 inspeccionadas como ejemplo Ford Territory 2025; integración binaria y revisión de procedencia pendientes.
- Pruebas: revisión estática/manual del fragmento, cotejo textual y visual de medios. No se ejecutaron suites locales ni Actions.
- Estado: texto complementario implementado; imágenes pendientes. Próximo: resolver integración binaria/procedencia de image15–17 y continuar con la siguiente brecha fuente no bloqueada.


## MAN-CP-MAN-ELECTRICAL-CONTENT-102-LOTE20 — Parte V / bloqueo y motocicletas (2026-12-05)
- HEAD de inicio: `0d513cee25f78d835de88245fe14587ac5501487`; rama `redesign/manual-ux-2026-11-30`; `main` protegida sin cambios (`9371492ebe968f9b4f6913d1d6f5e319c5e063e9`). Lote anterior Lote19: commit `0d513cee25f78d835de88245fe14587ac5501487`.
- Fuente: Parte V DOCX §§6.5.4–6.5.5; artifact 15596249451 / run 46871152142.
- Archivo productivo: `modulos/modulo7.html`; backup exacto: `f19f802ea64c3a9162c35d0151750b1a33384887` (blob previo `f19f802ea64c3a9162c35d0151750b1a33384887`).
- Implementación: diferencia entre START y alimentación del switch; ubicación orientativa de fusilera; Kill Switch; precaución sobre señal Shock; acceso a paneles/tanque; EFI y ejemplo Honda Africa Twin 2022 FUEL PUMP 10 A, no extrapolable.
- Medios: image22, image25–28, image30–31 inspeccionadas; image23 excluida como pinout genérico; image29 QR no verificable. No se publican asignaciones de colores ni diagramas universales.
- Pruebas: cotejo textual, inspección visual de medios y revisión estática del fragmento; no se ejecutaron suites locales ni Actions.
- Estado: texto integrado; medios pendientes. Próximo: seguir con la siguiente brecha fuente de Parte V no integrada y revisar las imágenes publicables sin detener el desarrollo.


## MAN-CP-MAN-ELECTRICAL-CONTENT-102-LOTE21 — Parte VII / desinstalación y reactivación (2026-12-05)
- HEAD de inicio: `c00947caf2afe52149c13d441f75342763956976`; rama `redesign/manual-ux-2026-11-30`; `main` protegida sin cambios (`9371492ebe968f9b4f6913d1d6f5e319c5e063e9`). Lote20: `c00947caf2afe52149c13d441f75342763956976`.
- Fuente: Parte VII DOCX, secciones VIII (desinstalación) y IX (reactivación), artifact 15596249451 / run 46871152142.
- Archivo productivo: `modulos/modulo9.html`; backup exacto: `ed8624efcdf9fee70fe7e8ede50201e3a66aa15a` (blob previo `ed8624efcdf9fee70fe7e8ede50201e3a66aa15a`).
- Implementación: M9 §9.4 desinstalación y §9.5 reactivación. Se documentan localización, inventario, restauración de circuitos, pruebas, OT, evidencia, notificación a Monitoreo, evaluación de unidad, REC, autorización de reprogramación y cierre.
- Privacidad: no publicar IMEI/SIM ni fotos identificables; resguardo solo en sistemas internos autorizados.
- Matriz: filas 367–464 y 465–481 actualizadas de ausentes a implementadas en texto.
- Pruebas: cotejo documental y revisión estática del HTML; sin suites locales ni Actions.
- Estado: texto implementado; prueba Beta de navegación/lectura pendiente. Próximo: continuar con pruebas de instalación/monitoreo y demás brechas Parte VII.


## MAN-CP-MAN-ELECTRICAL-CONTENT-102-LOTE22 — Parte VII / pruebas manuales y Monitoreo (2026-12-05)
- HEAD de inicio: `ceef54ebf90a9149018501f9d57a8c1fc3691842`; rama `redesign/manual-ux-2026-11-30`; `main` protegida sin cambios (`9371492ebe968f9b4f6913d1d6f5e319c5e063e9`). Lote21: `ceef54ebf90a9149018501f9d57a8c1fc3691842`.
- Fuente: Parte VII DOCX, pruebas de funcionamiento 144–155 y Monitoreo 204–227; artifact 15596249451 / run 46871152142.
- Archivo productivo: `modulos/modulo4.html`; backup exacto: `61aea080354dadb416cf184643d9bcfb6a28a70e`.
- Implementación: M4 §4.4.1 incorpora comunicación y GNSS al checklist; separa resultados por función instalada y advierte que LED no acredita ubicación. M4 §4.4.6 ya contiene flujo de coordinación remota.
- Matriz y Beta: actualización pendiente para el siguiente checkpoint.
- Pruebas: cotejo fuente y revisión estática; no se ejecutaron suites locales ni Actions. Beta física de funciones sigue pendiente.
- Próximo: actualizar matriz/Beta, revisar puesta en marcha/estados LED y campos de OT; continuar Parte VII.


## MAN-CP-MAN-ELECTRICAL-CONTENT-102-LOTE23 — Parte VII / autodescarga de batería (2026-12-05)
- HEAD de inicio: `e3c3bf26a6bb09eb09373836f8cf3de227b4cfc4`; rama `redesign/manual-ux-2026-11-30`; `main` protegida sin cambios (`9371492ebe968f9b4f6913d1d6f5e319c5e063e9`). Lote22: `e3c3bf26a6bb09eb09373836f8cf3de227b4cfc4`.
- Fuente: Parte VII DOCX, estado de batería/autodescarga 806–829; artifact 15596249451 / run 46871152142.
- Archivo productivo: `modulos/modulo8.html`; backup exacto: `a41e830800a0b30c1c651598170ba647b1de8835`.
- Implementación: M8 §8.4.5 incorpora la comprobación de autodescarga de 24–48 h con condiciones de banco y autorización OEM; advierte sobre desconexión de batería en el vehículo y exige confirmar con prueba de capacidad/conductancia.
- La tabla de 0,58 mA, comparación 180/35/145 mA y tablas de tensión/carga ya estaban implementadas; no se duplicaron.
- Matriz de trazabilidad: pendiente de reconciliación en el siguiente commit.
- Pruebas: cotejo de fuente y revisión estática; sin suites locales ni Actions.
- Próximo: actualizar matriz y continuar con los bloques restantes de diagnóstico Parte VII.


## MAN-CP-MAN-ELECTRICAL-CONTENT-102-LOTE24 — Parte VII / protección y reinstalación (2026-12-05)
- HEAD de inicio: `cefa5af16f4971e4ae7bbe9e319ec64bb89f110e`; rama `redesign/manual-ux-2026-11-30`; `main` protegida sin cambios (`9371492ebe968f9b4f6913d1d6f5e319c5e063e9`). Lote23: `cefa5af16f4971e4ae7bbe9e319ec64bb89f110e`.
- Fuente: Parte VII DOCX §§8.5–8.7; artifact 15596249451 / run 46871152142.
- Archivo productivo: `modulos/modulo4.html`; backup exacto: `315762ce25d713a671e284dd79a3651b2311b290`.
- Implementación: M4 §§4.4.2–4.4.4 amplía ocultamiento, accesibilidad de mantenimiento, recorrido del arnés, protección de conectores, reinstalación de paneles y verificación de mecanismos/funciones.
- Pruebas: cotejo documental y revisión estática; sin suites locales ni Actions. Beta física pendiente.
- Próximo: actualizar matriz y continuar con requisitos de aceptación y brechas de diagnóstico de Parte VII.


## MAN-CP-MAN-ELECTRICAL-CONTENT-102-TRAZABILIDAD-PARTEVII-2026-12-05
- HEAD de inicio: `e30b5fb6831719807cd9d0985d923e565e22af5d`; rama `redesign/manual-ux-2026-11-30`; `main` protegida sin cambios (`9371492ebe968f9b4f6913d1d6f5e319c5e063e9`).
- Reconciliación documental de lotes 21–24: M4 pruebas/OT/Monitoreo/protección/reinstalación; M9 desinstalación/reactivación; M8 diagnóstico de dispositivo/reclamos/batería.
- Se actualizó la sección de estado vigente en `Matriz_trazabilidad_fuentes_web.md`; las notas históricas anteriores se conservan.
- Beta manual: puntos M4/M8/M9 agregados, todos pendientes de ejecución física; no se simulan como PASS.
- Pendientes: criterios de aceptación 305–366, estados LED por modelo/firmware, pinouts OEM y valores contradictorios. Próximo: continuar con aceptación de instalación y no reabrir bloques ya cubiertos.


## MAN-CP-MAN-ELECTRICAL-CONTENT-102-LOTE25 — Parte VII / criterio de aceptación (2026-12-05)
- HEAD de inicio: `3fec7722db2a24236df7faf6bb04f26358916a36`; rama `redesign/manual-ux-2026-11-30`; `main` protegida sin cambios (`9371492ebe968f9b4f6913d1d6f5e319c5e063e9`).
- Fuente: Parte VII DOCX §§8.8–8.9; artifact 15596249451 / run 46871152142.
- Archivo productivo: `modulos/modulo4.html`; backup exacto: `b981d70b70d94340698d1b2260f199ce4b148c62`.
- Implementación: nuevo M4 §4.4.8 consolida criterio de aceptación por seguridad, electricidad, arnés, componentes, integridad física, pruebas, documentación y limpieza. §4.4.6 aclara que pruebas obligatorias pendientes/fallas sin corregir impiden declarar la instalación aprobada.
- Matriz/Beta: actualización pendiente en el siguiente checkpoint.
- Pruebas: cotejo fuente y revisión estática; sin suites locales ni Actions.
- Próximo: continuar con la siguiente brecha Parte VII y actualizar trazabilidad.


## MAN-CP-MAN-ELECTRICAL-CONTENT-102-LOTE25-CIERRE (2026-12-05)
- Commit de implementación: `ab5fb66311899da4d6cd0a8a838ad8801ebf2681` en `redesign/manual-ux-2026-11-30`; `main` sigue protegida.
- M4 §4.4.8 implementado y §4.4.6 alineado con criterio de aceptación de Parte VII §§8.8–8.9.
- Matriz 305–366 actualizada a implementado en texto; Beta incluye verificación manual pendiente.
- No se ejecutaron pruebas físicas ni se marca aceptación Beta.
- Próximo: auditar la brecha 515–592 de diagnóstico de instalación/relé/periféricos, sin añadir pinouts ni procedimientos OEM no verificados.


## MAN-CP-MAN-ELECTRICAL-CONTENT-102-LOTE26 — Parte VII / no arranca tras bloqueo (2026-12-05)
- HEAD de inicio: `467341e8fe9b99d519d39fa0e18ac5f92ccc2245`; rama `redesign/manual-ux-2026-11-30`; `main` protegida sin cambios (`9371492ebe968f9b4f6913d1d6f5e319c5e063e9`).
- Fuente: Parte VII DOCX, fallas de instalación 515–592; artifact 15596249451 / run 46871152142.
- Archivo productivo: `modulos/modulo8.html`; backup exacto: `8722422c83ceaaca129bb32cd65b138585027cc1`.
- Implementación: M8 §8.3 incorpora flujo de parada/escalamiento ante no-arranque después de prueba de bloqueo, consulta de fusibles OEM, comprobación segura, reemplazo de igual tipo/amperaje y derivación.
- Bloqueado/no incorporado: pinout 87a e instrucción de invertir terminales; requiere validación de la configuración específica.
- Pruebas: cotejo documental y revisión estática; sin suites locales ni Actions.
- Próximo: actualizar matriz/Beta y continuar con fallas de instalación/periféricos no bloqueadas por pinout OEM.


## MAN-CP-MAN-ELECTRICAL-CONTENT-102-TRAZABILIDAD-LOTE25-26 (2026-12-05)
- HEAD de inicio: `e47c8c5b98e7fadb6ba0e2f7501489e035d714d4`; rama `redesign/manual-ux-2026-11-30`; `main` protegida sin cambios (`9371492ebe968f9b4f6913d1d6f5e319c5e063e9`).
- Lote25: M4 §4.4.8 criterio de aceptación y §4.4.6 cierre condicionado; matriz 305–366 implementado.
- Lote26: M8 §8.3 diagnóstico seguro de no-arranque después de bloqueo; matriz 515–592 parcial con pinout 87a e inversión genérica excluidos.
- Beta manual actualizada; ninguna prueba física se marca ejecutada.
- Próximo: continuar con causas de instalación/periféricos sin pinouts no validados y revisar estados LED únicamente cuando se identifique modelo/firmware.


## MAN-CP-MAN-ELECTRICAL-CONTENT-102-LOTE27 — PDF páginas 63–68 / localización de bomba (2026-12-05)
- HEAD de inicio: `b8b801cae07d865437703da849b6281767071448`; rama `redesign/manual-ux-2026-11-30`; `main` protegida sin cambios (`9371492ebe968f9b4f6913d1d6f5e319c5e063e9`).
- Fuente: Manual Borrador.pdf, páginas 63–68; Parte V DOCX §§6.5.2–6.5.3; artifact 15596249451 / run 46871152142.
- Archivo productivo: `modulos/modulo7.html`; backup exacto: `59c854809cce87b335cd90d36982e9db141d9267`.
- Implementación: M7 §7.5 amplía la localización de fusibles/relés de bomba, consulta de diagrama OEM, identificación por variante, acceso a fusilera, recorrido de arnés y restricciones de continuidad.
- No se añadieron cortes, pinouts, colores, pruebas en vivo ni simulación manual de pestillos.
- Próximo: actualizar matriz/Beta, integrar medios originales aprobados y continuar cotejo PDF.


## MAN-CP-MAN-ELECTRICAL-CONTENT-102-LOTE28 — PDF páginas 74–76 / motocross 2T (2026-12-05)
- HEAD de inicio: `e8b7d8594cb7537cd2901290b83170c20714ae98`; rama `redesign/manual-ux-2026-11-30`; `main` protegida sin cambios (`9371492ebe968f9b4f6913d1d6f5e319c5e063e9`).
- Fuente: Manual Borrador.pdf páginas 74–76; Parte V DOCX §§6.5.5–6.5.6.
- Archivo productivo: `modulos/modulo9.html`; backup exacto: `f8db617f565e57ed347842ab50292078033c467f`.
- Implementación: M9 §9.1 especifica restricción para motocross de competición 2T sin DC/batería compatible y alternativa GPS Móvil.
- No se añadieron procedimientos eléctricos específicos de CDI/bobina ni pinouts.
- Próximo: actualizar matriz/Beta y continuar cotejo PDF.


## MAN-CP-MAN-ELECTRICAL-CONTENT-102-LOTE29 — PDF páginas 97–98 / coordinación Monitoreo (2026-12-05)
- HEAD de inicio: `2abc2a037e666467a7daa9005913b155ffd89f9f`; rama `redesign/manual-ux-2026-11-30`; `main` protegida sin cambios (`9371492ebe968f9b4f6913d1d6f5e319c5e063e9`).
- Fuente: Manual Borrador.pdf páginas 97–98; Parte VII §8.4.
- Archivo productivo: `modulos/modulo4.html`; backup exacto: `242098d632d9e2191f8aaa772e7485853db687fa`.
- Implementación: M4 §4.4.6 añade modelo de mensaje con campos editables y referencia de ubicación/puntos cercanos para comparación GNSS.
- Privacidad: datos identificables solo en canales/sistemas corporativos autorizados.
- Próximo: actualizar matriz/Beta y continuar revisión del PDF.


## MAN-CP-MAN-ELECTRICAL-CONTENT-102-LOTE30 — PDF páginas 109–115 / revisión por falla (2026-12-05)
- HEAD de inicio: `93a040f1d099ff8eaebdb2d0b20bdc6292a35034`; rama `redesign/manual-ux-2026-11-30`; `main` protegida sin cambios (`9371492ebe968f9b4f6913d1d6f5e319c5e063e9`).
- Fuente: Manual Borrador.pdf páginas 109–115; Parte VII sección X.
- Archivo productivo: `modulos/modulo8.html`; backup exacto: `f82d7cb91f7a60a4257d41ca9872334552fae297`.
- Implementación: M8 §§8.2–8.3 amplía REC, señal IGN/movimiento falso, botón de pánico y causas externas al GPS.
- No se incorporan pinouts, colores, pruebas de corte ni reparación mecánica fuera de competencia.
- Próximo: actualizar matriz/Beta y continuar cotejo de las páginas restantes del PDF.


## MAN-CP-MAN-ELECTRICAL-CONTENT-102-COBERTURA-PDF-63-115 (2026-12-05)
- HEAD de inicio: `bc64085d34cdac93702fb4dd9b3e437e5fd529d7`; rama `redesign/manual-ux-2026-11-30`; `main` protegida sin cambios (`9371492ebe968f9b4f6913d1d6f5e319c5e063e9`).
- Reconciliación PDF 63–115: M7 §7.5 (bomba/ignición); M9 §§9.1/9.3/9.4/9.5 (restricciones, desinstalación y reactivación); M4 §§4.4.1–4.4.8 (pruebas, Monitoreo, protección, aceptación); M8 §§8.2–8.4 (diagnóstico).
- Matriz de trazabilidad y Beta actualizadas. Pruebas físicas permanecen pendientes; no se marcan PASS.
- Medios candidatos: image15–17 Ford Territory 2025 e image31 Honda Africa Twin 2022; integración binaria pendiente. image5/6 excluidas por marca de agua; diagramas de pinout no se generalizan.
- Próximo: resolver incorporación de medios, identificar LED por modelo/firmware y seguir con los archivos fuente Word/PDF aún no cotejados.


## MAN-CONTENT-PARITY-PART-I-001 — precisión GNSS y glosario (2026-12-05)
- HEAD de inicio: `13dd691e142cae945251f20b166fac8de5c5d632`; rama `redesign/manual-ux-2026-11-30`; `main` protegida, sin cambios en esta tarea.
- Fuente: `Manual Borrador_parte I.docx`, §§1.1–1.3 y términos GNSS/A-GPS/IMEI/ICCID; extracción cotejada en artifact `fuentes-texto-trazabilidad`, run `47522657129`, artifact `15933674195`.
- Archivo productivo: `modulos/modulo1.html`; backup exacto: blob `c4a427dc75945600818d3421c263a0c7c470aab7`.
- Implementación: M1 §1.1.2 corrige «triangulación» por trilateración, explica el cálculo con tiempos/distancias satelitales y distingue GNSS de las constelaciones GPS, GLONASS, Galileo y BeiDou. Se aclara el papel auxiliar de A-GPS sin atribuir a la red celular el cálculo de posición.
- Glosario M1 incorpora GNSS, trilateración, A-GPS, TTFF, GSM/LTE, IMEI e ICCID, con nota de tratamiento de identificadores por canales autorizados.
- No se alteran pines, cableados, procedimientos eléctricos ni datos de conexión de equipos.
- Revisión: cambios textuales localizados y anclas HTML verificadas; Beta visual/lectura y cotejo editorial pendientes. No se declara prueba física ni accesibilidad manual.
- Próximo: continuar cotejo Parte I–II, especialmente diferencias de pinout por modelo, y revisar herramientas/recepción en Partes III–V.

## MAN-CONTENT-PARITY-PART-II-001 — capacidades y seguridad de conectores (2026-12-05)
- HEAD de inicio: `f89ff1b12a15252a2d231f32f4bf2a2fa13d2da7`; rama `redesign/manual-ux-2026-11-30`; `main` no modificada.
- Fuente: `Manual Borrador_parte I.docx`, Parte II, párrafos 199–228 y secciones GV58LAU/GV75W; artifact `15933674195`, run `47522657129`.
- Archivo productivo: `modulos/modulo2.html`; backup exacto: blob `7468584ab01020cddd5675eb37e2e11ac881c069`.
- Implementación: M2 explicita las cuatro áreas funcionales de la fuente (localización, alertas/conducción, comunicación/seguridad y telemetría/sensores) y aclara que dependen del modelo, accesorios y configuración.
- Seguridad: se elimina la instrucción genérica de suprimir el conector GV75W y empalmar directamente; se indica detener y solicitar conector/arnés compatible o procedimiento aprobado. Se sustituye la secuencia universal de conexión por color en GV58LAU por referencia a ficha técnica y secuencia del fabricante.
- Revisión: cambios textuales exactos y HTML estático; pinouts existentes no se han ampliado ni generalizado. Beta visual y verificación de hardware pendientes.
- Próximo: continuar cotejo de Parte II, revisar periféricos y avanzar a Parte III herramientas.

## MAN-CONTENT-PARITY-PART-III-001 — medición segura de corriente (2026-12-05)
- HEAD de inicio: `7f8dd7928e780b180715c23795815a4f22075ced`; rama `redesign/manual-ux-2026-11-30`; `main` protegida.
- Fuente: `Manual Borrador_parte I.docx`, Parte III, párrafos 423–444; artifact `15933674195`, run `47522657129`.
- Archivo productivo: `modulos/modulo5.html`; backup exacto: blob `b97bd50176a3beedd4f809930229bf61559afde8`.
- Implementación: M5 distingue mediciones de resistencia/continuidad (circuito desenergizado) de medición de corriente (circuito energizado y multímetro en serie). Añade límites de rango, bornes, fusible interno, prohibición de colocar el amperímetro en paralelo con batería, exclusión de corrientes de arranque y restauración de la punta roja al borne V/Ω.
- La medición de consumo en reposo queda condicionada a tiempos y estados definidos por el fabricante del vehículo.
- Revisión: bloque HTML localizado y advertencia corregida; no se realizaron mediciones físicas ni pruebas Beta.
- Próximo: continuar con las herramientas restantes de Parte III y el cotejo de las Partes IV–VI.

## MAN-MEDIA-FUEL-IGNITION-001 — identificación de figuras OEM fuente (2026-12-05)
- HEAD de inicio: `1fa86e0be3cb2865c24f58d970490c6241d6d3f0`; rama `redesign/manual-ux-2026-11-30`; `main` protegida.
- Fuente: `Manual Borrador_parte V.docx`, mapa `docx_image_context.tsv`, artifact `15933674195` / run `47522657129`; medios extraídos del artifact `15933803623`.
- Archivo productivo: `modulos/modulo7.html`; backup exacto: blob `5c63205cd5708a0bd1a34aa4cf651d3f6811ca7f`.
- Revisión visual: image15 = tabla de relé Ford Territory 2025, RY02 relé de encendido n.º 1; image16 = tabla/diagrama Ford Territory 2025, F29 10 A fusible principal de encendido; image31 = fusilera Honda Africa Twin 2022, FUEL PUMP 10 A.
- M7 incorpora el contexto textual específico y limita los datos a esos modelos/años. No extrapolar ubicación ni amperaje a otros vehículos.
- image17 (foto de caja Ford) queda pendiente de validar correspondencia exacta con el diagrama antes de publicación. image5/image6 siguen excluidas por marcas de agua.
- Los binarios image15/image16/image31 todavía no se han incorporado al árbol del sitio; pendiente el flujo de transferencia/publicación de medios. La revisión visual confirma contenido, no calidad final responsive en el manual.
- Próximo: resolver integración de los tres binarios y después revisar visualmente M7 en móvil/escritorio.


## MAN-SOURCE-MIGRATION-NO-PDF-003 — M11 con medios independientes
- Las figuras M11 se generan desde image2.jpeg (unidad/arnés) e image3.png (formulario) del DOCX ST-907; el texto operativo permanece como HTML. No se usan páginas PDF renderizadas. QA pendiente.


## MAN-MODULE-JC371-001 — M12 integrado
- Se genera modulos/modulo12.html desde el DOCX fuente, con 18 secciones, 29 referencias de imagen y 28 WebP únicas.
- Inventario y SHA-256: documentos/gestion/Auditoria_MAN-MODULE-JC371-IMPLEMENTATION-001.md.
- QA pendiente; ubicación de montaje no se declara definitiva.


## MAN-WORD-MIGRATION-002-PARTE-IV-MOTO
- M4 incorpora configuración de relé para motocicletas con pulso negativo, dos imágenes originales del DOCX y advertencias de aplicación por modelo.
- Auditoría: documentos/gestion/Auditoria_MAN-WORD-MIGRATION-002-PARTE-IV-MOTO.md. Respaldo temporal no versionado.
- QA responsive, navegación y axe pendientes.



## MAN-MEDIA-FUEL-IGNITION-001 — integración de figuras originales
- Medios extraídos de Manual Borrador_parte V.docx y publicados como WebP en assets/images: ford-territory-2025-rele-encendido-ry02.webp, ford-territory-2025-fusible-encendido-f29.webp y honda-africa-twin-2022-fusible-bomba-combustible.webp.
- M7 incorpora las tres figuras en contexto, con texto alternativo, pies, carga diferida y proporción conservada mediante CSS responsive.
- image17 continúa excluida; revisión visual Beta móvil/escritorio pendiente.
- Integración reproducible desde el flujo de extracción; no se publican asignaciones universales.


