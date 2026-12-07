# Checkpoint de continuidad — Manual

## MAN-CP-MAN-CONTENT-PARITY-PART-III-PREINSTALL-001 — inicio de implementación controlada (2026-12-05)
- HEAD al iniciar: `ddb8b4f59ac1e514943837ecbf5af52108afc93a`; rama `redesign/manual-ux-2026-11-30`; `main` protegida.
- Auditoría y plan creados: `Auditoria_MAN-CONTENT-PARITY-PART-III-PREINSTALL-001.md` (commit `256bbe52323be1fdcba92048ae509aeb8108f402`) y `Plan_MAN-CONTENT-PARITY-PART-III-PREINSTALL-001.md` (commit `ddb8b4f59ac1e514943837ecbf5af52108afc93a`).
- Respaldos exactos por blob inmutable: M3 `5973ec12135cc5ed603680f1ee6393ad7cf44d41`; M5 `94901a907a0986001a7b9e0efb8d795a68903040`.
- Alcance autorizado: corregir contradicción de desconexión de batería en M3 para adoptar criterio OEM no automático, y añadir en M5 advertencia de no identificar CAN/coaxial/fibra óptica solo por apariencia; confirmar con etiquetas/diagrama OEM y no cortar/probar/empalmar sin autorización. No alterar cableados específicos, imágenes ni estilos.
- Cobertura ya confirmada sin cambios: sistemas 12/24 V, serie/paralelo (M3 expresa correctamente tensión y capacidad Ah), multímetro para medición de tensión y selección de relé por voltaje. No reintroducir estimación por brillo del probador de línea.
- Próximo inmediato: aplicar dos cambios textuales mínimos, revisar diffs frente a los blobs de respaldo y ejecutar validación HTML/Code Review.

## MAN-CP-MAN-CONTINUITY-2026-12-05 — V6–V8 y Parte III §§9–12 (2026-12-05)
- HEAD de inicio de esta continuación: `bffff98edb84e319dcda8b659b9eb259513facd2`; rama `redesign/manual-ux-2026-11-30`; `main` continúa protegida.
- **MAN-WORD-MIGRATION-002-PARTEII-V6-V8-TEXTO-001:** cotejo visual primario image25–image30 completado. image25 original recuperado del artifact `15933803623` (148,181 B, 889×523, SHA-256 `e465472c14e16dfd91019d3d76a0aa5ad5bb30ba39c7db5e65540183e3444609`). Candidato WebP generado (33,328 B, SHA-256 `34993f9c6f61961aa42478df4864379851365a22d39e49cac8fdfd3e0f1231ae`), siete testigos/precaución preservados y decodificación/RIFF PASS. image26 corresponde a bloque ya publicado; image27=image29 e image28=image30 duplicados exactos y corresponden a grupos existentes. No se duplican figuras ni se cambia HTML/CSS.
- La publicación del WebP sigue pendiente: el asset remoto continúa siendo el blob truncado `662b9d5544cebf14fe07e9a6ccd186e1a5241c43`. La extracción ZIP ahora está disponible localmente; el conector permite crear blobs Git, pero el paso de transferencia del binario al contenido de la acción aún no se ha completado. No declarar reparación productiva.
- Registros V6–V8 actualizados: auditoría commit `0581f2375b61554d42250365e4f87ddbd07d2413`; plan `42e31cb501c16a45c14cc3fb20cedebfab70a165`; Beta `10e1c4e6c246c7e22180d7b23185d262d8a70e8d`; matriz `5339ecd6816588fd1ae28d009c815a8684d57700`; changelog `2e4e65af634df31d3ecc42916d0053cc1f5f40c1`.
- **MAN-CONTENT-PARITY-PART-III-INSPECTION-001:** cotejo de Parte III, párrafos 1–49 (§§9–12), con M3 §3.1.7–3.1.10 completado. Inspección interior/exterior, herramientas/repuesto, registro, comunicación, teléfono, firma y condición previa al inicio están cubiertos. No se requiere cambio productivo.
- Auditoría Parte III commit `ef1d1ee8d173d908b7e1ae369015b258c642ab3a`; plan `505e1edb3d21e360a997d24c07fe40fdcfb7313e`; tareas `fd22ce34981775630897266faa20610c2feeaba1`; Beta `77b6068877563f843a2308e55731456b8e800308`; matriz `fac6715f32ba8de838823d1644785b1a62616ea0`; changelog `7e6cc326f8df54877fdb5ddeff38716ab93596ee`.
- Beta real móvil/escritorio y prueba práctica siguen pendientes; no se marcan PASS.
- **Siguiente tarea:** cotejar Parte III sección VI (consideraciones pre-instalación) con M3/M2/M5: voltaje operativo 12/24 V, configuración de baterías, selección de relé, métodos de verificación y advertencias de cableado/coaxial/fibra óptica. Revisar cada instrucción eléctrica contra fuente y normas de seguridad; no generalizar pinouts ni recomendar desconexión de batería.
- Checkpoint actualizado desde HEAD `7e6cc326f8df54877fdb5ddeff38716ab93596ee`.


## MAN-CP-MAN-ELECTRICAL-CONTENT-102-PARTEII-V5-IMG-001 — cotejo visual primario completado (2026-12-05)
- HEAD de inicio: `77c533603a64655c639e9e5ad94ceb868e0811c3`; HEAD documental previo: `ee3480127147a21639bf671bb58b48e8c9c02e0c`; rama `redesign/manual-ux-2026-11-30`; `main` protegida en `9371492ebe968f9b4f6913d1d6f5e319c5e063e9`.
- Fuente primaria image18–image24 recuperada del artifact `15933803623`; tamaños y SHA-256 coinciden con el inventario de auditoría. WMF/EMF convertidos únicamente en copias de inspección.
- Correspondencias visuales confirmadas con los siete recursos existentes de M3: image18 llave/tablero; image19 freno de estacionamiento; image20 pedal; image21 cambio manual; image22 selector automático; image23 posiciones LOCK/ACC/IGN/START; image24 botón Start/Stop. No se detectan omisiones visuales relevantes ni marcas de agua visibles; no se modifican HTML/CSS/assets.
- Smart Key continúa condicionado a instrucciones OEM; no se adopta secuencia fija de pulsaciones de la presentación derivada.
- Auditoría, plan, Beta, matriz, changelog y registro Tareas_activas_36 actualizados. Commits documentales: `914245400b4094180fe664623c44eebc60ee5f35`, `9e2ea45e69436432707553c1de59627609583c0d`, `32e8a30a3d509c33a7b40e4c3c9685c8685d728e`, `e22f10b93e2b42feb56205837ca7bc0ecbabecc5`, `ee3480127147a21639bf671bb58b48e8c9c02e0c`, `b6d7a93c6fb1a034f3166084d5dd06e689a19a4e`.
- Beta responsive móvil/escritorio y prueba práctica supervisada siguen pendientes; no se declaran ejecutadas.
- La tarea independiente `MAN-IMG-ASSET-TESTIGOS-001` sigue abierta solo por publicación del WebP primario; image25 y candidato están verificados localmente, pero la transferencia binaria al repositorio sigue sin ruta directa en el conector.
- Próximo: resolver publicación binaria de image25 sin alterar `main`; después continuar con la siguiente brecha no bloqueada de las fuentes Parte II.
- Checkpoint actualizado desde HEAD `b6d7a93c6fb1a034f3166084d5dd06e689a19a4e`.


## MAN-CP-MAN-IMG-ASSET-TESTIGOS-001 — cotejo de medios y revisión responsive estática (2026-12-05)
- HEAD de inicio verificado: `5ec6fde963f09a5ed866ce10f8f0e89062ce4114`; rama `redesign/manual-ux-2026-11-30`; base protegida `main` en `9371492ebe968f9b4f6913d1d6f5e319c5e063e9`. Comparación: 2,493 commits ahead / 4 behind; no se sincroniza ni modifica main.
- Fuente primaria image25 extraída del artifact `15933803623`: 148,181 B, 889×523, SHA-256 `e465472c14e16dfd91019d3e76a0aa5ad5bb30ba39c7db5e65540183e3444609`. Se verifican los siete testigos y la precaución integrada.
- WebP candidato reproducido desde image25 con calidad 88/método 6: 33,328 B, SHA-256 `34993f9c6f61961aa42478df4864379851365a22d39e49cac8fdfd3e0f1231ae`; decodificación PASS, RIFF declarado = 33,328 B, dimensiones 889×523 y revisión visual PASS.
- Cotejo visual de image26–image30 contra el bloque vigente de M3: image26 corresponde al diagrama del habitáculo ya publicado como `m1_inspeccion_de_vehiculo_12.png`; image27=image29 son el mismo grupo de seis funciones ya representado por `m1_inspeccion_de_vehiculo_14.png`; image28=image30 son el mismo grupo de controles ya representado por `m1_inspeccion_de_vehiculo_15.png`. No se detecta una brecha que justifique duplicar esos grupos.
- M3 HTML conserva la referencia/alt de testigos y las tres figuras ya existentes. CSS revisado: `.dashboard-warning-layout` usa grid adaptable, ancho máximo 680 px, columna lateral de 96 px (72 px hasta 480 px), y la imagen se ajusta al 100% sin alterar proporción. La revisión es estática; no equivale a prueba real en navegador/dispositivo.
- El WebP primario aún no se publicó: el conector GitHub disponible no expone una acción de transferencia directa de archivo binario y no se simula un commit de asset. El blob productivo truncado `662b9d5544cebf14fe07e9a6ccd186e1a5241c43` permanece sin cambios. No se modificaron HTML/CSS ni recursos productivos.
- Estado: fuente primaria y candidato validados; cotejo de image26–30 sin duplicación completado; publicación binaria y Beta responsive real pendientes. Auditoría/plan/tareas/Beta/matriz/changelog previos conservan sus registros; actualizar con el cierre de publicación.
- Próximo: resolver una ruta de transferencia binaria compatible, reemplazar el WebP manteniendo respaldo, inspeccionar el diff/Code Review y ejecutar revisión visual móvil/escritorio; después continuar con la siguiente brecha no bloqueada de las fuentes Parte II.
- Checkpoint actualizado desde HEAD `5ec6fde963f09a5ed866ce10f8f0e89062ce4114`.


## MAN-CP-MAN-IMG-ASSET-TESTIGOS-001 — fuente primaria recuperada (2026-12-05)
- HEAD de inicio: `f321836b402e3374e2cfd2dd4fe603496bd2285a`; rama `redesign/manual-ux-2026-11-30`; `main` protegida en `9371492ebe968f9b4f6913d1d6f5e319c5e063e9`. No se modificó main ni se sincronizó la divergencia.
- Artifact GitHub Actions `15933803623` recuperado. Se extrajo DOCX Parte II image25 y se confirmó el hash primario registrado: 148,181 B, 889×523, SHA-256 `e465472c14e16dfd91019d3e76a0aa5ad5bb30ba39c7db5e65540183e3444609`.
- Candidato WebP local desde image25: 33,328 B, SHA-256 `34993f9c6f61961aa42478df4864379851365a22d39e49cac8fdfd3e0f1231ae`; siete testigos + precaución integrada preservados; decodificación y RIFF PASS.
- Image26–30 recuperadas. image27=image29 (622,800 B, 979×567, SHA-256 `f41d1f489e5a24a39fb2495b0c3e6949c725616e4666148bf081e8735cb2cf02`); image28=image30 (334,942 B, 711×403, SHA-256 `10f1e7f6c980d443cb2e0d8d7213f03510e41cd9c3d67892fa891a0ad045dab9`). Image26: 306,804 B, 923×635, SHA-256 `c2f882e0a7381f5717e4fbce3f929041151517e7bfcd9bc88e07035d61bb7d69`.
- La fuente primaria image25 ya está recuperada; el WebP candidato aún no se publicó. El asset productivo de rama sigue truncado (blob `662b9d5544cebf14fe07e9a6ccd186e1a5241c43`).
- Auditoría, plan, tareas, Beta, matriz y changelog actualizados. Beta responsive pendiente.
- Próximo: resolver transferencia binaria y publicar el candidato WebP; después cotejar image26–30 con M3 y revisar responsive sin duplicar grupos.
- Checkpoint incluido en este commit documental.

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



## MAN-CP-MAN-CONTENT-PARITY-PART-III-PREINSTALL-001 — cierre estático (2026-12-05)
- HEAD previo a esta etapa: `62e09507038b3cde5ae8dedda9a9ec979ca99ec2`; rama `redesign/manual-ux-2026-11-30`; `main` no modificada.
- Auditoría/plan: `256bbe52323be1fdcba92048ae509aeb8108f402` / `ddb8b4f59ac1e514943837ecbf5af52108afc93a`; cierre de auditoría/plan: `3c43222bbea8bebedd3d4fed01d317af31e7d60e` / `7cef89dffdae3fba20cfec9c1239c2715730c5a1`.
- Respaldos inmutables: M3 `5973ec12135cc5ed603680f1ee6393ad7cf44d41`; M5 `94901a907a0986001a7b9e0efb8d795a68903040`.
- M3 commit `a0cea03696a62249ccd1bdbb789096dfbc3574fb`: desconexión de batería deja de ser una prohibición absoluta; se indica no desconectar automáticamente y consultar procedimiento OEM según tarea, distinguir mediciones energizadas/aislamiento y respetar límites SRS/airbag/líneas sensibles. Se conservan advertencias específicas Honda y escalamiento sin conducir el vehículo.
- M5 commit `620c60ecf4136b7b28571f7e50cfa7a9c7f2ca4e`: añadido criterio para no identificar CAN/coaxial/fibra óptica solo por apariencia; confirmar etiquetas/conectores/diagrama OEM y detener/escalar si no hay certeza.
- Cobertura sin cambios: 12/24 V, serie/paralelo y capacidad Ah, medición con multímetro y selección de relé por voltaje. No se adopta el brillo del probador de línea como medición.
- Code Review: PASS; diff limitado a un párrafo M3 y un elemento de lista M5. HTMLParser en ambos fragmentos: PASS. Beta de navegador/vehículo y validación OEM concreta: pendiente.
- Registros: tareas `35f95e7302ffefd09c2bae511bb49e3441f9fd73`; Beta `55ecddaf11e4351d926901373ef0b9abe29faa68`; matriz `61f1d478f60f75fc78021118f20194fbe52f6768`; changelog `4e8f5214bb286e7f6b994957b914efe0afc79a82`.
- **Siguiente:** Parte III, sección VII — desmontaje de paneles y ensamble de arnés. Cotejar herramientas plásticas, clips/tornillos, conectores, almacenamiento de piezas, daños accidentales, configuración de arnés y conexiones principales; mantener restricciones de SRS, CAN, especificaciones OEM y no generalizar colores/pinouts.
- Checkpoint actualizado desde HEAD `4e8f5214bb286e7f6b994957b914efe0afc79a82`.


## MAN-CP-MAN-CONTENT-PARITY-PART-III-INSTALL-001 — inicio (2026-12-05)
- HEAD al iniciar: `fb3f9994269758c2458491af506dcd6fbd3d3c86`; rama `redesign/manual-ux-2026-11-30`; `main` protegida.
- Auditoría/plan creados: `1441176f68a6ba233eb8a79a2297cde566cb3480` / `fb3f9994269758c2458491af506dcd6fbd3d3c86`.
- Respaldo M5 exacto previo al cambio: blob `19eb8df5ee828ddcea4113bdab1b4d9175c38b21`.
- Cobertura confirmada: M5 incluye desmontaje seguro de paneles, clips/tornillos, fotografías de orientación, almacenamiento de piezas y reporte de daños; M4 incluye ensamble, empalmes, selección de cable, tendido, fijación y distribución del arnés. No migrar colores, calibres ni puntos de conexión como reglas universales.
- Único cambio previsto: sustituir recomendación genérica de aerosol para clips rígidos por instrucción de no forzar y usar productos solo si fabricante confirma compatibilidad.

## MAN-CP-MAN-CONTENT-PARITY-PART-III-INSTALL-001 — cierre (2026-12-05)
- HEAD de inicio: `74ea7624fa5716ca33541c274ad3ed271b03233f`; rama de trabajo `redesign/manual-ux-2026-11-30`; `main` intacta.
- Auditoría/plan: `1441176f68a6ba233eb8a79a2297cde566cb3480` / `fb3f9994269758c2458491af506dcd6fbd3d3c86`; cierre de auditoría/plan `ce9214da80e853f94b196af08374265a7ef520d5` / `dc51a23393b181a28d27b9e49c1ae56f5df69098`.
- Respaldo M5: blob `19eb8df5ee828ddcea4113bdab1b4d9175c38b21`; M5 cambio commit `d7f076c334f9f18e201599455d3dc1ca027272b5`.
- M5 sustituye el consejo genérico de aplicar aerosol o girar clips rígidos por no forzar, consultar el método OEM y usar solo productos con compatibilidad confirmada para plásticos, acabados y componentes cercanos. Diff de una línea; Code Review y HTMLParser PASS.
- M5 cubre desmontaje, herramientas plásticas, clips/tornillos, fotografías de conectores, almacenamiento y reporte de daños. M4 cubre ensamble, empalmes, selección de cable por corriente/especificación, tendido, fijación y protección del arnés. No se generalizan colores, calibres ni puntos de conexión.
- Registros: tareas `24b55274c56b662b3a403f12d1e30a26bda1dc8f`; Beta `54ad266fb6717f1dc9da8ca8e8026b39ff849f7b`; matriz `47b3aac89ce69e92b2b95c0df53170ee09515edb`; changelog `a86f8937cd3153425520a52dd67fa43a34584120`.
- Beta práctica de desmontaje/reensamble y confirmación OEM de productos compatibles pendientes.
- **Siguiente:** revisar la continuación de Parte III después del párrafo 234 (calibre, empalmes y cableado) y los apartados siguientes del DOCX; cotejar con M4, sin introducir instrucciones universales de color/pinout.
- Checkpoint actualizado desde HEAD `a86f8937cd3153425520a52dd67fa43a34584120`.

## Nota de continuidad — Parte III §VII, subetapa de relés (2026-12-05)
- Durante la lectura continua de la fuente Parte III se confirmó que, después del párrafo 234, siguen selección de calibre/empalmes, advertencia calibre 16/22 y §§2.6–2.8 de configuración del relé, incluidos diagramas y un caso Mitsubishi L200 2025.
- M4 ya contiene ensamble y tendido del arnés con criterios por corriente/especificación, y una referencia de configuración Mitsubishi L200 2025. La siguiente auditoría debe comparar los pines/diagramas de la fuente con M4, verificar que el caso sea estrictamente específico y no convertirlo en procedimiento universal. No aplicar instrucciones de puente/polaridad sin validar documentación OEM y diagrama de la variante.
- El checkpoint previo que decía continuar tras el párrafo 234 se precisa: el siguiente punto exacto es Parte III §§2.5–2.8 (calibres, empalmes y configuración de relé), con prioridad en la revisión de seguridad del relay.


## MAN-CP-MAN-ELECTRICAL-CONTENT-102-LOTE31-RELAY-REVIEW — inicio de corrección complementaria (2026-12-06)
- Auditoría complementaria commit: `4b8dba06385d5a1b77c81d79d947bc56459fb4f3`.
- Hallazgo: M7 §7.1 aún publica topología genérica 30–85/señal negativa 86 y variante Mitsubishi L200 2025 con inversión 30/87a, aunque la decisión LOTE31 excluyó estas instrucciones por falta de evidencia OEM/variante.
- Respaldo exacto M7 antes de modificar: blob `fe0d8b4822591b8debeb35f95d15a429a4d8b935`.
- M4 §4.2–4.3 ya cubre empalmes y terminales; no generalizar calibres 16/22 ni color café. El contenido debe seleccionarse por corriente/especificación del equipo y vehículo.
- Próximo paso: plan complementario y neutralización de las instrucciones/figuras no validadas en M7 §7.1, conservando descripción general del relé y la sección independiente de motocicletas.
- `main` permanece protegida y sin escrituras.

- Plan complementario actualizado: `30d9a8fba80b2589ada85c9f8684cc5a672ca895`; alcance limitado a retirar el pinout genérico y el caso L200 no validados de M7 §7.1, manteniendo las referencias descriptivas y la sección de motocicletas.


## MAN-CP-MAN-ELECTRICAL-CONTENT-102-LOTE31-RELAY-REVIEW — implementación inicial (2026-12-06)
- Implementación M7 §7.1 commit `a5c148f29a07292711a4c9a4cc9cfae78373017b`; respaldo previo exacto `fe0d8b4822591b8debeb35f95d15a429a4d8b935`.
- Retirados el procedimiento genérico de puentes/señal negativa, el caso Mitsubishi L200 2025 y las figuras operativas de cableado asociadas. Se conserva explicación general de terminales, criterios de validación y bloque independiente de motocicletas.
- Revisión del diff: cambios localizados en el bloque de configuración básica y dos figuras del caso L200. Falta revisión de referencias/enlaces y estructura HTML final, actualización de Beta/changelog y cierre documental.
- No se ejecutó prueba OEM, vehículo ni Beta física.
- Ajuste posterior M7 commit `7151e761d6c3638423726c67a487f14c15828f8f`: el enlace de remisión desde §7.1 apunta ahora al ancla real de §7.5 (`m7-senales-push-start`).
- Registro de tareas actualizado en `Tareas_activas.md` (commit `b56a304afeb94a58ed69b7102f0bbbb210c0d3e4`): cierre parcial del conflicto de relés M7; restantes puntos MAN-SRC-007 siguen abiertos.
- Beta manual actualizada (commit `1246c59b6a480df61b292df142bf8d3af0b14cd8`): comprobaciones estáticas del bloque de relés marcadas; revisión visual desplegada y validación OEM/vehículo permanecen pendientes.
- Changelog actualizado con el alcance, respaldo, commits y límites de verificación (commit `84cd373eede5ec125cc858e439e3ebb64ea279c7`).

- Auditoría LOTE31 cerrada para la corrección documental/estática (commit `fec00da7ba76ffe8a487ac0e204960ace24474b4`); se mantienen explícitamente pendientes la validación OEM y la Beta visual/vehículo.

- Plan LOTE31 actualizado a COMPLETADO para la corrección documental (commit `2148c5b0440bcd52abfe20155bb21b0729a5ce2c`). Siguiente: continuar los puntos restantes de MAN-SRC-007 (prueba de cable sospechoso, simulación de pestillo, afirmación de corte de arranque en carretera, mediciones/Push Start y numeración), sin alterar contenido hasta auditar cada uno.


## MAN-SRC-007A — inicio (2026-12-06)
- Auditoría creada: `Auditoria_MAN-SRC-007A.md`, commit `9654dc4fde92fa0bb808bb39c88bbc132c6c6620`.
- Alcance: corregir la frase ambigua «El más seguro en carretera» para el bloqueo de arranque y sustituir «Puntee el cable sospechoso» por medición no invasiva en punto autorizado.
- Respaldo exacto M7: blob `8ac8fe0ca9f78870658c39dcb9a04c676f84359b`.
- Valores ON/START, cableado, diagramas y procedimientos específicos siguen fuera de alcance hasta validación OEM.
- Plan creado: `Plan_MAN-SRC-007A.md`, commit `eb726388891284d767e36f0d518c4daa7685f72b`.
- Implementación M7 MAN-SRC-007A: commit `cf2a767fac2106e3f84c4ecfc9d7cf5e65b9d567`; respaldo exacto `8ac8fe0ca9f78870658c39dcb9a04c676f84359b`. Se aclaró el alcance del bloqueo de arranque y se eliminó la ambigüedad de perforar/puntear el cable.
- Tareas MAN-SRC-007 actualizadas (commit `ef416ae1dc289d650e3c95f6bc9427ee30b66cae`): frase de bloqueo de arranque y medición IGN marcadas como correcciones completadas; otros puntos permanecen abiertos.
- Beta MAN-SRC-007A actualizada (commit `55690189306b8732b0ed4e45394e4a82bd090e8b`); validación OEM de ON/START y revisión visual desplegada siguen pendientes.
- Changelog MAN-SRC-007A actualizado (commit `18f88f3f77f5a57f96b3f429a1316a136af93be3`).
- Auditoría MAN-SRC-007A cerrada para las dos correcciones documentales (commit `23fd71cf621183bb463ee0e3f8f15de83ed3bd8b`); validación OEM/vehículo no realizada.
- Plan MAN-SRC-007A cerrado (commit `f04ff57efebb84c8940c49ede6191e47dee6e075`). Próxima subetapa: auditar valores y secuencia ON/START en M7 §§7.2–7.4 por variante, además de los restantes puntos de MAN-SRC-007; no generalizar mediciones ni conexiones sin documentación OEM.


## MAN-CP-M7-SOURCE-RESTORE-2026-12-06 — restitución de procedimientos e imágenes fuente

- Rama: redesign/manual-ux-2026-11-30. La rama main continúa protegida y sin modificaciones.
- Hallazgo rectificado: la decisión anterior de retirar el procedimiento general de relay, el caso Mitsubishi L200 GL 2025 y las imágenes asociadas fue incorrecta. La fuente primaria documentos/fuentes/Manual Borrador_parte III.docx contiene los párrafos 241–294 y las figuras correspondientes.
- M7 §7.1 restaurado en commit df51741ed3e58fa823e98a2fdeb65ea97b28ed9c: configuración general, descripción de terminales, secuencia y funcionamiento, excepción L200 GL 2025 y advertencias complementarias.
- Referencias visuales 3, 4 y 5 restauradas; los assets ya existían en assets/images/ y no se recrearon.
- Plan rectificado commit 438777fbbcf55033d6fd3a00695f7dd4294576c8; auditoría rectificada b5b266ca85a8c9bdf930516f0ad966080b231fd5; tareas reabiertas 82532cdee3623217f4df5b90fffdd739e3a972ea; Beta actualizada 9fafe8bb0779e53ed12e5aaa04c872c82812c10d.
- Verificación estática de M7: 35/35 etiquetas div, 65/65 etiquetas p; presencia de procedimiento general=true; mención de variante L200=true; referencias a imágenes restauradas=true, true, true.
- Alcance pendiente y abierto: cotejar Parte V y demás fuentes, recuperar/incorporar figuras faltantes de identificación de relés y fusibles de bomba e ignición, señales de botones, Kill Switch/ahogador, corte de arranque, BCM y otros métodos. Mantener los ejemplos ligados a modelo/año/versión; no reemplazar imágenes fuente por recreaciones.
- Beta visual móvil/escritorio, validación OEM y prueba práctica permanecen pendientes. La revisión estática no equivale a validación eléctrica.
- Próximo paso: auditar los medios originales de Parte III y Parte V contra las referencias reales de M7, elaborar inventario de figuras faltantes y continuar la migración sin eliminar instrucciones fuente.


## MAN-CP-M7-IMG-SOURCE-001 — inventario de figuras faltantes Parte V (2026-12-06)

- Fuente primaria revisada: Manual Borrador_parte V.docx y su directorio de medios extraídos.
- Auditoría creada: be0492360bf904a1ec6e280b6e1b494043a25e27.
- Plan creado: 8fc4782db29965906d0979ecfc38246512317574.
- Registro de tareas actualizado: a537ea34bf8d09722723301656c2cbbcee03b4db.
- Beta ampliada: 72926ef36640584bca335637b4c38fa3454bb76a.
- Inventario fuente: figuras para señales Push Start (image1–4), bomba (image5–14), ignición/fusilera/relé (image15–19), BCM (image20–21), bloqueo de arranque (image22–24), motocicletas/Kill Switch (image25–29), señal de ahogador/CDI (image30) y bomba EFI de motocicleta (image31).
- M7 actualmente tiene referencias a 14 imágenes y no presenta referencias rotas, pero el inventario demuestra que faltan figuras fuente para varios procedimientos. Los ejemplos Ford Territory 2025 (RY02/F29) y Honda Africa Twin 2022 (FUEL PUMP 10 A) ya están presentes; esto no cubre la totalidad de las figuras fuente.
- Próximo paso: verificar visualmente y por hash las imágenes originales frente a los assets existentes; incorporar binarios que falten y añadir cada figura en su sección correspondiente con texto alternativo y pie. No eliminar ni recrear las imágenes fuente.
- Pendientes: migración de figuras, revisión visual móvil/escritorio, Beta real y validación técnica/OEM. No declaradas como completadas.


## MAN-CP-M7-IMG-SOURCE-001 — integración parcial de figuras existentes (2026-12-06)

- M7 productivo commit: 916892c62770479f918baf87bd16e2e9b753b0fc.
- Recursos incorporados y visualmente inspeccionados: m3_boton_start_stop.webp, moto_kill_switch_referencia.webp y moto_rele_pulso_negativo.webp. Se añadieron texto alternativo y pies aclaratorios para evitar extrapolar ejemplos.
- Verificación estática posterior: 17 referencias únicas, 0 recursos inexistentes; div 35/35, p 65/65 y figure 6/6.
- Auditoría actualizada: 976caab68f5137ad0027528e2823d2a66bd9ca2f.
- Plan actualizado: 5ad07cb5e1f98fb65d208427e61d04065abeb828.
- Registro de tareas actualizado: 4418be9b54b23b7cb6ba90777f095fdc32800b26.
- Beta actualizada: 154202cc3079486d5fb31e8eedd8689a0f7738af.
- Pendiente: incorporar figuras originales de fusibles/relés de bomba, comportamiento de alimentación de bomba, identificación de relés/fusibles de ignición, BCM, bloqueo de arranque, Kill Switch/cableado detallado, señal de ahogador/CDI y demás casos de Parte V. Mantener la tarea ABIERTA.
- No se ha realizado revisión visual en navegador móvil/escritorio, validación OEM ni prueba eléctrica/física.

- Precisión documental añadida en M7 §7.1, commit deb9586f01fcd6d92e47421d19a8920fe77f5b5b: se conserva y señala explícitamente la discrepancia interna de la fuente L200 entre los párrafos 268 (30–86) y 288 (85–30); queda pendiente cotejo de figura original/diagrama exacto, sin resolver por inferencia.

- Registro de tareas actualizado tras el hallazgo de discrepancia L200: commit d7f847bfca45e5ceb4b459b94663cc9d3aa4beb8. La tarea MAN-M7-IMG-SOURCE-001 continúa ABIERTA.


## MAN-CP-M7-CONTENT-PRESERVATION-2026-12-06 — norma de conservación y fusilera Ford

- Rama: redesign/manual-ux-2026-11-30. La rama main permanece protegida y sin cambios.
- Norma añadida a documentos/gestion/NORMAS_DESARROLLO.md: conservar contenido e imágenes de los documentos originales; solo retirar duplicados u obsoletos demostrados y documentados. Las dudas no autorizan eliminación.
- La trazabilidad de Word/PDF se mantiene solo en registros internos; el manual publicado no debe mencionar los archivos, párrafos o IDs de imágenes.
- Commits: norma 175728d231be61fa900d491cf4e79ac91baf8a20; limpieza editorial M7 e9edc15d97308e242cffb33de306f075a2f076f7; tareas 370c5904334abaa5975d5927665bd1342448cf2f; Beta 6a4afc2c64b1ff2d87521b44f594d1df69cc22ee; changelog 38131f9bb2a9910f9cecc88c24a8fa18b91f59de; auditoría 66b31301f2dc5b1b8c0580dedc2a92a5c4025d2c; plan 3576739f5bafa1134602607dec8257581c47ae34.
- Ford Territory 2025: image17.png inspeccionada y reconocida como fotografía física de la fusilera, con relés/fusibles visibles y señalamiento original. El binario no está incorporado todavía en assets/images; no se añadió una referencia HTML rota. Pendiente transferir el original y publicarlo junto a las referencias RY02/F29.
- M7 quedó sin referencias textuales a Word, PDF, Parte V, "documento fuente" o "material fuente". La trazabilidad está en este checkpoint y auditoría.
- Próxima tarea inmediata: incorporar el archivo binario original de la fotografía Ford Territory y revisar la imagen que el usuario reporta como negra; luego seguir con figuras faltantes de bomba, ignición, BCM, START, Kill Switch y CDI/ahogador.
- No se declara terminada la migración visual ni ejecutada la revisión Beta móvil/escritorio.


## MAN-CP-M7-IMG-SOURCE-001 — avance continuo 2026-12-06

- Corrección RY02 Ford Territory: commit M7 81bd001f78ca0f5f385e222f65ade622dadff149. El bloque negro estaba en el margen de la tabla; se recorta visualmente sin sobrescribir el recurso. La fotografía física de la fusilera está correcta en el original (755×947, RGB) pero su binario aún no se incorpora a assets/images.
- Migración textual relé/fusible y bobina de ignición: commit a02eb23003842d727f6e6449a3dbd9f52eacd083.
- Migración textual Push Start (señal única/doble/positiva, ejemplo ZNA Rich 6/7, medidas de seguridad): commit bc547996e8fe1c590a81376b2eb082b6dd70398a.
- Precisión de colores de salida GPS por modelo: commit c5d65b40104db3b89eed6788b51f9a0bd343265a (GV310LAU azul, GV58LAU verde; verificar siempre el esquema del equipo).
- Auditoría actualizada: c8f71f57f82027db1cc3f2c4989e1f37bddb2c27.
- Plan actualizado: a220eb625c9e06fe9d870e595872c09bab1ca63e.
- Registro de tareas actualizado: ce3bb331b0bd2a4b466c9ca22dd4c57ef3079693.
- Beta actualizada: 5a7dff6dbd0423feb44730269a15defa0047b7f9.
- Changelog actualizado: ecde51b67db77adfb0f4e69814fc4d9dcd50a085.
- Norma de conservación aplicada: image5/image6 con marcas de agua no se excluyen por esa sola condición; deben conservarse y cualquier consideración de atribución/licencia se registra sin eliminar el recurso.
- Pendientes prioritarios: integrar binario de fotografía física Ford; migrar figuras de Push Start, bomba, alimentación temporizada, ignición, BCM, START, motocicletas, Kill Switch y CDI/ahogador. Las referencias existentes no sustituyen las figuras originales faltantes.
- M7 no debe contener referencias editoriales a Word/PDF, nombres de archivos, números de párrafo ni IDs internos. Mantener trazabilidad solo en gestión.
- No se declara prueba visual en navegador, validación OEM ni prueba física.


## MAN-CP-M7-IMG-SOURCE-001 — continuidad textual BCM/START (2026-12-06)

- M7 commit 0920620fbb737309e5b3d7472d7eaeed2d85d398: se completó la explicación de señales gestionadas por BCM y se restituyeron las dos configuraciones de relé para bloqueo de arranque descritas en el contenido didáctico (START con 85/86 independientes y positivo de switch con puente 30–85 y 87a), siempre condicionadas al diagrama exacto del vehículo y del relé.
- Auditoría actualizada c22024b1eb7051f03e1d9307aea95dc783b03203.
- Plan actualizado 1c4512b5527d004f71aaa9b281ba4e3e455bcabd.
- Tareas actualizadas cad0de90b825111c512e505fb710098170fb21ed.
- Beta actualizada a6773b6ed6c0b3d6f7fbc5bb09af517d20ddbc52.
- Changelog actualizado d9e1323d96549cbd0c81fff0a76f8e30506e83cd.
- Pendiente: incorporar imágenes originales de BCM y bloqueo de arranque; la migración textual no cierra la tarea.

- Ajuste fino final de recorte RY02: commit a2cd12dbb0779a6e2259970d4d791fcf08766284. Se corrigió el desplazamiento porcentual CSS; la vista previa estática basada en la imagen original muestra la tabla sin el margen negro. No equivale a validación en navegador real.


## MAN-CP-M7-IMG-SOURCE-001 — migración textual motocicletas (2026-12-06)

- M7 commit 5d6251761d10c71cf7b7d1038e47cd1e28309932: se amplió Kill Switch (identificación de entrada/salida, recorrido hacia CDI/ECU, calibre y ruta del conductor), señal de ahogador/CDI, relé de interfaz y condiciones de comprobación segura.
- Auditoría actualizada ccdfad94f788f59ae55648cf3859f47d14ad1296.
- Plan actualizado 2d8301930f51ca6a10c0caa5af2cfa0f9eda7284.
- Tareas actualizadas bbb83b46dfb59950f745d5007ff7a3dd32dbc785.
- Beta actualizada f8392eea998e7048a6e01090adcfbbb3a2decd83.
- Changelog actualizado bffa6aa8e78e258479e8d49e039aefc99e33c1c3.
- Pendiente migración de figuras originales de mando, cableado, CDI/ahogador y recorrido del arnés; la imagen de relé de interfaz existente es complementaria.


## MAN-CP-M7-IMG-LAYOUT-002 — norma de fidelidad visual (2026-12-06)
- Norma registrada en `documentos/gestion/Normas_repositorio.md`, commit 9db981ea267e2ff06c6e9b98b0c665c1bfea325c.
- Las imágenes deben conservar dimensiones de referencia, proporciones, orientación, alineación, orden y posición relativa al texto/figuras de Word/PDF. No agrupar figuras separadas en carruseles, galerías o filas con scroll horizontal.
- En móvil, reducir proporcionalmente y respetar el flujo original; evitar recortes, deformaciones y desbordamiento horizontal.
- Tarea MAN-M7-IMG-LAYOUT-002 abierta: auditar las imágenes ya migradas y corregir su composición. No se afirma que la inspección visual de módulos esté completada.
- Rama de trabajo: `redesign/manual-ux-2026-11-30`; `main` permanece sin modificar.


## MAN-CP-M7-SOURCE-CONTINUITY — continuación de cotejo (2026-12-06)
- M7 commit 9017762629b967b446b6b2fbd0515fbd2fe8e857: se corrigió el orden de las figuras del caso Mitsubishi L200 GL 2025 para conservar la secuencia original: diagrama y después fotografía del montaje. Se conservaron ambas imágenes.
- M7 commit 4860b9bd4ff00c0a2879ed1758abaaabb4299eaa: se corrigió el rango orientativo de apagado por bomba a 30 segundos–3 minutos, coincidente con el contenido original.
- Sin eliminaciones de contenido ni recursos. Pendiente: completar incorporación binaria y maquetación individual de figuras de bomba, ignición, BCM, START y motocicletas, respetando dimensiones relativas, alineación y ubicación de origen; verificar móvil/escritorio sin scroll horizontal.
- Rama: `redesign/manual-ux-2026-11-30`; `main` no se modifica.


## MAN-CP-M7-FUEL-PUMP-TIMING — continuidad de migración (2026-12-06)
- M7 commits 34c629e73c75561661fac1fb78c03593b14808d3 y fc5790ee919747ebd1d3c559790f0b9edf1bc3e0: se recuperaron por separado los rangos originales 30 s–3 min (descripción del corte por relé) y 30 s–4 min (consideraciones generales), y se añadió la espera de 2–3 min y la comprobación tras bloquear/desbloquear para la alimentación temporizada.
- Verificación estática: estructura HTML balanceada (div 35/35, p 80/80, figure 7/7, ol 10/10, ul 11/11, li 84/84, h2 6/6, h3 12/12, h4 19/19, h5 1/1); sin lista vacía. No equivale a inspección visual en navegador.
- Pendiente: migración de figuras originales restantes y revisión de dimensiones/alineación/orden en escritorio y móvil, sin scroll horizontal. Rama `redesign/manual-ux-2026-11-30`; `main` sin cambios.


## MAN-CP-M7-FUEL-PUMP-BEHAVIOR — continuación de migración (2026-12-06)
- M7 commit bea0178c6391ea071c2e14595aeaa4cdce5647dd: se ampliaron los comportamientos originales de bomba tradicional y alimentación tipo ignición, incluyendo el ciclo de IGN, la no reactivación hasta arrancar, la caída leve durante arranque y la ausencia de voltaje en IGN sin arranque.
- Se recuperó el paso de simular cierre del pestillo cuando se trabaja con puerta abierta, con precaución de no forzarlo y restablecerlo antes de cerrar.
- Verificación estructural focalizada: div 35/35, p 80/80, figure 7/7, ol 10/10, ul 11/11, li 84/84. Inspección visual responsive pendiente.


## MAN-CP-M7-BCM-EXAMPLES — continuidad de migración (2026-12-06)
- M7 commit 1deb23a7c035fe126ab6c733a18c847c4c85ec2f: se recuperaron los ejemplos nominales Toyota Tacoma y Buick Envision (BCM), y Ford Territory híbrido (terminal negativo de bobina del relé de ignición), condicionados a identificación de variante y diagrama exacto.
- Pendiente: incorporar las dos figuras originales de BCM y las demás figuras fuente que faltan. No se han creado referencias a archivos binarios inexistentes.


## MAN-CP-M7-BCM-EXAMPLES — checkpoint documental de continuidad (2026-12-06)
- HEAD verificado antes del registro: `d62d3e91ff8555b6a5ef2f4403fd60b0619022b6`; rama `redesign/manual-ux-2026-11-30`; la rama protegida `main` no se modifica.
- M7 commit productivo `1deb23a7c035fe126ab6c733a18c847c4c85ec2f`: se recuperaron los ejemplos nominales Toyota Tacoma y Buick Envision (BCM), y Ford Territory híbrido (terminal negativo de bobina del relé de ignición), condicionados a identificación de variante y diagrama exacto.
- Se actualizan tareas, Beta, changelog y plan para mantener trazabilidad del avance.
- Tarea principal abierta: `MAN-M7-IMG-SOURCE-001`; continuar con recuperación e integración de figuras originales pendientes.
- Tarea visual transversal abierta: `MAN-M7-IMG-LAYOUT-002`; comparar cada imagen con su disposición fuente, conservar dimensiones relativas, proporciones, orientación, alineación, orden y ubicación contextual; no agrupar figuras independientes ni producir scroll horizontal.
- Pendientes: binario de fotografía física Ford Territory; figuras fuente de bomba/ignición/Push Start/BCM/START/motocicletas/CDI; revisión visual móvil/escritorio. No se declara prueba OEM, física ni Beta real.
- Próximo paso: localizar y recuperar el siguiente conjunto pequeño de figuras fuente, cotejar sus recursos existentes por contenido/hash y migrarlas individualmente al apartado correcto de M7.


## MAN-CP-M7-IMG-LAYOUT-002 — corrección estática RY02 (2026-12-06)
- HEAD previo: `44d131584d4e57f72f673ae8add28570c98b9093`; rama `redesign/manual-ux-2026-11-30`; `main` protegida sin cambios.
- Respaldo exacto de `modulos/modulo7.html`: blob `e93a153508d801d67eafd0d5a0418a404bf59aef`.
- Se eliminó el recorte de presentación de la figura RY02 (ampliación 132%, margen negativo y `overflow:hidden`). El HTML vuelve a mostrar el recurso completo y proporcional dentro de una figura independiente.
- Se actualizaron auditoría, plan, tareas, Beta y changelog en este mismo commit.
- Pendiente: inspección visual en navegador móvil/escritorio; incorporación del binario original de la fotografía física Ford Territory; migración de las demás figuras fuente de M7.
- Próximo: continuar la recuperación/cotejo de las figuras fuente faltantes y revisar cada composición sin agrupar imágenes independientes ni producir desplazamiento horizontal.


## MAN-CP-MIGRACION-INTEGRAL-PDF-DOCX-001 — nueva secuencia obligatoria (2026-12-06)
- HEAD antes del registro: `1d6c2805c609986fbe6af338eb8723beb97dcfeb`; rama `redesign/manual-ux-2026-11-30`; `main` no se modifica.
- El responsable establece que primero debe completarse la migración de contenido de todos los PDF y Word del repositorio. Solo después de verificar la integridad total se iniciará el modo auditor/editor para comparar contenido, imágenes y aspecto del manual frente a los originales.
- Inventario: 14 fuentes PDF/DOCX en `documentos/fuentes/`: siete DOCX de partes I–VII, PDF consolidado, dos PDF históricos, GPS Tracker ST DOCX/PDF y Dashcam JC371 DOCX/PDF. Hashes y tamaños registrados en `Auditoria_MAN-MIGRACION-INTEGRAL-PDF-DOCX-001.md`.
- Estado: MAN-MIGRACION-INTEGRAL-PDF-DOCX-001 ABIERTA y prioritaria. Las tareas visuales globales se posponen; inspecciones puntuales de recursos durante integración siguen permitidas.
- El último artefacto conocido de extracción (run 46871152142, HEAD 7d65df3026b7e5e9a103c1510f003fd8fae4a54d) no corresponde al HEAD actual y no sirve para certificar la extracción actual.
- Próximo: generar extracción ligera verificable desde el HEAD actual; crear matriz fuente→M1–M12 por bloques y medios; continuar la integración de omisiones confirmadas. No marcar contenido como omitido/obsoleto por similitud automática ni descartar fuentes históricas sin comparar.


## MAN-CP-M7-IMG-SOURCE-001 — preparación de integración image17 (2026-12-06)
- Fuente image17 de Parte V verificada en el manifiesto: SHA-256 `f1c89c5d4dc981ccd2d375139a0dacc01bce748d80de321da736fad4d3ecd131`, 1,105,773 bytes, 755×947 RGB, párrafo 151.
- El integrador no procesaba image17 y su inserción HTML dependía de la ausencia de image15. Se corrigió para incluir el recurso e insertarlo de forma independiente e idempotente después de F29.
- M7 incorpora la figura en el punto de lectura adecuado; la ejecución del workflow y publicación binaria se confirmarán en el siguiente checkpoint.
- Este lote continúa la migración de contenido visual. No inicia la auditoría editorial/visual global solicitada para después de la migración integral.



## MAN-MEDIA-FUEL-IGNITION-001 — integración de figuras originales
- Medios extraídos de Manual Borrador_parte V.docx y publicados como WebP en assets/images: ford-territory-2025-rele-encendido-ry02.webp, ford-territory-2025-fusible-encendido-f29.webp y honda-africa-twin-2022-fusible-bomba-combustible.webp.
- M7 incorpora las tres figuras en contexto, con texto alternativo, pies, carga diferida y proporción conservada mediante CSS responsive.
- image17 continúa excluida; revisión visual Beta móvil/escritorio pendiente.
- Integración reproducible desde el flujo de extracción; no se publican asignaciones universales.


## MAN-CP-M7-IMG-SOURCE-001 — corrección de publicación image17 (2026-12-06)
- Último commit antes de la corrección: `1f4908478f83e583f05ab0af2f4e3eb6e005470d`.
- El workflow `47668179742` terminó sus pasos de extracción y el integrador M7, pero la comprobación del árbol mostró que el nuevo WebP image17 no quedó versionado: faltaba en la lista explícita de `git add`.
- Se corrige el workflow para incluir el asset. La figura HTML ya está preparada, pero su migración solo se marcará completa cuando el binario aparezca en Git y la ruta quede verificada.
- La migración integral PDF/DOCX continúa como prioridad; la auditoría visual global sigue aplazada.


## MAN-CP-M7-IMG-SOURCE-001 — medios selectivos Parte V
- Se añadió al workflow un artefacto selectivo de los medios originales de Parte V para inspección y migración, evitando descargar el ZIP completo de extracción.
- El siguiente run debe confirmar el número de archivos y tamaño del artefacto; después se revisarán los recursos por hash y contexto y se integrarán en M7.


## MAN-CP-M12-PUBLISH-REBASE — continuidad (2026-12-06)
- Workflow `47668423722`: extracción DOCX/PDF y mapa de medios PASS; el integrador M12 generó un commit local, pero el push fue rechazado por avance concurrente de la rama.
- Se corrigió el integrador para ejecutar pull --rebase antes de publicar y reintentar hasta tres veces. Respaldo previo: blob `1c1da3d559de30c356b7c03c417547aca9ce50ce`.
- Próximo: confirmar ejecución satisfactoria y commit M12; después cotejar diferencias PDF vs DOCX y seguir con las fuentes restantes.
- La auditoría/editoría visual global continúa pospuesta hasta finalizar la migración integral.



## MAN-MEDIA-FUEL-IGNITION-001 — integración de figuras originales
- Medios extraídos de Manual Borrador_parte V.docx y publicados como WebP en assets/images: ford-territory-2025-rele-encendido-ry02.webp, ford-territory-2025-fusible-encendido-f29.webp y honda-africa-twin-2022-fusible-bomba-combustible.webp.
- M7 incorpora las tres figuras en contexto, con texto alternativo, pies, carga diferida y proporción conservada mediante CSS responsive.
- image17 continúa excluida; revisión visual Beta móvil/escritorio pendiente.
- Integración reproducible desde el flujo de extracción; no se publican asignaciones universales.


## MAN-CP-M7-IMG-SOURCE-001 — lote de figuras Parte V preparado (2026-12-06)
- HEAD antes de este lote: `b72f533777bfea53377acdd64f5337813b9649a0`; rama `redesign/manual-ux-2026-11-30`; `main` permanece intacta.
- Se preparó en `modulos/modulo7.html` la integración contextual de 26 medios originales adicionales (image1–13, image18–30). Se añadieron al integrador las comprobaciones de hash y copia exacta de los binarios desde el DOCX extraído.
- Workflow actualizado para incluir los 26 assets en el commit automático.
- Los otros cinco medios (image14, image15, image16, image17 e image31) ya tienen recursos publicados o verificados. La meta de este lote es 31/31 medios fuente Parte V.
- Se preservan las apariciones repetidas de image4, image13 e image24, la composición original de image13 y los cuatro QR con enlaces decodificados.
- Se añade texto del ejemplo Ford Territory híbrido sobre acceso a la fusilera y conductor negativo de la bobina IG1, condicionado a la variante exacta.
- Próximo: esperar el workflow, confirmar 26 binarios en Git y verificar referencias. No comenzar la auditoría visual global hasta completar la migración de todas las fuentes.



## MAN-MEDIA-FUEL-IGNITION-001 — integración de figuras originales
- Medios extraídos de Manual Borrador_parte V.docx y publicados como WebP en assets/images: ford-territory-2025-rele-encendido-ry02.webp, ford-territory-2025-fusible-encendido-f29.webp y honda-africa-twin-2022-fusible-bomba-combustible.webp.
- M7 incorpora las tres figuras en contexto, con texto alternativo, pies, carga diferida y proporción conservada mediante CSS responsive.
- image17 continúa excluida; revisión visual Beta móvil/escritorio pendiente.
- Integración reproducible desde el flujo de extracción; no se publican asignaciones universales.


## MAN-CP-M7-IMG-SOURCE-001 — medios Parte V completados (2026-12-06)
- Commit de medios M7: `9c933f6bbe47d19066338f135c2effcc0760c3a4`; 26 assets originales nuevos publicados.
- Cobertura de medios Parte V: 31/31 presentes (image14, image15, image16, image17 e image31 ya existían; image1–13 e image18–30 añadidas). SHA-256 de los 26 nuevos recursos verificados contra el manifiesto de extracción.
- HTML M7: 48 referencias, 44 nombres únicos, cero referencias requeridas faltantes; image4, image13 e image24 conservan dos apariciones; los cuatro QR se conservan con enlaces.
- Workflow HTML5 conformance `47669742505` SUCCESS y extracción `47669742439` SUCCESS.
- La migración visual de Parte V queda completada; no se declara paridad textual total ni auditoría visual final. La migración integral de las 14 fuentes sigue abierta.
- Próximo: corregir extracción/paridad para incluir las siete partes Word, PDF consolidado, dos PDF históricos y manuales GPS/Dashcam; después resolver omisiones de texto y medios en otras fuentes.


## MAN-CP-MIGRACION-EXTRACT-ALL-001 — cobertura integral (2026-12-06)
- Se identificó que el comparador omitía el texto de Partes II–VI por marcadores `[PARRAFO N]` y que los extractores no recorrían `documentos/fuentes/historico/`.
- Se prepararon correcciones en cuatro scripts para recorrer todas las subcarpetas, extraer PDFs históricos, mapear imágenes y generar paridad PDF/Word→HTML con marcadores eliminados.
- Próximo: workflow actualizado; confirmar que el nuevo artefacto contiene 14 archivos fuente y que el informe incluye las siete partes Word, PDF consolidado, históricos y manuales GPS/Dashcam. Revisar OCR y medios antes de cualquier cierre.
- La auditoría/editoría global sigue aplazada hasta finalizar la migración y la verificación de integridad.


## MAN-CP-BATTERY-CONSISTENCY-M3-M5-001 — checkpoint (2026-12-06)
- M3 y M5 actualizados para expresar que el manual no recomienda desconectar la batería de forma general durante la instalación ni como alternativa para facilitar identificación. Solo se contempla aislamiento cuando lo exija el procedimiento OEM específico.
- Se conservaron los avisos de SRS/airbag y CAN/LIN y la instrucción de no conducir vehículos Honda para apagar testigos.
- Respaldos exactos previos: M3 `31a1530b2c68670fc5b420b7687b8fa7fd1432db`; M5 `d8e01bf6fb5d5a3eb582b9a4c6216fb832903d71`.
- Próximo: verificar diffs y consistencia estática, cerrar las auditorías; luego continuar con los bloques fuente pendientes. No iniciar aún auditoría visual global.


## MAN-CP-M2-PART-I-COVERAGE-002-003 — cierre textual (2026-12-06)
- M2 contiene los criterios de obsolescencia de unidades por retiro de catálogo o tecnología de comunicación obsoleta (ejemplo 2G), y el flujo de reemplazo/reporte.
- M2 también exige cotejar el arnés GV300 con la infografía lateral de la unidad exacta antes de energizar y confirmar etiqueta/ficha técnica de variante/revisión.
- Auditorías MAN-CONTENT-PARITY-PART-II-002 y -003 cerradas como cobertura textual presente; sin cambios productivos.
- En el mismo lote, M3/M5 fueron armonizados con la recomendación de no desconectar la batería de forma general; commit `ed3d27dcab6921cc126cd74a8087bcddbaa28edd`.
- La auditoría visual global sigue pospuesta hasta terminar la migración integral.


## MAN-CP-M12-PDF-P15-001 — continuidad (2026-12-06)
- M12: se preparó la restitución de encabezados 01–06 y subsecciones 1.2, 4.1 Avisos y 4.7 Pruebas de funcionamiento.
- El PDF Dashcam página 15 contiene un medio único `p015_img002_xref146.png` (7,885 bytes; SHA-256 `544394cb2c45fbfdb46d2379b43570b352d65b6c41d0b1f277bd7ed0e2bb14aa`). Pendiente inspección; no se atribuye aún al PDF el bloque genérico de consideraciones finales del integrador.
- Se añadió artefacto selectivo para medios PDF únicos de ST/Dashcam.
- Próximo: confirmar workflow, inspeccionar los 14 medios únicos PDF de ambos manuales de dispositivo y migrar contenido faltante.
- La auditoría visual global permanece aplazada hasta cerrar todas las fuentes.


## MAN-CP-PDF-DEVICE-MEDIA-SELECTIVE-001 — checkpoint (2026-12-06)
- Workflow `47672550114`: extracción recursiva SUCCESS; inventario 752 filas, 330 medios PDF únicos, 261 medios DOCX, 156 duplicados reutilizados, cero errores.
- El paso selectivo de imágenes PDF únicas ST/Dashcam falló por delimitador TSV de dos caracteres; workflow corregido a `delimiter=chr(9)`. Próximo run debe publicar `device-pdf-unique-media`.
- M8 lote PDF pp.110–115 actualizado; M9 §9.5 ya cubre reactivación de p.109. M8 y M12 HTML pendientes de commit en este lote.
- El bloque genérico de consideraciones finales M12 no se considera transcripción verificada del PDF p.15; imagen única p015_img002_xref146.png pendiente de inspección.
- La auditoría visual global sigue aplazada hasta finalizar la migración de todas las fuentes.



## MAN-MEDIA-FUEL-IGNITION-001 — integración de figuras originales
- Medios extraídos de Manual Borrador_parte V.docx y publicados como WebP en assets/images: ford-territory-2025-rele-encendido-ry02.webp, ford-territory-2025-fusible-encendido-f29.webp y honda-africa-twin-2022-fusible-bomba-combustible.webp.
- M7 incorpora las tres figuras en contexto, con texto alternativo, pies, carga diferida y proporción conservada mediante CSS responsive.
- image17 continúa excluida; revisión visual Beta móvil/escritorio pendiente.
- Integración reproducible desde el flujo de extracción; no se publican asignaciones universales.


## MAN-CP-DEVICE-PDF-MEDIA-001 — checkpoint (2026-12-06)
- Inventario corregido de medios PDF únicos ST/Dashcam: 43 (38 Dashcam, 5 ST-907). El recuento anterior de 14 era incorrecto.
- M11: se prepara integración de fotografía interna ST-907 desde PDF p.1 image1, SHA-256 `a8101bdd233c87bfbb40dcd78e097a94d3822a21c8c8bc729d40f56fd1af7b61`; diagrama de arnés ya representado; formulario manuscrito no se duplica; logo y figura negra se excluyen como no técnicos.
- M12: 38 medios PDF únicos pendientes de cotejo con los 33 medios raster DOCX y las 29 referencias actuales del módulo.
- Se actualizó el integrador M12 para reinsertar los encabezados 01–06, 1.2, 4.1 Avisos y 4.7 Pruebas de funcionamiento en cada ejecución; pendiente publicar/verificar.
- Se añadió el artefacto `device-docx-media` para cotejo directo de los medios Word de ST/Dashcam.
- No iniciar auditoría visual global hasta cerrar migración de todas las fuentes.



## MAN-MEDIA-FUEL-IGNITION-001 — integración de figuras originales
- Medios extraídos de Manual Borrador_parte V.docx y publicados como WebP en assets/images: ford-territory-2025-rele-encendido-ry02.webp, ford-territory-2025-fusible-encendido-f29.webp y honda-africa-twin-2022-fusible-bomba-combustible.webp.
- M7 incorpora las tres figuras en contexto, con texto alternativo, pies, carga diferida y proporción conservada mediante CSS responsive.
- image17 continúa excluida; revisión visual Beta móvil/escritorio pendiente.
- Integración reproducible desde el flujo de extracción; no se publican asignaciones universales.


## MAN-CP-DEVICE-PDF-MEDIA-001 — cierre (2026-12-06)
- Inventario y artefactos confirmados en run `47674695819`: 43 medios PDF únicos (38 Dashcam, 5 ST-907), medios DOCX originales y trazabilidad de 14 fuentes publicados.
- M11: fotografía interna ST-907 añadida desde PDF p.1 image1 con SHA-256 verificado; diagrama de arnés, tabla de pines, registro R2 y prueba de ubicación ya están presentes. Commit `0472e663a16711a89f550e21023afbfdd470a45d`.
- M12: 28 recursos técnicos únicos del PDF Dashcam están representados en 28 assets WebP únicos (29 referencias); se excluyen dos logos y ocho recursos negros/transparentes sin contenido útil. El texto de Consideraciones finales PDF p.15 está migrado. Commit `e492fe9ab3497bdeefd7510997113395890f898f`.
- Dashcam DOCX 69 bloques / PDF 56; los dos candidatos 1.2 LED están cubiertos. ST DOCX 7 / PDF 8; sin omisiones candidatas pendientes.
- Run Pages build/deploy `47674857613` SUCCESS.
- Siguiente: continuar cotejo/migración de las siete partes Word, PDF consolidado y dos PDF históricos. No iniciar auditoría visual global hasta cerrar las 14 fuentes.


## MAN-CP-PDF-MEDIA-M4-M7-001 — checkpoint (2026-12-06)
- Siguiente lote de migración: PDF consolidado páginas 41–42, 67–68 y 72–73.
- Se añadió artefacto selectivo `main-pdf-m4-m7-media` para extraer únicamente los medios PDF únicos de esas páginas (14 recursos), evitando descargar `fuentes-extraidas` de 255 MB.
- Destinos candidatos: M4 (ubicación/ruta/tendido del arnés) y M7 (Ford Territory 2025, Yamaha WR155 y señal Shock/CDI).
- Pendiente ejecutar workflow, inspeccionar medios, comparar con Word y módulos actuales, e integrar solo diferencias útiles con contexto.
- La auditoría visual/editorial global sigue aplazada hasta cerrar las 14 fuentes.



## MAN-MEDIA-FUEL-IGNITION-001 — integración de figuras originales
- Medios extraídos de Manual Borrador_parte V.docx y publicados como WebP en assets/images: ford-territory-2025-rele-encendido-ry02.webp, ford-territory-2025-fusible-encendido-f29.webp y honda-africa-twin-2022-fusible-bomba-combustible.webp.
- M7 incorpora las tres figuras en contexto, con texto alternativo, pies, carga diferida y proporción conservada mediante CSS responsive.
- image17 continúa excluida; revisión visual Beta móvil/escritorio pendiente.
- Integración reproducible desde el flujo de extracción; no se publican asignaciones universales.


## MAN-CP-PDF-MEDIA-M4-M7-001 — checkpoint (2026-12-06)
- Run `47678069602` SUCCESS; 14 medios PDF únicos seleccionados de páginas 41–42 y 67–73.
- Cotejo preliminar: posibles omisiones M4 p.41 img003 (diagrama de ubicaciones) y M4 p.42 img001 (ruta de cableado). Ford Territory pp.67–68 y las fotos/diagramas de motocicleta pp.72–73 ya están representados visualmente; el rótulo Yamaha WR155 debe incorporarse como contexto al recurso existente.
- Cuatro imágenes negras requieren verificación contra render de página completa. Se añadió un artefacto de renders selectivos al workflow.
- Próximo: revisar los renders y completar la integración de las dos imágenes no representadas; luego avanzar a los medios históricos (37 únicos).



## MAN-MEDIA-FUEL-IGNITION-001 — integración de figuras originales
- Medios extraídos de Manual Borrador_parte V.docx y publicados como WebP en assets/images: ford-territory-2025-rele-encendido-ry02.webp, ford-territory-2025-fusible-encendido-f29.webp y honda-africa-twin-2022-fusible-bomba-combustible.webp.
- M7 incorpora las tres figuras en contexto, con texto alternativo, pies, carga diferida y proporción conservada mediante CSS responsive.
- image17 continúa excluida; revisión visual Beta móvil/escritorio pendiente.
- Integración reproducible desde el flujo de extracción; no se publican asignaciones universales.


## MAN-CP-M8-PDF115-EXTERNAL-DIAGNOSIS-001 — checkpoint (2026-12-06)
- PDF p.115 contiene detalles de diagnóstico externo no desarrollados en M8: batería descargada, terminales defectuosas, batería dañada y compresión/sincronización.
- M8 §8.3 actualizado con estos apartados; se conserva la recomendación de no desconectar batería y se deriva a taller/agencia cuando exceda el alcance GPS.
- Backup M8: 9253ec5865d662d2ad2ae57d55162f21aef7c125; nueva versión: 8e2760edec760546ff3ef772affdaad57bae9bb1.
- Próximo: validar HTML5/Pages y completar lote PDF M4/M7 con script reproducible; después revisar 37 medios históricos.



## MAN-MEDIA-FUEL-IGNITION-001 — integración de figuras originales
- Medios extraídos de Manual Borrador_parte V.docx y publicados como WebP en assets/images: ford-territory-2025-rele-encendido-ry02.webp, ford-territory-2025-fusible-encendido-f29.webp y honda-africa-twin-2022-fusible-bomba-combustible.webp.
- M7 incorpora las tres figuras en contexto, con texto alternativo, pies, carga diferida y proporción conservada mediante CSS responsive.
- image17 continúa excluida; revisión visual Beta móvil/escritorio pendiente.
- Integración reproducible desde el flujo de extracción; no se publican asignaciones universales.

## MAN-CP-PDF-MEDIA-M4-M7-001 — cierre (2026-12-06)
- M4 incorpora extensión del arnés, cuatro puntos de localización y dos imágenes originales de PDF.
- M7 incorpora los contextos Yamaha WR155 e Italika DM150; QR recuperado del render de p.72 y enlazado a https://youtu.be/IfSSr1jprfs?si=5DtpX2IAdShgsib6 (SHA-256 ca644a5e30dbea1508bb4d292ba5ab089e89266ad2318d4ed554086b46edc5ce).
- Los recursos duplicados se mantienen representados por assets existentes; los XObjects negros no visibles en página render se documentan.
- Migración de este lote completada; Beta visual pendiente.
- Siguiente: inspeccionar 37 medios únicos de los dos PDF históricos y continuar cotejo del PDF consolidado.


## MAN-CP-PDF-M4-M7-QR-CORRECTION-001 — corrección de QR
- El primer asset QR de Yamaha se generó desde el rectángulo de la fotografía; se detectó al inspeccionar el PNG. El script ahora recorta la región QR visible en el render completo de p.72 a 3x, con margen blanco.
- El destino decodificado sigue siendo https://youtu.be/IfSSr1jprfs?si=5DtpX2IAdShgsib6. Asset corregido pendiente del siguiente run.
- Se añadió workflow para publicar 37 medios históricos (11 + 26).
- QA base run 47680583399: navegación PASS; axe-core FAIL (4 violaciones); responsive FAIL (24 incidencias). Repetir después de corregir QR.



## MAN-MEDIA-FUEL-IGNITION-001 — integración de figuras originales
- Medios extraídos de Manual Borrador_parte V.docx y publicados como WebP en assets/images: ford-territory-2025-rele-encendido-ry02.webp, ford-territory-2025-fusible-encendido-f29.webp y honda-africa-twin-2022-fusible-bomba-combustible.webp.
- M7 incorpora las tres figuras en contexto, con texto alternativo, pies, carga diferida y proporción conservada mediante CSS responsive.
- image17 continúa excluida; revisión visual Beta móvil/escritorio pendiente.
- Integración reproducible desde el flujo de extracción; no se publican asignaciones universales.


## MAN-CP-PDF-M4-M7-QR-CORRECTION-001 — incidencia de ejecución
- Run 47681791751: el integrador recuperó el recorte QR, pero terminó con NameError en el log (pix.width/pix.height). El script se corrigió para usar qr.width/qr.height.
- El paso de medios históricos se omitió al detenerse el job; el próximo run debe completar la integración y publicar historical-pdf-media (37 recursos).



## MAN-MEDIA-FUEL-IGNITION-001 — integración de figuras originales
- Medios extraídos de Manual Borrador_parte V.docx y publicados como WebP en assets/images: ford-territory-2025-rele-encendido-ry02.webp, ford-territory-2025-fusible-encendido-f29.webp y honda-africa-twin-2022-fusible-bomba-combustible.webp.
- M7 incorpora las tres figuras en contexto, con texto alternativo, pies, carga diferida y proporción conservada mediante CSS responsive.
- image17 continúa excluida; revisión visual Beta móvil/escritorio pendiente.
- Integración reproducible desde el flujo de extracción; no se publican asignaciones universales.


## MAN-CP-HISTORICAL-PDF-MEDIA-001 — corrección de colisión
- El primer artefacto historical-pdf-media contenía 37 filas de índice pero 36 archivos por colisión entre p009_img002 de los dos PDF.
- Workflow corregido: prefijos exactos según documento y validación de 37 nombres/archivos únicos. Repetir publicación antes de inspeccionar.
- M7 incorpora rótulo de procedencia del manual de usuario Ford Territory 2025 en F29; queda por cotejar el orden PDF F29→RY02 frente a Word/M7 RY02→F29.



## MAN-MEDIA-FUEL-IGNITION-001 — integración de figuras originales
- Medios extraídos de Manual Borrador_parte V.docx y publicados como WebP en assets/images: ford-territory-2025-rele-encendido-ry02.webp, ford-territory-2025-fusible-encendido-f29.webp y honda-africa-twin-2022-fusible-bomba-combustible.webp.
- M7 incorpora las tres figuras en contexto, con texto alternativo, pies, carga diferida y proporción conservada mediante CSS responsive.
- image17 continúa excluida; revisión visual Beta móvil/escritorio pendiente.
- Integración reproducible desde el flujo de extracción; no se publican asignaciones universales.

## MAN-CP-PDF-FORD-CAPTION-001
- M7 conserva el rótulo fuente del manual de usuario Ford Territory 2025 en la figura F29.
- Diferencia pendiente de cotejo visual: el PDF ordena F29 antes de RY02; el Word/M7 ordena RY02 antes de F29. No reordenar hasta la etapa auditor/editor.


## MAN-CP-HISTORICAL-PDF-MEDIA-002 — comparación cruzada
- Los 37 medios PDF históricos ya se publican sin colisiones (11 + 26).
- Workflow ampliado para publicar 221 medios DOCX verificados, 10 no estándar (8 WDP y 2 WMF/EMF) y assets de imágenes referenciados por M1–M12.
- Próximo: cotejar los 37 PDF con los 221 Word y assets actuales; resolver formatos no estándar; integrar solo recursos únicos vigentes y documentar duplicados/obsoletos.



## MAN-MEDIA-FUEL-IGNITION-001 — integración de figuras originales
- Medios extraídos de Manual Borrador_parte V.docx y publicados como WebP en assets/images: ford-territory-2025-rele-encendido-ry02.webp, ford-territory-2025-fusible-encendido-f29.webp y honda-africa-twin-2022-fusible-bomba-combustible.webp.
- M7 incorpora las tres figuras en contexto, con texto alternativo, pies, carga diferida y proporción conservada mediante CSS responsive.
- image17 continúa excluida; revisión visual Beta móvil/escritorio pendiente.
- Integración reproducible desde el flujo de extracción; no se publican asignaciones universales.


## MAN-CP-PDF-MEDIA-M4-M7-002 — checkpoint (2026-12-06)
- Rama: `redesign/manual-ux-2026-11-30`; HEAD comprobado antes del commit documental: `c3c32fa9f1fc16d295655427adaa11130fab5450`. Base protegida `main` sin modificar.
- Run extracción selectiva `47678069602` SUCCESS; artefacto `main-pdf-m4-m7-media` con 14 recursos revisado.
- M4: imágenes de puntos de conexión p.41 y recorrido de cableado p.42 ya están integradas. M7: figuras de advertencia, Ford Territory, Yamaha WR155 e Italika DM150 ya tienen equivalentes; QR Yamaha decodificado y coincide con el enlace.
- Pendientes de migración: cotejar p.73 img003 (diagrama de relé con leyenda «No es necesario cortar ningún cable») contra las figuras actuales e integrarlo si es exclusivo; revisar cuatro recursos oscuros en renders de página completa.
- Diferencia registrada para auditoría/editoría: PDF ordena F29→RY02; Word/M7 RY02→F29. No reordenar aún.
- Pages build/deploy run `47683786933` SUCCESS.
- Siguiente: resolver el diagrama p.73 y los recursos oscuros; después continuar inspección de los 37 medios de los PDF históricos. No iniciar aún la auditoría visual/editorial global.


## MAN-CP-HISTORICAL-PDF-MIGRATION-002 — checkpoint (2026-12-06)
- Artefacto histórico corregido del run `47682674969` descargado e inspeccionado: 37 medios PDF únicos, sin colisión de nombres.
- Hoja de contacto revisada y mapeo preliminar de temas a M2–M7 registrado en la auditoría histórica.
- No se declara que los 37 recursos estén duplicados ni migrados: falta cotejo individual contra 221 medios DOCX y assets HTML actuales.
- Pendientes: resolver 8 WDP y 2 WMF/EMF; integrar recursos exclusivos vigentes; justificar exclusiones/supersesiones; mantener la auditoría/editoría global aplazada hasta terminar la migración.
- Siguiente: obtener el artefacto de comparación cruzada de medios DOCX verificados y sus índices; completar matriz por SHA/contenido visual.


## MAN-CP-HISTORICAL-PDF-CROSSCHECK-002 — checkpoint (2026-12-06)
- Estado rama antes de este commit: `4cbbc7b9935e7416af62a92d70181fefb5032f31`.
- Se confirmó que el workflow incluye pasos de publicación de 221 DOCX verificados, 10 medios no estándar y todos los assets referenciados por M1–M12; esos pasos no existían en la versión ejecutada por el run histórico previo.
- Se agregó comentario identificador sin efecto funcional para disparar la extracción actualizada por push.
- Siguiente: revisar run nuevo y recuperar solo los tres artefactos selectivos; comparar por hash/dimensiones y visualmente contra los 37 recursos históricos.



## MAN-MEDIA-FUEL-IGNITION-001 — integración de figuras originales
- Medios extraídos de Manual Borrador_parte V.docx y publicados como WebP en assets/images: ford-territory-2025-rele-encendido-ry02.webp, ford-territory-2025-fusible-encendido-f29.webp y honda-africa-twin-2022-fusible-bomba-combustible.webp.
- M7 incorpora las tres figuras en contexto, con texto alternativo, pies, carga diferida y proporción conservada mediante CSS responsive.
- image17 continúa excluida; revisión visual Beta móvil/escritorio pendiente.
- Integración reproducible desde el flujo de extracción; no se publican asignaciones universales.


## MAN-CP-PDF-MEDIA-M4-M7-003 — checkpoint (2026-12-06)
- Hallazgo auditado: PDF p.73 img003 (PNG 69,768 bytes, SHA-256 `136db1811ae1fa26c4f9bd5e94303a331ed1355e7d4910b91987d35d02687681`) contiene diagrama de relé con leyenda «No es necesario cortar ningún cable».
- M7 tiene diagramas cercanos, pero no se ha demostrado equivalencia completa. Se considera posible omisión de imagen.
- Próximo: integrar el recurso original en M7, validar hash/tamaño, agregar pie contextual y modificar integrador para reproducibilidad/idempotencia.
- Respaldos: M7 blob `f21d46006616373981628e0140f3aac1afb3920b`; script blob `e0abe3e7547fecc81a503fb51b3a7924c0fce490`.


## MAN-CP-EXTRACTION-URL-DECODE-001 — checkpoint (2026-12-06)
- Run `47685114685`: los artefactos `historical-pdf-media` (37), `docx-media-verified` (221) y `docx-media-nonstandard` (10) se publicaron correctamente; el job terminó FAILURE al preparar `manual-assets-current` porque un `src` con espacio estaba codificado como `%20`.
- Respaldo workflow: blob `40d84ea73c404aa5650f172b167e164a76374e6a`.
- Corrección: usar `urllib.parse.unquote` para decodificar el atributo `src` antes de obtener el nombre del archivo. Repetir el workflow y confirmar los tres artefactos.



## MAN-MEDIA-FUEL-IGNITION-001 — integración de figuras originales
- Medios extraídos de Manual Borrador_parte V.docx y publicados como WebP en assets/images: ford-territory-2025-rele-encendido-ry02.webp, ford-territory-2025-fusible-encendido-f29.webp y honda-africa-twin-2022-fusible-bomba-combustible.webp.
- M7 incorpora las tres figuras en contexto, con texto alternativo, pies, carga diferida y proporción conservada mediante CSS responsive.
- image17 continúa excluida; revisión visual Beta móvil/escritorio pendiente.
- Integración reproducible desde el flujo de extracción; no se publican asignaciones universales.


## MAN-CP-HISTORICAL-UNIQUE-IMAGE-001 — checkpoint (2026-12-06)
- Cruce SHA-256 de 37 medios PDF históricos: 36 coinciden exactamente con assets web actuales; uno no coincide: histórico II p.25 img001 (foto del conjunto del interruptor de encendido y conectores).
- La foto p.25 se integrará en M7 junto al bloque 12V+/ACC/IGN/START, con pie que limita su uso a referencia visual y exige confirmar funciones con diagrama/método no invasivo.
- También se integrará en M7 el diagrama PDF consolidado p.73 img003 con leyenda «No es necesario cortar ningún cable», manteniendo alcance específico.
- Respaldos M7/script: `f21d46006616373981628e0140f3aac1afb3920b` / `e0abe3e7547fecc81a503fb51b3a7924c0fce490`.
- Pendiente: actualizar integrador idempotente, integrar ambos recursos originales y ejecutar workflow/QA. 10 medios DOCX no estándar siguen abiertos.


## MAN-CP-PDF-MEDIA-M4-M7-004 — inicio implementación (2026-12-06)
- Respaldo script: `e0abe3e7547fecc81a503fb51b3a7924c0fce490`; respaldo M7: `f21d46006616373981628e0140f3aac1afb3920b`.
- Se actualiza el integrador para incorporar dos recursos PDF no representados: foto del conector del interruptor (histórico II p.25) y diagrama de relé p.73.
- Validación estricta de tamaño/SHA; inserción idempotente; pies limitan interpretación técnica y preservan leyendas fuente.
- Siguiente: ejecutar workflow de extracción/integración, revisar los cambios automáticos, confirmar referencias y pruebas de despliegue.



## MAN-MEDIA-FUEL-IGNITION-001 — integración de figuras originales
- Medios extraídos de Manual Borrador_parte V.docx y publicados como WebP en assets/images: ford-territory-2025-rele-encendido-ry02.webp, ford-territory-2025-fusible-encendido-f29.webp y honda-africa-twin-2022-fusible-bomba-combustible.webp.
- M7 incorpora las tres figuras en contexto, con texto alternativo, pies, carga diferida y proporción conservada mediante CSS responsive.
- image17 continúa excluida; revisión visual Beta móvil/escritorio pendiente.
- Integración reproducible desde el flujo de extracción; no se publican asignaciones universales.


## MAN-CP-PDF-MEDIA-M4-M7-004B — checkpoint (2026-12-06)
- Run `47685986095`: el integrador terminó y generó los PNG, pero el paso de Git falló al ejecutar `git pull --rebase` porque los dos assets nuevos no estaban incluidos en `git add`.
- Respaldo del workflow antes de corrección: SHA blob `94a34b08d7d53ac0f53ef48fb49ee9f12d3e61c8`.
- Corrección: validar que M7 referencia ambos recursos y que los archivos existen; agregar explícitamente `m7_interruptor_ignicion_conectores.png` y `m7_moto_rele_sin_corte.png` al staging.
- Siguiente: repetir workflow; confirmar commit de módulo+assets y build Pages.



## MAN-MEDIA-FUEL-IGNITION-001 — integración de figuras originales
- Medios extraídos de Manual Borrador_parte V.docx y publicados como WebP en assets/images: ford-territory-2025-rele-encendido-ry02.webp, ford-territory-2025-fusible-encendido-f29.webp y honda-africa-twin-2022-fusible-bomba-combustible.webp.
- M7 incorpora las tres figuras en contexto, con texto alternativo, pies, carga diferida y proporción conservada mediante CSS responsive.
- image17 continúa excluida; revisión visual Beta móvil/escritorio pendiente.
- Integración reproducible desde el flujo de extracción; no se publican asignaciones universales.


## MAN-CP-PDF-MEDIA-M4-M7-004C — checkpoint (2026-12-06)
- Run `47686519302`: el script generó los dos PNG y el commit local los incluyó correctamente (8 archivos), pero `git pull --rebase` falló porque la extracción deja archivos no rastreados en `extraccion/`.
- Corrección: retirar pull/rebase y hacer push directo fast-forward. El workflow ya serializa extracciones; un push no fast-forward se rechazará sin forzar ni sobrescribir.
- Siguiente: ejecutar workflow, verificar commit remoto y build Pages.



## MAN-MEDIA-FUEL-IGNITION-001 — integración de figuras originales
- Medios extraídos de Manual Borrador_parte V.docx y publicados como WebP en assets/images: ford-territory-2025-rele-encendido-ry02.webp, ford-territory-2025-fusible-encendido-f29.webp y honda-africa-twin-2022-fusible-bomba-combustible.webp.
- M7 incorpora las tres figuras en contexto, con texto alternativo, pies, carga diferida y proporción conservada mediante CSS responsive.
- image17 continúa excluida; revisión visual Beta móvil/escritorio pendiente.
- Integración reproducible desde el flujo de extracción; no se publican asignaciones universales.


## MAN-CP-PDF-MEDIA-M4-M7-004D — checkpoint (2026-12-06)
- Se identificaron dos llamadas `git pull --rebase` en pasos de integración distintos. Ambas se retiraron para que los archivos temporales de `extraccion/` no bloqueen la publicación.
- Se mantiene push directo fast-forward, sin force; un cambio concurrente no fast-forward será rechazado.
- Próximo: repetir workflow y verificar commit remoto con M7 y los dos PNG.



## MAN-MEDIA-FUEL-IGNITION-001 — integración de figuras originales
- Medios extraídos de Manual Borrador_parte V.docx y publicados como WebP en assets/images: ford-territory-2025-rele-encendido-ry02.webp, ford-territory-2025-fusible-encendido-f29.webp y honda-africa-twin-2022-fusible-bomba-combustible.webp.
- M7 incorpora las tres figuras en contexto, con texto alternativo, pies, carga diferida y proporción conservada mediante CSS responsive.
- image17 continúa excluida; revisión visual Beta móvil/escritorio pendiente.
- Integración reproducible desde el flujo de extracción; no se publican asignaciones universales.

## MAN-CP-PDF-MEDIA-M7-UNIQUE-002 — integración (2026-12-06)
- M7 integra dos recursos fuente antes no referenciados: histórico II p.25 img001 (foto del conector del interruptor) y PDF consolidado p.73 img003 (diagrama de relé con leyenda «No es necesario cortar ningún cable»).
- Assets: m7_interruptor_ignicion_conectores.png (577,445 bytes, SHA-256 8587ad985594b45e8f40885b4b8c9841fa5fc0f2817a2e72b757683c8d031a39); m7_moto_rele_sin_corte.png (69,768 bytes, SHA-256 136db1811ae1fa26c4f9bd5e94303a331ed1355e7d4910b91987d35d02687681).
- El integrador valida tamaño/hash y evita duplicar las figuras. Beta visual pendiente.


## MAN-CP-NONSTANDARD-MEDIA-001 — checkpoint (2026-12-06)
- M4/M7 y PDF históricos: migración de medios completada. Commit integración `4ba87284b08a8085334fc4e878e56fbef21c9b23`; extracción SUCCESS run `47687194942`; Pages deploy SUCCESS run `47687354139`.
- M7 añade foto de interruptor (histórico II p.25) y diagrama de relé p.73, con pies contextualizados y validación SHA-256.
- Los 37 medios históricos: 36 coinciden por SHA con assets web; el único no coincidente fue integrado. Cuatro XObjects oscuros no son visibles en renders de página completa.
- 10 medios Word no estándar inspeccionados: nueve resueltos por duplicación, marca o formulario de ejemplo ya representado limpio; queda `Manual Borrador_parte II.docx` `hdphoto1.wdp` (relé gris) pendiente de confirmar relación OOXML y contexto.
- Siguiente: resolver WDP gris; después cerrar migración de las 14 fuentes y entrar en auditoría/editoría global de contenido, figuras, orden, proporciones y presentación móvil/escritorio.


## MAN-CP-DOCX-NONSTANDARD-OOXML-001 — checkpoint (2026-12-06)
- 9 de 10 medios no estándar resueltos visualmente; único pendiente `Manual Borrador_parte_II__hdphoto1.wdp` (relé gris), sin contexto en el índice de imágenes.
- Se incorpora al workflow una auditoría OOXML de todas las relaciones de medios no estándar para identificar si el archivo está referenciado, sin relación o con relación no utilizada.
- Siguiente: revisar artefacto `docx-nonstandard-reference-audit`; si el WDP es huérfano, documentar y cerrar; si está referenciado, migrar según contexto.



## MAN-MEDIA-FUEL-IGNITION-001 — integración de figuras originales
- Medios extraídos de Manual Borrador_parte V.docx y publicados como WebP en assets/images: ford-territory-2025-rele-encendido-ry02.webp, ford-territory-2025-fusible-encendido-f29.webp y honda-africa-twin-2022-fusible-bomba-combustible.webp.
- M7 incorpora las tres figuras en contexto, con texto alternativo, pies, carga diferida y proporción conservada mediante CSS responsive.
- image17 continúa excluida; revisión visual Beta móvil/escritorio pendiente.
- Integración reproducible desde el flujo de extracción; no se publican asignaciones universales.


## MAN-DOCX-NONSTANDARD-OOXML-002 — corrección de extracción (2026-12-06)
- La auditoría OOXML del run `47687812487` encontró 11 relaciones de medios WDP/WMF/EMF, todas referenciadas. Sin embargo, el ZIP de inspección solo contiene 10 archivos: falta `Manual Borrador_parte_II__hdphoto2.wdp` (rId16).
- Se corrige el workflow para extraer directamente todos los medios no estándar desde cada ZIP DOCX, con índice de relaciones y hash; se elimina el conteo fijo de 10 y la dependencia del inventario derivado.
- Próximo: ejecutar extracción, inspeccionar el recurso faltante y resolver individualmente los 11 recursos antes de cerrar el lote.



## MAN-MEDIA-FUEL-IGNITION-001 — integración de figuras originales
- Medios extraídos de Manual Borrador_parte V.docx y publicados como WebP en assets/images: ford-territory-2025-rele-encendido-ry02.webp, ford-territory-2025-fusible-encendido-f29.webp y honda-africa-twin-2022-fusible-bomba-combustible.webp.
- M7 incorpora las tres figuras en contexto, con texto alternativo, pies, carga diferida y proporción conservada mediante CSS responsive.
- image17 continúa excluida; revisión visual Beta móvil/escritorio pendiente.
- Integración reproducible desde el flujo de extracción; no se publican asignaciones universales.


## MAN-CP-HISTORICAL-CROSSCHECK-002 — conciliación de medios históricos y DOCX (2026-12-06)
- Run `47693991502` SUCCESS. El artefacto `manual-assets-current` contiene 166 recursos; el ZIP histórico contiene 37 medios únicos.
- PDF históricos: 36/37 coincidencias binarias SHA-256 con assets actuales; el recurso distinto de histórico II p.25 img001 ya está integrado en M7 con hash validado. Cobertura gráfica histórica 37/37 resuelta, sin duplicar recursos.
- DOCX no estándar: extracción completa de 11/11 recursos WDP/WMF/EMF y auditoría OOXML con 11/11 relaciones REFERENCED. Parte II hdphoto2 es duplicado binario exacto de Parte I hdphoto1 (SHA-256 `8bc29505ea87bb8c6b759b513c9e41aa89b4a45598773f846fa717b026e3cebf`).
- Decisiones de no duplicación documentadas para logos, formularios diligenciados/ya limpios, advertencia repetida e ilustraciones equivalentes de inspección M3.
- Pendiente recuperar contexto OOXML de rId13/rId23/rId25/rId27 para resolver el relé gris y las fotografías de relés/prueba eléctrica; no se cierra todavía la cobertura semántica de esos recursos.
- Auditoría: `Auditoria_MAN-HISTORICAL-PDF-CROSSCHECK-002.md`.
- Próxima tarea: completar el contexto de las relaciones pendientes y continuar la matriz de paridad textual de las 14 fuentes. La auditoría visual/editorial global sigue bloqueada hasta cerrar la migración completa.


## MAN-CP-OOXML-CONTEXT-001 — contexto de párrafo en relaciones DOCX (2026-12-06)
- Se amplía el paso `Audit OOXML references for nonstandard DOCX media` para registrar, además del estado de la relación, cuántos párrafos usan cada rId y el texto del párrafo donde aparece.
- La salida `docx-nonstandard-reference-audit.tsv` ahora incluye `usos` y `contexto_parrafo`; el objetivo es ubicar los WDP/WMF/EMF sin inferir su destino por similitud temática.
- Commit workflow: `fab5a644dc1d7e2f2cb1d5faab59c35579d8524f`.
- Pendiente: ejecutar el workflow, recuperar los párrafos de rId13/rId23/rId25/rId27 y decidir integración con base en el contexto real.
- Se mantiene la restricción: no iniciar auditoría visual/editorial global hasta terminar la matriz de cobertura de las 14 fuentes.


## MAN-CP-DASHCAM-PUSH-002 — corregir rebase interno del integrador (2026-12-06)
- Run de extracción `47695257183`: extracción y paridad de las 14 fuentes se ejecutaron, pero el job terminó FAILURE en `Integrate Dashcam JC371 as module 12`.
- Causa: `scripts/integrar_dashcam_jc371.py` todavía ejecutaba `git pull --rebase`; el rebase chocó con cambios concurrentes en `CHANGESLOGS.md`. El commit local `71a746c` no se publicó.
- Corrección: retirar el pull/rebase interno y usar push fast-forward directo; si la rama avanzó, el paso falla de forma segura y se repite desde el HEAD remoto actual.
- Commit de corrección: `b80e17c682876c1ad0df9546aa68e0c43b7ea81f`.
- Siguiente: repetir el workflow y verificar el artefacto OOXML con contexto de párrafo. El commit local fallido no debe confundirse con una publicación remota.


## MAN-CP-DASHCAM-PUSH-003 — reintento desde HEAD actualizado (2026-12-06)
- Run `47695486153`: la extracción llegó a la integración M12; el nuevo push fast-forward fue rechazado porque el job había iniciado desde el commit `b80e17c` y la rama avanzó con commits documentales concurrentes.
- La corrección de no usar rebase funcionó como barrera de seguridad: no sobrescribió ni mezcló los cambios remotos. No hubo publicación de commit M12 desde ese job.
- Se prepara un nuevo run desde el HEAD actual. La entrada de changelog que el integrador añade si falta queda incorporada previamente para evitar un commit documental redundante.
- Próximo: confirmar que M12 no genera diff y que el workflow alcanza los pasos de publicación del artefacto OOXML ampliado.



## MAN-MEDIA-FUEL-IGNITION-001 — integración de figuras originales
- Medios extraídos de Manual Borrador_parte V.docx y publicados como WebP en assets/images: ford-territory-2025-rele-encendido-ry02.webp, ford-territory-2025-fusible-encendido-f29.webp y honda-africa-twin-2022-fusible-bomba-combustible.webp.
- M7 incorpora las tres figuras en contexto, con texto alternativo, pies, carga diferida y proporción conservada mediante CSS responsive.
- image17 continúa excluida; revisión visual Beta móvil/escritorio pendiente.
- Integración reproducible desde el flujo de extracción; no se publican asignaciones universales.


## MAN-CP-DOCX-WDP-M7-003 — instrumentación de integración (2026-12-06)
- El informe OOXML ampliado del run `47695747574` recuperó los párrafos de uso de las relaciones WDP/WMF/EMF.
- Se identificaron tres imágenes con valor visual adicional: relé de carcasa sellada (Parte II rId13), probador con brillo alto (Parte III rId23) y pareja de relés ProLink (Parte III rId27). La vista de brillo tenue (rId25) ya está representada en M2.
- Se crea `scripts/integrar_medios_wdp_m7.py`, que valida los SHA-256 fuente, convierte WDP con ImageMagick e inserta las tres imágenes en M7 de forma idempotente.
- El workflow instala ImageMagick, compila el integrador y ejecuta el paso después de las integraciones M4/M7.
- Commit de creación del integrador: `a1e4025430d90ef8d9d4ff61ff9e78d734f2731d`.
- Próximo: confirmar ejecución, publicación de los tres PNG, QA HTML5/Pages y revisión Beta. La afirmación fuente sobre brillo/voltaje queda reservada para auditoría editorial.


## MAN-CP-WDP-WORKFLOW-YAML-001 — corrección de sintaxis del workflow (2026-12-06)
- Run `47696455107` falló antes de crear jobs porque el trigger `paths` contenía el texto literal `\\n` en lugar de un salto de línea YAML.
- Se corrige el salto de línea y se incorpora `scripts/integrar_medios_wdp_m7.py` al comando `py_compile`.
- La dependencia ImageMagick y el paso de integración WDP permanecen definidos.
- Próximo: repetir workflow y validar compilación/conversión de los tres recursos.



## MAN-MEDIA-FUEL-IGNITION-001 — integración de figuras originales
- Medios extraídos de Manual Borrador_parte V.docx y publicados como WebP en assets/images: ford-territory-2025-rele-encendido-ry02.webp, ford-territory-2025-fusible-encendido-f29.webp y honda-africa-twin-2022-fusible-bomba-combustible.webp.
- M7 incorpora las tres figuras en contexto, con texto alternativo, pies, carga diferida y proporción conservada mediante CSS responsive.
- image17 continúa excluida; revisión visual Beta móvil/escritorio pendiente.
- Integración reproducible desde el flujo de extracción; no se publican asignaciones universales.


## MAN-CP-WDP-M7-004 — corregir detección idempotente del integrador (2026-12-06)
- Run `47696585396` SUCCESS, pero el paso WDP terminó sin cambios staged; verificación posterior en el HEAD remoto confirmó que las tres referencias no estaban publicadas en M7.
- Se fortalece el integrador: informa referencias y assets faltantes por separado, convierte cualquier asset ausente e inserta cada figura únicamente si su referencia falta.
- Próximo: repetir workflow y verificar por lectura remota que M7 referencia los tres PNG y que los tres archivos existen en el árbol remoto.



## MAN-MEDIA-FUEL-IGNITION-001 — integración de figuras originales
- Medios extraídos de Manual Borrador_parte V.docx y publicados como WebP en assets/images: ford-territory-2025-rele-encendido-ry02.webp, ford-territory-2025-fusible-encendido-f29.webp y honda-africa-twin-2022-fusible-bomba-combustible.webp.
- M7 incorpora las tres figuras en contexto, con texto alternativo, pies, carga diferida y proporción conservada mediante CSS responsive.
- image17 continúa excluida; revisión visual Beta móvil/escritorio pendiente.
- Integración reproducible desde el flujo de extracción; no se publican asignaciones universales.


## MAN-CP-WDP-M7-005 — forzar staging y diagnóstico de publicación (2026-12-06)
- Run `47697038182` SUCCESS a nivel workflow, pero el integrador volvió a informar referencias/assets ausentes y terminó sin cambios staged; el HEAD remoto sigue sin las tres figuras.
- Se añade staging forzado de los PNG y registro de referencias, tamaños, estado Git y diff staged. Si faltan medios pero no hay diff, el integrador fallará en lugar de declarar éxito.
- Próximo: repetir y revisar el diagnóstico exacto del job antes de marcar integración.



## MAN-MEDIA-FUEL-IGNITION-001 — integración de figuras originales
- Medios extraídos de Manual Borrador_parte V.docx y publicados como WebP en assets/images: ford-territory-2025-rele-encendido-ry02.webp, ford-territory-2025-fusible-encendido-f29.webp y honda-africa-twin-2022-fusible-bomba-combustible.webp.
- M7 incorpora las tres figuras en contexto, con texto alternativo, pies, carga diferida y proporción conservada mediante CSS responsive.
- image17 continúa excluida; revisión visual Beta móvil/escritorio pendiente.
- Integración reproducible desde el flujo de extracción; no se publican asignaciones universales.


## MAN-CP-DOCX-WDP-M7-006 — integración verificada en remoto (2026-12-06)
- Run de extracción `47697403455`: SUCCESS.
- El integrador `scripts/integrar_medios_wdp_m7.py` generó y validó los tres PNG desde los WDP originales, registró los hashes fuente y realizó push fast-forward.
- Commit de integración: `132b79470bdb1d3b5b3c5785f6e8a31a8eee472a`.
- Verificación remota del HEAD: existen `m7_rele_carcasa_sellada.png`, `m7_probador_linea_brillo_alto.png`, `m7_reles_prolink_12v_24v.png`; los tres nombres también aparecen referenciados en `modulos/modulo7.html`.
- Auditoría contextual: `Auditoria_MAN-DOCX-NONSTANDARD-OOXML-003.md`.
- Pendiente: Pages build `47697588816` y pruebas visuales responsive; revisar editorialmente la afirmación fuente sobre brillo del probador antes de la fase final.


## MAN-CP-PARIDAD-PARTE-I-001 — omisión confirmada y discrepancias de fuente (2026-12-06)
- Se contrastaron los candidatos de Parte I con M1/M2/M3/M4/M5/M10.
- Omisión confirmada: «Datos de instalación», incorporada como término 19 del glosario de M10.
- Las definiciones operativas, modelos GV300/GV58LAU/GV75W, multímetro y tipos de probador revisados ya tienen cobertura equivalente; no se duplican.
- Pendientes técnicos: identificar si «GV50Lau» es modelo distinto o error de rotulación frente al arnés GV58LAU de seis conductores; validar la explicación fuente del diodo LED en probadores digitales.
- Auditoría: `Auditoria_MAN-PARIDAD-PARTE-I-001.md`.
- No se declara cerrada toda la paridad de los 53 candidatos automatizados; se continúa con los candidatos restantes y otras fuentes.


## MAN-CP-PARTE-III-CABLES-001 — instrumentar integración de calibre/empalmes (2026-12-06)
- Se crea `scripts/integrar_medios_parte_iii_m4.py` para migrar image41/image42 de Parte III a M4 con validación SHA-256.
- El script incorpora calibre 16 café para relé/corte, calibre 22 para extensión del arnés y la advertencia de no sustituir 16 por 22 en el circuito de corte; también añade la figura de empalmes escalonados.
- El workflow incluye el script en paths, py_compile y un paso posterior a la integración WDP de M7.
- Commit de creación del integrador: `17f671932a559264a09d4ad8e2b6d6cdf7fcd0e7`.
- Pendiente: ejecutar el workflow y validar el commit con M4, los dos PNG y los registros.


## MAN-CP-WDP-YAML-006 — corrección preventiva del trigger M4 (2026-12-06)
- Al registrar el integrador M4 se detectó que la nueva ruta del trigger había quedado como texto literal `\\n`, no como salto de línea YAML.
- Se corrigió el separador antes de ejecutar el workflow; la lista `py_compile` ya incluye el script.
- Próximo: confirmar parseo del workflow y ejecución de `integrar_medios_parte_iii_m4.py`.



## MAN-MEDIA-FUEL-IGNITION-001 — integración de figuras originales
- Medios extraídos de Manual Borrador_parte V.docx y publicados como WebP en assets/images: ford-territory-2025-rele-encendido-ry02.webp, ford-territory-2025-fusible-encendido-f29.webp y honda-africa-twin-2022-fusible-bomba-combustible.webp.
- M7 incorpora las tres figuras en contexto, con texto alternativo, pies, carga diferida y proporción conservada mediante CSS responsive.
- image17 continúa excluida; revisión visual Beta móvil/escritorio pendiente.
- Integración reproducible desde el flujo de extracción; no se publican asignaciones universales.


## MAN-CP-PARTE-III-CABLES-002 — corregir publicación del integrador M4 (2026-12-06)
- Run `47698457154` llegó a la conversión e integración de image41/image42, generó M4 y los dos PNG, pero el push falló después del commit local `4dadbc4` por `NameError: os is not defined`.
- Se añade el import faltante y se cambian los marcadores de documentación a `002` para que el commit publicado registre el cierre real en checkpoint, tareas, changelog y Beta.
- El commit local fallido no se publicó; el siguiente workflow repetirá la integración desde el HEAD remoto y hará push fast-forward.



## MAN-MEDIA-FUEL-IGNITION-001 — integración de figuras originales
- Medios extraídos de Manual Borrador_parte V.docx y publicados como WebP en assets/images: ford-territory-2025-rele-encendido-ry02.webp, ford-territory-2025-fusible-encendido-f29.webp y honda-africa-twin-2022-fusible-bomba-combustible.webp.
- M7 incorpora las tres figuras en contexto, con texto alternativo, pies, carga diferida y proporción conservada mediante CSS responsive.
- image17 continúa excluida; revisión visual Beta móvil/escritorio pendiente.
- Integración reproducible desde el flujo de extracción; no se publican asignaciones universales.


## MAN-CP-MIGRACION-WDP-M4-M12-007 — ejecución completa de extracción e integraciones (2026-12-06)
- Workflow `47698792160`: SUCCESS; las 11 relaciones OOXML no estándar están registradas como REFERENCED y los 11 archivos originales aparecen en el artefacto, incluida Parte II `hdphoto2.wdp` que faltaba en la publicación anterior.
- Contexto por párrafo verificado para todas las relaciones: Parte II rId13/rId16/rId19/rId25/rId28; Parte III rId23/rId25/rId27; Parte I rId17; Dashcam rId39; GPS ST rId8.
- M7: tres WDP contextualmente pertinentes ya integrados y verificados en el HEAD: `m7_rele_carcasa_sellada.png`, `m7_probador_linea_brillo_alto.png`, `m7_reles_prolink_12v_24v.png`. Auditoría `Auditoria_MAN-DOCX-NONSTANDARD-OOXML-003.md`.
- M4: contenido de calibres 16/22, advertencia de no sustituir el calibre del circuito de corte e imágenes `m4_calibres_cableado_referencia.png` y `m4_empalmes_escalonados.png` integrados; commit `34c190585928f3e3b2cfa01aa85fd141793d3e5f`.
- M12: integración Dashcam JC371 publicada en commit `f7fa1cb5a54ecd20d55f3939135b650e6b9212cc`; se preservó la sección de consideraciones finales y las imágenes técnicas ya cotejadas.
- El run de Pages `47698791505` SUCCESS es anterior a los commits M12/WDP/M4 más recientes; run posterior `47698959112` quedó WAITING. No se declara todavía validación de despliegue final.
- La extracción de medios no estándar y las integraciones M4/M7/M12 quedan cerradas a nivel de migración técnica; sigue pendiente el cotejo semántico de texto de las 14 fuentes y las pruebas visuales Beta. No iniciar aún la auditoría visual global.


## MAN-CP-PARIDAD-PARTE-VI-001 — criterios de viabilidad de bloqueo migrados a M4 (2026-12-06)
- Omisión confirmada en Parte VI: no estaba explícita la separación entre viabilidad de instalación GPS y viabilidad del bloqueo remoto.
- M4 incorpora criterios de no improvisar, no intervenir alta tensión/propulsión, limitar a ubicación en vehículos sin método validado y evaluar únicamente alimentación auxiliar compatible de 12–36 V sin afectar sistemas críticos.
- Se ajustó editorialmente la referencia fuente a conexión directa a batería para evitar convertirla en regla universal; se exige alimentación autorizada, compatible y protegida.
- Auditoría: `Auditoria_MAN-PARIDAD-PARTE-VI-001.md`.
- Pendiente: pruebas HTML5/Pages y Beta; continúa la paridad de las otras fuentes.


## MAN-CP-PARIDAD-PARTE-VII-001 — triage de periféricos (2026-12-06)
- Se contrastaron grupos de micrófono, parlante, buzzer, sensor de temperatura y requisitos generales de instalación de Parte VII con M2/M4.
- La cobertura es equivalente en M2 §2.3.3–2.3.6 y M4; se evitan duplicados y se mantienen referencias de pin condicionadas al modelo/revisión exactos.
- No se migra automáticamente la recomendación de empalme «cola de rata» del bloque 4 porque no coincide con el estándar mecánico actual de M4; queda pendiente de validación técnica.
- Auditoría: `Auditoria_MAN-PARIDAD-PARTE-VII-001.md`.
- El cotejo solo resuelve los grupos enumerados; Parte VII sigue abierta y la auditoría visual global continúa aplazada hasta completar las 14 fuentes.


## MAN-CP-QA-PAGEDOWN-001 — prueba de autoavance con panel largo (2026-12-06)
- QA visual 47699430166: navegación/teclado 229/230; el único fallo fue «PageDown permite avanzar al siguiente acordeón» en M4.
- El test tenía un límite fijo de 8 pulsaciones, insuficiente tras ampliar el contenido del primer panel M4. Se ajusta para recorrer hasta 24 páginas, comprobar progreso de scroll y detenerse al final real del documento; no se altera la lógica de navegación del manual.
- Próximo: ejecutar nuevamente QA visual y comprobar si el autoavance ocurre antes de alcanzar el final del panel.


## MAN-CP-A11Y-M7-M12-001 — corrección de estructura semántica (2026-12-06)
- Auditoría axe-core run 47699430166: M7 presentó tres listas con figuras como hijos directos de `ol/ul` (impacto serious); M12 presentó salto de jerarquía h1→h3 (impacto moderate).
- M7: las figuras de apoyo se reubican dentro del elemento `li` al que ilustran, sin cambiar texto ni recursos.
- M12: los encabezados de sección se normalizan a nivel h2 para no saltar el nivel desde el h1 del módulo.
- La revisión PageDown se amplió para paneles largos; ejecución del QA actualizado pendiente.


## MAN-CP-M2-MIC-001 — auditoría de preparación y aislamiento del micrófono (2026-12-06)
- HEAD auditado: `5ba4632f488fceeaeb38edce0c2b22f2e891384f`; rama de trabajo: `redesign/manual-ux-2026-11-30`; `main` permanece fuera de alcance.
- Se cotejaron Parte VII, párrafos 3–7, con M2 §2.3.3. La sección ya cubre compatibilidad, diagrama, protección del recorrido, autorización, confidencialidad, ubicación y prueba.
- Omisión confirmada: preparación previa del micrófono unido al arnés y aislamiento individual de las uniones para evitar contacto entre terminales.
- La fuente menciona soldadura con estaño y empalme «cola de rata». Su traslado queda condicionado al estándar mecánico automotriz vigente de M4; no se presentarán como métodos universales ni como sustitutos automáticos de terminales aprobados.
- Se creó respaldo exacto de M2 en `documentos/gestion/respaldo_MAN-M2-MIC-001/modulo2.html`, blob original `edbb838834eea1c697aa6b0c65cf2cf57ba31315`.
- Auditoría: `Auditoria_MAN-M2-MIC-001.md`; plan: `Plan_MAN-M2-MIC-001.md`.
- Siguiente: implementar un párrafo acotado en M2 §2.3.3, revisar el diff y registrar el Code Review.


## MAN-CP-M2-MIC-001 — implementación de preparación y aislamiento (2026-12-06)
- Commit de auditoría/respaldo: `4fe35326dda54313b37d3b8c52175dd844a9d00d`.
- M2 §2.3.3 recibe un único párrafo con la preparación previa del micrófono unido al arnés, los métodos de unión mencionados en la fuente como referencias condicionadas y el aislamiento individual completo de cada unión.
- No se universaliza soldadura con estaño ni empalme «cola de rata»; la selección queda subordinada al estándar mecánico automotriz de M4, a las especificaciones de los conductores y al procedimiento aprobado.
- Backup exacto conservado: `documentos/gestion/respaldo_MAN-M2-MIC-001/modulo2.html`, blob `edbb838834eea1c697aa6b0c65cf2cf57ba31315`.
- Diff: un párrafo añadido, cero eliminaciones; imágenes, IDs, enlaces, estilos y scripts intactos. Comparación de reversibilidad contra el backup: PASS.
- Code Review focalizado: PASS.
- No se ejecutaron pruebas de navegador, físicas ni Beta; quedan pendientes la revisión visual y la comprobación técnica del método específico de unión.
- Siguiente brecha: continuar cotejo fuente→módulo de las partes pendientes, priorizando candidatos confirmados y no falsos positivos automáticos.


## MAN-CP-M2-SPK-001 — auditoría del soporte del parlante (2026-12-06)
- HEAD auditado: `aa113a9d3fccd86fac908297ea0243e706e18d2e`; rama `redesign/manual-ux-2026-11-30`; `main` permanece intacta.
- Cotejo Parte VII, párrafos 81–89, con M2 §2.3.4: el módulo ya cubre protección, propagación de sonido, fijación firme y exclusión de paneles móviles/desmontables.
- Omisión confirmada: la fuente especifica bastidor o tubo metálico fijo que sostiene el tablero; M2 no precisaba el material/estructura del soporte.
- Backup exacto de M2 creado en `documentos/gestion/respaldo_MAN-M2-SPK-001/modulo2.html`, blob `a56008b09d2fad56e9d96b68a7bc11328bc30f7e`.
- Auditoría: `Auditoria_MAN-M2-SPK-001.md`; plan: `Plan_MAN-M2-SPK-001.md`.
- Siguiente: añadir una precisión acotada en el párrafo de ubicación, sin crear puntos de montaje universales ni alterar otros apartados.


## MAN-CP-M2-SPK-001 — implementación del soporte del parlante (2026-12-06)
- Commit de auditoría/respaldo: `e2acb78ac7b3afe2e197cf422b7e85c0ae5a24c4`.
- M2 §2.3.4 precisa fijación al bastidor principal o al tubo/soporte metálico fijo que sostiene el tablero, cuando el diseño del vehículo lo permita.
- Se conserva la propagación del sonido y la exclusión de paneles plásticos móviles/desmontables. No se prescriben puntos universales ni perforaciones.
- Backup exacto: `documentos/gestion/respaldo_MAN-M2-SPK-001/modulo2.html`, blob `a56008b09d2fad56e9d96b68a7bc11328bc30f7e`.
- Diff: un párrafo sustituido; cero cambios ajenos. Code Review focalizado PASS.
- No se ejecutó navegador ni Beta; validación visual pendiente.
- Siguiente: continuar el cotejo de candidatos confirmados de las fuentes generales antes de auditoría visual global.


## MAN-CP-M2-BUZ-001 — auditoría de ejemplo funcional del buzzer (2026-12-06)
- HEAD auditado: `32594f6eaca98351215ea69dc00e19f8a22da4ce`; rama `redesign/manual-ux-2026-11-30`; `main` intacta.
- Parte VII, párrafos 95–98, confirma un ejemplo no expresado en M2 §2.3.5: alerta audible al superar una velocidad máxima previamente programada.
- M2 ya cubre el comportamiento general por eventos configurados; se añadirá solo el ejemplo, condicionado a la disponibilidad y habilitación del dispositivo/servicio.
- Backup exacto: `documentos/gestion/respaldo_MAN-M2-BUZ-001/modulo2.html`, blob `3f6a3e0ea72b6102c1f16b9de5648a6b8b81c842`; auditoría y plan creados.
- Próximo: añadir una oración sin valores de velocidad ni pinouts universales y registrar el diff/Code Review.


## MAN-CP-M2-BUZ-001 — implementación del ejemplo funcional (2026-12-06)
- Commit de auditoría/respaldo: `346cdd535864041b53383b94f7b4dbc54d7f09ad`.
- M2 §2.3.5 incorpora el ejemplo de alerta audible al superar una velocidad máxima previamente programada, sujeto a disponibilidad y habilitación del equipo/servicio.
- No se añaden umbrales numéricos ni asignaciones de conexión universales.
- Backup exacto: `documentos/gestion/respaldo_MAN-M2-BUZ-001/modulo2.html`, blob `3f6a3e0ea72b6102c1f16b9de5648a6b8b81c842`.
- Diff: un párrafo ampliado, sin cambios ajenos; Code Review focalizado PASS.
- No se ejecutó navegador ni Beta; validación visual pendiente.
- Siguiente: continuar con el cotejo de brechas confirmadas de Parte VII y fuentes generales.


## MAN-CP-M2-TEMP-001 — auditoría del sensor de temperatura (2026-12-06)
- HEAD auditado: `e1a91785aae7dfec7aadb7f46c50ac7ce4449dbd`; rama `redesign/manual-ux-2026-11-30`; `main` sin cambios.
- Parte VII, párrafos 113–120, confirma dos detalles faltantes en M2 §2.3.6: registro de temperatura en tiempo real y detección de variaciones que puedan afectar la conservación de la carga.
- La sección ya cubre vehículos refrigerados, interfaz/módulo adicional, compatibilidad y asociación/configuración en plataforma.
- Backup exacto: `documentos/gestion/respaldo_MAN-M2-TEMP-001/modulo2.html`, blob `e3461bdb1b7dba901a0390f8485fa7c69f77d940`; auditoría y plan creados.
- Siguiente: ampliar solo el primer párrafo, sin inventar rangos ni especificaciones.


## MAN-CP-M2-TEMP-001 — implementación de información del sensor de temperatura (2026-12-06)
- Commit de auditoría/respaldo: `2ccdddb0b0e5f14673d290b2bb5eab11ac590ac5`.
- M2 §2.3.6 incorpora registro de temperatura en tiempo real y supervisión de variaciones que puedan afectar la conservación de la carga.
- Se conserva la posible necesidad de interfaz/módulo adicional; no se inventan rangos ni parámetros.
- Backup exacto: `documentos/gestion/respaldo_MAN-M2-TEMP-001/modulo2.html`, blob `e3461bdb1b7dba901a0390f8485fa7c69f77d940`.
- Diff: un párrafo ampliado; Code Review focalizado PASS; sin cambios ajenos.
- No se ejecutó navegador ni Beta; validación visual pendiente.
- Siguiente: continuar cotejo de brechas confirmadas en fuentes generales.


## MAN-CP-M2-SPK-ISO-001 — auditoría de aislamiento de conexiones del parlante (2026-12-06)
- HEAD auditado: `5cb7475583b5c9e9c318ea9432089a83d1597c8e`; rama `redesign/manual-ux-2026-11-30`; `main` intacta.
- Parte VII, párrafos 68–71, confirma que M2 §2.3.4 debe explicitar la verificación conductor-pin y el aislamiento completo de cada unión para evitar contactos entre circuitos y falsos contactos.
- La sección ya exige diagrama de modelo/revisión exactos y protección de conectores; no se modifican pinouts.
- Backup exacto: `documentos/gestion/respaldo_MAN-M2-SPK-ISO-001/modulo2.html`, blob `ddc89449a8d1325739b3fc8d144eeb81b1e8a799`; auditoría y plan creados.
- Próximo: insertar una instrucción breve y registrar diff/Code Review.


## MAN-CP-M2-SPK-ISO-001 — implementación de aislamiento del parlante (2026-12-06)
- Commit de auditoría/respaldo: `4d8426aa1906d3ba2801c31d302766f535bf3981`.
- M2 §2.3.4 añade la verificación de correspondencia conductor-pin según diagrama exacto y aislamiento completo de cada unión para evitar contactos entre circuitos y falsos contactos.
- No se alteran pinouts ni asignaciones condicionadas.
- Backup exacto: `documentos/gestion/respaldo_MAN-M2-SPK-ISO-001/modulo2.html`, blob `ddc89449a8d1325739b3fc8d144eeb81b1e8a799`.
- Diff: un párrafo añadido; Code Review focalizado PASS; sin cambios ajenos.
- No se ejecutó navegador ni Beta; validación visual pendiente.
- Siguiente: continuar cotejo de información fuente faltante en módulos restantes.


## MAN-CP-M2-FUEL-001 — auditoría del sensor de nivel de combustible (2026-12-06)
- HEAD auditado: `9635ac1b0430269277f5744871a1667eb7d74757`; rama `redesign/manual-ux-2026-11-30`; `main` sin cambios.
- Parte VII, párrafos 125–133, añade información no explícita en M2 §2.3.6: integración descrita para GV300W/GV310LAU (sujeta a revisión exacta), uso poco frecuente y ausencia de procedimiento único por variación de sensores y módulos.
- M2 ya exige compatibilidad, documentación específica y no usar pinouts/calibraciones genéricos.
- Backup exacto: `documentos/gestion/respaldo_MAN-M2-FUEL-001/modulo2.html`, blob `ba69c15e3c8930a00040280d3b279863072cd2ec`; auditoría y plan creados.
- Próximo: completar el párrafo descriptivo con esas restricciones sin introducir conexiones ni parámetros.


## MAN-CP-M2-FUEL-001 — implementación del alcance del sensor de combustible (2026-12-06)
- Commit de auditoría/respaldo: `d417c7e94b5421ff839ef8faf1e0021e64b676f6`.
- M2 §2.3.6 indica que la integración se describe para GV300W/GV310LAU, condicionada a la revisión exacta; añade uso poco frecuente y ausencia de procedimiento único por variación de sensor/tanque/módulo.
- Se mantienen consulta de documentación técnica y restricciones contra pinouts/calibraciones genéricos.
- Backup exacto: `documentos/gestion/respaldo_MAN-M2-FUEL-001/modulo2.html`, blob `ba69c15e3c8930a00040280d3b279863072cd2ec`.
- Diff: un párrafo sustituido; Code Review focalizado PASS; sin cambios ajenos.
- No se ejecutó navegador ni Beta; validación visual pendiente.
- Siguiente: continuar cotejo de información faltante en fuentes restantes.


## MAN-CP-M2-SPK-PRE-001 — auditoría de preparación previa del parlante (2026-12-06)
- HEAD auditado: `45fc8080567152425ec3653fa07cf6a374b7840d`; rama `redesign/manual-ux-2026-11-30`; `main` intacta.
- Parte VII, párrafo 77, añade que para trabajos fuera del taller los conductores de señal del parlante pueden prepararse previamente junto al arnés. M2 no expresa este flujo logístico.
- La fuente menciona soldadura con estaño; su uso no se universaliza y queda subordinado al estándar mecánico automotriz de M4 y al procedimiento aprobado.
- Backup exacto: `documentos/gestion/respaldo_MAN-M2-SPK-PRE-001/modulo2.html`, blob `b696311eb5c4d193cd5a9d3bd47f80d542a2a1e6`; auditoría y plan creados.
- Próximo: añadir la preparación previa sin modificar pinouts ni convertir la soldadura en método general.


## MAN-CP-M2-SPK-PRE-001 — implementación de preparación previa del parlante (2026-12-06)
- Commit de auditoría/respaldo: `15e849cae7d7027964ecb15507fac3c96fad9f1c`.
- M2 §2.3.4 permite preparar previamente los conductores de señal junto al arnés para trabajos fuera del taller, usando el método aprobado para los conductores y sin universalizar soldadura con estaño.
- Se conserva sin cambios la verificación conductor-pin y aislamiento individual.
- Backup exacto: `documentos/gestion/respaldo_MAN-M2-SPK-PRE-001/modulo2.html`, blob `b696311eb5c4d193cd5a9d3bd47f80d542a2a1e6`.
- Diff: un párrafo añadido; Code Review focalizado PASS; sin cambios ajenos.
- No se ejecutó navegador ni Beta; validación visual pendiente.
- Siguiente: continuar cotejo de contenido faltante de las fuentes generales.


## MAN-CP-PARTE-VII-M2-BATCH-001 — cierre de lote de brechas confirmadas (2026-12-06)
- HEAD de trabajo tras el lote: `3bf3f33fe9584eaf6f7a9c5a2b2c3c6dbd143a33`.
- M2 §2.3.3–2.3.6 recibió siete correcciones de información confirmada en Parte VII: preparación/aislamiento del micrófono; soporte metálico del parlante; ejemplo de buzzer por velocidad configurada; registro de temperatura en tiempo real y conservación de carga; verificación conductor-pin y aislamiento del parlante; alcance del sensor de combustible; preparación previa del arnés del parlante.
- Cada cambio productivo tiene backup exacto, auditoría/plan, registro de tareas, changelog y checkpoint en el commit respectivo. Code Review focalizado estático PASS.
- No se ejecutó navegador, prueba física ni Beta; validación visual pendiente.
- La auditoría central `Auditoria_MAN-PARIDAD-PARTE-VII-001.md` recibió adenda con la trazabilidad del lote.
- La migración integral sigue ABIERTA: triage de 231 candidatos Parte VII y paridad textual de 14 fuentes pendiente. La auditoría visual/editorial global no inicia hasta completar migración.
- Rama protegida `main` no fue modificada. No se hizo merge ni force push.
- Siguiente: continuar cotejo de brechas confirmadas en las fuentes generales y registrar cada cambio con respaldo y checkpoint.


## MAN-CP-M3-RECEPTION-001 — auditoría de saludo y presentación (2026-12-06)
- HEAD auditado: `b0bc5e09cf46774165ed499a8cae719e099cf6c6`; rama `redesign/manual-ux-2026-11-30`; `main` intacta.
- Parte II, párrafos 189–190, describe saludo cordial y presentación formal del técnico. M3 §3.1.3 no lo expresa antes de las verificaciones de recepción.
- Backup exacto: `documentos/gestion/respaldo_MAN-M3-RECEPTION-001/modulo3.html`, blob `cbaf01f78fe5bb4b45f7cd374f6036e9921dbfd7`; auditoría y plan creados.
- Próximo: añadir un párrafo breve al inicio de §3.1.3 y registrar diff/Code Review.


## MAN-CP-M3-RECEPTION-001 — implementación de saludo y presentación (2026-12-06)
- Commit de auditoría/respaldo: `f188b705ef8789eb98f1cf3be804fa5e8799c72e`.
- M3 §3.1.3 incorpora saludo cordial, presentación profesional y comunicación respetuosa antes de inspección y registro.
- Backup exacto: `documentos/gestion/respaldo_MAN-M3-RECEPTION-001/modulo3.html`, blob `cbaf01f78fe5bb4b45f7cd374f6036e9921dbfd7`.
- Diff: un párrafo añadido; Code Review focalizado PASS; sin cambios ajenos.
- No se ejecutó navegador ni Beta; validación visual pendiente.
- Siguiente: continuar cotejo de omisiones confirmadas de Parte II y fuentes restantes.


## MAN-CP-M5-SCREW-001 — auditoría de herramientas de desmontaje (2026-12-06)
- HEAD auditado: `64c8074dc42fe372d03be6c8cecd9d7ebfcc71fc`; rama `redesign/manual-ux-2026-11-30`; `main` intacta.
- Parte II, bloque 21, añade prohibición expresa de cinceles durante el desmontaje. M5 ya prohíbe palanca excesiva y herramienta de impacto, pero no menciona cinceles.
- Backup exacto: `documentos/gestion/respaldo_MAN-M5-SCREW-001/modulo5.html`, blob `9b522f3bcb5bf1181fbf1b60c7b7a5ded7a20b92`; auditoría y plan creados.
- Próximo: ampliar una viñeta de precauciones y registrar diff/Code Review.


## MAN-CP-M5-SCREW-001 — implementación de precaución sobre cinceles (2026-12-06)
- Commit de auditoría/respaldo: `429047d3108e580f440ca98eac9b5520b66538d1`.
- M5 amplía una viñeta para prohibir cinceles y herramientas de impacto al desmontar paneles o clips; conserva la prohibición de palanca excesiva y la preferencia por herramientas plásticas.
- Backup exacto: `documentos/gestion/respaldo_MAN-M5-SCREW-001/modulo5.html`, blob `9b522f3bcb5bf1181fbf1b60c7b7a5ded7a20b92`.
- Diff: una viñeta sustituida; Code Review focalizado PASS; sin cambios ajenos.
- No se ejecutó navegador ni Beta; validación visual pendiente.
- Siguiente: cerrar la matriz de candidatos revisados de Parte II y continuar con las partes III–VI.


## MAN-CP-PARIDAD-PARTE-II-001 — cierre de triage de Parte II (2026-12-06)
- HEAD previo: `3672a913e6861f184925b313796e7d6ad2fb9c7b`; rama de trabajo `redesign/manual-ux-2026-11-30`.
- Se revisaron manualmente los ocho bloques `POSIBLE_OMISION` de Parte II del informe de paridad. Siete tenían equivalencia suficiente o eran resumen sin instrucción adicional; dos requirieron precisión: saludo/presentación del técnico en M3 y prohibición de cinceles en M5.
- Cambios productivos: M3 commit `64c8074dc42fe372d03be6c8cecd9d7ebfcc71fc`; M5 commit `3672a913e6861f184925b313796e7d6ad2fb9c7b`.
- Code Review focalizado PASS; respaldos exactos y registros por tarea creados.
- Auditoría nueva: `Auditoria_MAN-PARIDAD-PARTE-II-001.md`.
- No se ejecutó navegador ni Beta. El cierre se limita a estos ocho candidatos, no a la migración integral de las 14 fuentes.
- Siguiente: continuar el cotejo dirigido de las partes restantes y los candidatos del PDF consolidado.


## MAN-CP-PDF-GV58LAU-CONNECTION-SEQUENCE-001 — advertencia pendiente de validación (2026-12-06)
- HEAD auditado: `be8e7ba907615eadfb008f8f0bd273d7978f2413`; rama `redesign/manual-ux-2026-11-30`; `main` intacta.
- El PDF consolidado p.13 contiene una advertencia de que GV58LAU no tiene fusible aéreo y de conectar primero la terminal negativa en versiones sin conector. No aparece en el DOCX Parte I ni en M2.
- La redacción es ambigua y puede ser riesgosa si se interpreta como secuencia de conexión a bornes de batería; no existe documentación OEM de la variante exacta en el repositorio.
- Se crea `Auditoria_MAN-PDF-GV58LAU-CONNECTION-SEQUENCE-001.md`. No se modifica contenido productivo ni se convierte la frase en procedimiento.
- Siguiente: validar con ficha/manual oficial de GV58LAU y revisar la discrepancia de denominación GV50Lau antes de decidir migración.


## MAN-CP-PDF-GV75W-CONNECTOR-001 — discrepancia de conector pendiente (2026-12-06)
- HEAD auditado: `44ddaf57c19f488a8a6d211e2168cb4e38a56d5b`; rama `redesign/manual-ux-2026-11-30`; `main` intacta.
- El PDF consolidado p.14 exige empalmes directos por una supuesta vulnerabilidad del conector GV75W; M2 prohíbe esa solución como regla general y exige validar arnés/conector compatible.
- No existe evidencia OEM, número de parte, boletín ni revisión que permita resolver la contradicción. No se modifica M2 para no promover una reparación potencialmente no autorizada ni comprometer IP67/garantía.
- Auditoría creada: `Auditoria_MAN-PDF-GV75W-CONNECTOR-001.md`.
- Siguiente: obtener documentación OEM de la revisión exacta antes de decidir migración.


## MAN-CP-MIGRACION-14-FUENTES-002 — continuidad tras lote M2/M3/M5 y PDF (2026-12-06)
- HEAD auditado antes de esta actualización: `ea985141c83f614bd45b9f87522d1a700da72600`; rama de trabajo `redesign/manual-ux-2026-11-30`.
- M2: siete brechas confirmadas de Parte VII migradas; respaldos, auditorías, planes, tareas y Code Reviews focalizados registrados.
- M3: saludo y presentación del técnico añadidos al inicio de la recepción del vehículo.
- M5: prohibición explícita de cinceles y herramientas de impacto añadida a precauciones de desmontaje.
- Parte II: ocho candidatos automáticos triageados manualmente; 8/8 resueltos dentro del alcance, dos precisiones migradas.
- PDF consolidado: dos instrucciones específicas permanecen pendientes OEM: GV58LAU (fusible/orden de terminal negativa) y GV75W (empalme directo por supuesto defecto del conector). No se modificó contenido productivo por falta de documentación oficial.
- Auditoría global actualizada: `Auditoria_MAN-MIGRACION-INTEGRAL-PDF-DOCX-001.md`.
- La migración de 14 fuentes no está cerrada. Parte VII conserva 231 candidatos por triage; los candidatos automáticos no se tratan como omisiones confirmadas.
- No se ejecutó navegador, prueba física ni Beta; las validaciones visuales siguen pendientes.
- `main` no se modificó; no se hizo merge ni force push.
- Siguiente: continuar con el cotejo de contenido único del PDF consolidado y las partes restantes, priorizando omisiones reales y validación OEM para discrepancias técnicas.


## MAN-CP-MAN-PARTE-III-HARNESS-ROUTING-002 — inicio de migración textual (2026-12-06)
- HEAD de inicio: `4ee46cbac6e10a7a9462bd0d0df77f3af0173489`; rama `redesign/manual-ux-2026-11-30`; `main` intacta.
- Fuente: Parte III, bloques 114 y 122–124; destino M4, «Distribución, tendido y protección del cableado».
- Hallazgos: falta especificar fajillas/sujetadores y completar la condición de que los componentes no queden visibles ni fácilmente accesibles. M4 ya cubre el recorrido original, riesgos físicos y no concentración en un solo panel.
- Backup exacto M4: blob `1b2f52a41fa7363d0f4e1e8e6f424346154a7e60`.
- Auditoría y plan creados. Próximo: cambio acotado a una viñeta y un párrafo; comparar y revisar.


## MAN-CP-MAN-PARTE-III-HARNESS-ROUTING-002 — migración completada (2026-12-06)
- Commit de auditoría/plan: `7f9ba882c8fb1f153a3fcc332d75d70de6617e3d`.
- M4, distribución/tendido del arnés: se especifican fajillas o sujetadores adecuados y que GPS, alimentación, conexiones, relé y botón de pánico no queden visibles ni fácilmente accesibles.
- Backup M4: blob `1b2f52a41fa7363d0f4e1e8e6f424346154a7e60`.
- Diff acotado: una viñeta y un párrafo; comparación PASS; Code Review focalizado PASS.
- No se ejecutó Beta visual.
- Siguiente prioridad: continuar el cotejo de bloques fuente de Parte III y IV con M4/M7, después seguir con las partes V y VI; la matriz de 14 fuentes continúa abierta.


## MAN-CP-MAN-PARTE-III-HARNESS-CONFIG-003 — inicio de migración textual (2026-12-06)
- HEAD de inicio: `815d85be572820ed212b604fbfcfd5d5f52a58e5`; rama `redesign/manual-ux-2026-11-30`; `main` intacta.
- Fuente: Parte III, bloque 106; destino M4, introducción de «Ensamble del arnés».
- Brecha: el párrafo solo enumera relés, botón de pánico y micrófonos; falta hacer explícitos el modelo GPS, las funciones de bloqueo/apertura y los accesorios altavoz y antenas.
- Backup M4: blob `037b06fb830b5264a76cb4562a22b60938ec8ef0`.
- Próximo: sustituir solo el párrafo introductorio, cotejar diff y revisar.


## MAN-CP-MAN-PARTE-III-HARNESS-CONFIG-003 — migración completada (2026-12-06)
- Commit de auditoría/plan: `1543bc44aae312f81ac976e9324514e6d0248571`.
- M4 introduce la definición previa del modelo GPS, funciones de bloqueo/apertura y accesorios (micrófono, altavoz, antenas, botón de pánico) antes del ensamble físico.
- Backup M4: blob `037b06fb830b5264a76cb4562a22b60938ec8ef0`.
- Diff de un párrafo; comparación PASS; Code Review focalizado PASS. Beta visual pendiente.
- Siguiente: continuar triage de los candidatos de Parte III, especialmente los pasos de preparación/desmontaje que aún no tienen cobertura demostrada; después seguir con Parte IV.


## MAN-CP-MAN-PARTE-III-RELAY-MARKING-004 — inicio de migración textual (2026-12-06)
- HEAD de inicio: `3011874fc167b4ffbb39d136b6b308bf8c6287be`; rama `redesign/manual-ux-2026-11-30`; `main` intacta.
- Fuente: Parte III, párrafo 294; destino M7, configuración especial L200 GL 2025.
- M7 ya pide identificar y señalizar las líneas switch/arranque, pero falta el método de marcar un solo conductor, preferentemente pin 30, tras retirar parcialmente el aislante.
- Backup M7: blob `409d3d06c6b680bc30f291d7fa4a3b0b3c36afff`.
- Próximo: añadir una frase acotada sin cambiar el diagrama/topología, revisar diff y Code Review.


## MAN-CP-MAN-PARTE-III-RELAY-MARKING-004 — migración completada (2026-12-06)
- Commit de auditoría/plan: `53d2aaf150fb40a8db60e834efa3721d83d71a6f`.
- M7, configuración especial L200 GL 2025: se añadió la instrucción de retirar parcialmente el aislante y marcar un solo conductor, preferentemente el pin 30, para distinguir líneas switch/arranque.
- Backup M7: blob `409d3d06c6b680bc30f291d7fa4a3b0b3c36afff`.
- Diff de una frase; comparación y Code Review focalizado PASS. Beta visual pendiente.
- Siguiente: continuar el triage de los candidatos restantes de Parte III; resolver solo omisiones verificadas y documentar diferencias técnicas no autorizadas.


## MAN-CP-MIGRATION-BATCH-PART-III-003 — cierre de lote y continuidad (2026-12-06)
- HEAD de implementación verificado: `1e81baf863c90e4be8c4e5837e2a39ad32e3e6d2`; rama `redesign/manual-ux-2026-11-30`; base protegida `main` sin cambios (`9371492ebe968f9b4f6913d1d6f5e319c5e063e9`).
- Migraciones completadas en M4: fajillas/sujetadores adecuados; condición de que GPS, alimentación, conexiones, relé y botón de pánico no queden visibles ni fácilmente accesibles; planificación previa por modelo GPS, funciones y accesorios (micrófono, altavoz, antenas y botón de pánico).
- Migración completada en M7: marcado de un único conductor, preferentemente pin 30, para distinguir líneas switch/arranque en la configuración específica L200 GL 2025.
- Commits de auditoría/inicio: `7f9ba882c8fb1f153a3fcc332d75d70de6617e3d`, `1543bc44aae312f81ac976e9324514e6d0248571`, `53d2aaf150fb40a8db60e834efa3721d83d71a6f`. Commits de implementación: `815d85be572820ed212b604fbfcfd5d5f52a58e5`, `3011874fc167b4ffbb39d136b6b308bf8c6287be`, `1e81baf863c90e4be8c4e5837e2a39ad32e3e6d2`.
- Respaldos exactos M4/M7: `1b2f52a41fa7363d0f4e1e8e6f424346154a7e60`, `037b06fb830b5264a76cb4562a22b60938ec8ef0`, `409d3d06c6b680bc30f291d7fa4a3b0b3c36afff`. Auditorías y planes individuales registrados; diffs acotados y Code Review focalizado PASS.
- HTML5 conformance run `47704071255`: SUCCESS. Pages run `47704070187` y QA visual responsive `47704071335`: en ejecución al registrar este checkpoint; no declarar resultados aún.
- La matriz de las 14 fuentes sigue abierta. Continúa el triage de candidatos de Parte III–VII y el PDF consolidado; las discrepancias técnicas no verificadas permanecen pendientes OEM. No iniciar auditoría visual global antes del cierre textual/gráfico.
- Siguiente: continuar el cotejo de Parte IV/V y los candidatos restantes de Parte III; integrar solo omisiones confirmadas, con prioridad en contenido fuente→módulo.


## MAN-CP-MAN-PARTE-V-PUSHSTART-ACCESS-001 — inicio de migración (2026-12-06)
- HEAD de inicio: `995942e377af0cf87cb110e40c064de89bb0d610`; rama `redesign/manual-ux-2026-11-30`; `main` sin cambios.
- Fuente: Parte V, bloque 3; destino M7, introducción de apagado remoto Push Start.
- Brecha confirmada: falta advertir que el acceso al conector puede requerir desmontar paneles; M5 ya contiene el procedimiento general de desmontaje.
- Backup exacto M7: blob `654329e9450fd770f1ecb6036f846a51c5d38475`.
- Criterio de seguridad: no migrar la prueba genérica de aplicar señal negativa del DOCX; M7 exige esquema OEM y método aprobado.
- Próximo: añadir una sola oración y remitir a M5; validar diff y Code Review.


## MAN-CP-MAN-PARTE-V-PUSHSTART-ACCESS-001 — migración completada (2026-12-06)
- Commit de auditoría/plan: `ca35aac322d6a2e73d3101bc83422ac5363b3fea`.
- M7 advierte que el acceso al conector Push Start puede requerir desmontar paneles interiores y remite a las técnicas de desmontaje/protección de M5.
- Backup M7: blob `654329e9450fd770f1ecb6036f846a51c5d38475`.
- Diff de una oración; comparación PASS; Code Review focalizado PASS. Beta visual pendiente.
- No se migró la prueba genérica de aplicar señal negativa del DOCX; se mantiene el requisito de diagrama OEM y método aprobado.
- Siguiente: continuar el cotejo de Parte V y Parte VI; verificar los detalles de bomba/ignición que ya cuentan con cobertura equivalente o fueron restringidos por seguridad antes de añadir más contenido.


## MAN-CP-MAN-PARTE-IV-CRIMP-TERMINAL-002 — inicio de migración (2026-12-06)
- HEAD de inicio: `a0056b1630fd6d56393f3946afb61420a422d9d9`; rama `redesign/manual-ux-2026-11-30`; `main` intacta.
- Fuente: Parte IV, párrafo 107; destino M4, «Técnicas para remachar».
- M4 ya explica entrelazar/peinar las hebras al unir dos conductores; falta advertir que no deben cortarse para forzar el ajuste.
- Backup M4: blob `f50d296ecfc5500c8b4bfd3b29784e28b5710185`.
- Criterio: terminal apto para la cantidad y calibre de conductores; no migrar la configuración de colores/pines 85/30 por falta de contexto universal.
- Próximo: añadir una oración condicionada y revisar diff.


## MAN-CP-MAN-PARTE-IV-CRIMP-TERMINAL-002 — migración completada (2026-12-06)
- Commit de auditoría/plan: `df7e4f076a0d2641a7f47776366b3e5f96824f26`.
- M4 indica no cortar hebras para forzar dos conductores en un terminal y exige que este sea apto para la cantidad y calibre; si no caben sin forzar, usar conexión aprobada alternativa.
- Backup M4: blob `f50d296ecfc5500c8b4bfd3b29784e28b5710185`.
- Diff de una oración; comparación PASS; Code Review focalizado PASS. Beta visual pendiente.
- No se migró la asignación de cables blanco/café a pines 85/30 por ser una configuración específica sin contexto suficiente para generalizar.
- Siguiente: continuar Parte IV/V con los candidatos restantes, y después completar el triage de Parte VI y el PDF consolidado.


## MAN-CP-MAN-PARTE-VI-MOTO-CDI-AC-001 — inicio de migración (2026-12-06)
- HEAD de inicio: `e5b25dd60985ed5ee8209abd15bb32e9a3daab19`; rama `redesign/manual-ux-2026-11-30`; base protegida `main` sin cambios.
- Fuente: Parte VI, párrafos 3–5; destino M7, apartado de señal CDI/ahogador.
- M7 ya contempla el riesgo de apagado accidental y el uso de interfaz validada; falta explicar que ciertas señales CDI–bobina pueden ser AC/pulsantes y variar con RPM.
- Backup M7: blob `e5d6dcbb1d7c6c84c4e3a210d36791a56e2db57d`.
- Criterio: no migrar un método universal de corte ni asignación de pines; advertir sobre compatibilidad eléctrica y procedimiento OEM.
- Próximo: añadir advertencia contextual y revisar diff.


## MAN-CP-MAN-PARTE-VI-MOTO-CDI-AC-001 — migración completada (2026-12-06)
- Commit de auditoría/plan: `93d5fd4d9bffd467606de5400e26b5987d57c831`.
- M7 advierte que algunas señales CDI–bobina de alta son AC pulsantes y varían con RPM; no tratarlas como DC constante ni usar interfaz genérica sin verificar compatibilidad con documentación del modelo.
- Backup M7: blob `e5d6dcbb1d7c6c84c4e3a210d36791a56e2db57d`.
- Diff de un párrafo; comparación PASS; Code Review focalizado PASS. Beta visual pendiente.
- Siguiente: revisar las restantes fuentes de Parte VI y luego los candidatos del PDF consolidado; mantener la revisión visual global en espera del cierre de migración.


## MAN-CP-MIGRATION-CURRENT-2026-12-06 — estado consolidado y continuidad
- HEAD verificado: `8c6b8ae96066e85ecce25cadf99165b10ba31336` en `redesign/manual-ux-2026-11-30`; `main` protegida permanece en `9371492ebe968f9b4f6913d1d6f5e319c5e063e9` (sin modificaciones).
- Migración más reciente: Parte VI, párrafos 3–5 → M7, advertencia de que ciertas señales CDI–bobina de alta pueden ser AC pulsantes y variar con RPM. Commit de auditoría/plan `93d5fd4d9bffd467606de5400e26b5987d57c831`; implementación `8c6b8ae96066e85ecce25cadf99165b10ba31336`; backup M7 blob `e5d6dcbb1d7c6c84c4e3a210d36791a56e2db57d`.
- Revisión del párrafo Parte VI sobre señal IGN: cobertura equivalente ya existe en M7 (la entrada IGN del GPS debe ser independiente del circuito interrumpido); no duplicar.
- Revisión de antena/periféricos Parte V: cobertura ya existe entre M8 y M9; no duplicar.
- Migraciones textuales previas: M4 fajillas/discreción/planificación del arnés; M7 marcado del conductor en caso L200 GL 2025; M7 acceso a conector Push Start y referencia a M5; M4 conservación de hebras al remachar.
- Checkpoint previo contenía registros históricos de inicio/implementación, pero no identificaba el HEAD actual; este registro consolida el punto de continuación.
- Pruebas del commit `8c6b8ae96066e85ecce25cadf99165b10ba31336`: HTML5, QA visual responsive y Pages en ejecución al actualizar este checkpoint; no declarar resultados hasta su cierre. Beta visual de las migraciones anteriores sigue pendiente.
- Siguiente prioridad: completar triage de los párrafos restantes de Parte VI (incluyendo restricciones de vehículos, procedimiento de apertura y conexiones), luego Parte VII y PDF consolidado; migrar solo brechas confirmadas y no duplicar contenido ya cubierto.


## MAN-CP-PARTE-VI-TRIAGE-CLOSE-2026-12-06
- HEAD antes de registro: `d2804685c079f507940ba33dcd0ef05faf86c23a`; `main` protegida en `9371492ebe968f9b4f6913d1d6f5e319c5e063e9` (sin cambios).
- Parte VI: triage textual de contenido restante cerrado. Cobertura confirmada de IGN independiente, señales de apertura, pruebas, antenas y micrófono; no se duplican apartados existentes.
- No se migraron procedimientos de forzar pestillos/desconectar sensores ni pruebas invasivas con lámpara incandescente; M7 mantiene procedimientos OEM y no invasivos.
- La brecha CDI AC/pulsante se integró en M7 mediante commit `8c6b8ae96066e85ecce25cadf99165b10ba31336`; checkpoint de estado anterior `d2804685c079f507940ba33dcd0ef05faf86c23a`.
- Pendiente: gráficos y Beta de Parte VI; seguir con triage Parte VII y PDF consolidado.


## MAN-CP-PARTE-VII-CRIMP-DECISION-2026-12-06
- HEAD de inicio del registro: `58cb9b242769a7d78222055b14588fb0fe3d12ba`; rama `redesign/manual-ux-2026-11-30`; `main` no modificada.
- Discrepancia «cola de rata» de Parte VII resuelta: no migrar como alternativa general, por falta de especificación de retención mecánica, alivio de tensión y resistencia a vibración automotriz.
- M2 ya cubre sensor de combustible con compatibilidad condicionada y documentación específica; no crear método único.
- Las pruebas con lámpara incandescente y los cortes BCM no se migran como instrucciones universales; requieren método OEM y evaluación del circuito.
- Continúa abierta la revisión de candidatos restantes de Parte VII y PDF consolidado.


## MAN-CP-MAN-PDF-PANEL-REASSEMBLY-001 — inicio de migración (2026-12-06)
- HEAD de inicio: `78462d4fa057cad8d811778a8fd888a24d256fbb`; rama `redesign/manual-ux-2026-11-30`; `main` sin cambios.
- Fuente: PDF consolidado, bloque de paridad 548; destino M6, panel 6.2.
- Brecha: M6 contiene desmontaje, pero no checklist de reinstalación de paneles/fijaciones/conectores.
- Backup M6: blob `6c9104e99cd06d92386bca2686b8bd5415f2d28c`.
- Alcance: añadir checklist compacto sin renumerar acordeones; limpieza remite a 6.4.
- Próximo: implementar y revisar diff.


## MAN-CP-MAN-PDF-PANEL-REASSEMBLY-001 — migración completada (2026-12-06)
- Commit de auditoría/plan: `9606762bc3ba06a217d9e3ebbfeb3260b635e102`.
- M6 §6.2 incluye ahora checklist de reinstalación de paneles y componentes: fijaciones, tornillos, alineación, clips, arnés, conectores y daños visibles; limpieza remite a 6.4.
- Backup M6: blob `6c9104e99cd06d92386bca2686b8bd5415f2d28c`.
- Diff de un bloque compacto; comparación PASS; Code Review focalizado PASS. Beta visual pendiente.
- Próximo: continuar cotejo del PDF consolidado con M3/M4/M7/M8/M9; priorizar brechas de checklist de entrega y pruebas con monitoreo que no estén ya cubiertas.


## MAN-CP-PDF-TRIAGE-2026-12-06
- HEAD de implementación: `6dbbb2402759d29e76523ca6841b59cdc9df2f08`; `main` protegida permanece en `9371492ebe968f9b4f6913d1d6f5e319c5e063e9`.
- PDF consolidado: bloque 548 confirmado como omisión y migrado a M6 §6.2 (reinstalación de paneles). Bloques 531/558, 580, 616/642 tienen cobertura equivalente en M4/M6/M8.
- Se excluyen como instrucciones universales los cortes BCM, intervenciones de bobina sin procedimiento de modelo y pruebas con lámpara incandescente en líneas electrónicas.
- Implementación M6 commit `6dbbb2402759d29e76523ca6841b59cdc9df2f08`; backup blob `6c9104e99cd06d92386bca2686b8bd5415f2d28c`.
- HTML5, QA responsive y Pages para el commit de implementación están en ejecución al registrar este checkpoint.
- Siguiente: continuar triage de candidatos PDF de menor puntuación/longitud y candidatos restantes Parte VII; luego cotejo gráfico de 14 fuentes.


## MAN-CP-MAN-PARTE-VII-RELAY-CHATTER-001 — inicio de migración (2026-12-06)
- HEAD de inicio de tarea: `07c360700d0d246dfc70531bf154cd637aad9a25`; rama `redesign/manual-ux-2026-11-30`; `main` protegida permanece en `9371492ebe968f9b4f6913d1d6f5e319c5e063e9`.
- Fuente: Parte VII, bloques 509–521; destino M7 §7.1.
- Omisión confirmada: diagnóstico de zumbido/vibración del relé por ciclo repetitivo de activación y desactivación cuando la bobina depende del circuito conmutado.
- Auditoría: `Auditoria_MAN-PARTE-VII-RELAY-CHATTER-001.md`; plan: `Plan_MAN-PARTE-VII-RELAY-CHATTER-001.md`.
- Backup M7: blob `26dad755f40d03a6dba967e23123c6d09deea433`.
- Alcance: añadir diagnóstico y criterios de verificación; no prescribir inversión universal de terminales ni cambiar topologías existentes.
- Próximo: implementar el bloque, comparar con el respaldo y realizar Code Review focalizado.


## MAN-CP-MAN-PARTE-VII-RELAY-CHATTER-001 — migración completada (2026-12-06)
- HEAD de implementación: `63973e5c3e0af8fa024ff0a49a2a563cb90ac96a`; commit de auditoría/plan: `f1b542d79e947bbdd43dd8418ed71b902dc9b729` / `a2669fd7c7ca75557ab28915e44f149818a6477a`.
- M7 §7.1 incorpora diagnóstico de zumbido/vibración del relé por ciclo repetitivo de alimentación de bobina, revisión condicionada al diagrama y verificación de funcionamiento estable.
- Backup M7: blob `26dad755f40d03a6dba967e23123c6d09deea433`; comparación exacta PASS al retirar el bloque agregado.
- Code Review focalizado PASS. Beta visual/práctica pendiente; no se declara validación de navegador ni prueba física.
- Siguiente: continuar triage de los bloques restantes de Parte VII, priorizando los grupos de diagnóstico de fallas 471–521 y verificando cada instrucción frente a M7/M8 antes de migrar.


## MAN-CP-MAN-PARTE-VII-NOSTART-FUSE-001 — inicio de migración (2026-12-06)
- HEAD documental de inicio: `c06c193b93c0b89bb2cd960132f9c1d996b93008`; rama `redesign/manual-ux-2026-11-30`; `main` permanece en `9371492ebe968f9b4f6913d1d6f5e319c5e063e9`.
- Fuente: Parte VII, bloques 479–508; destino M7 §7.1. M8 mantiene el triage y remite al procedimiento autorizado.
- Brecha: falta el diagnóstico técnico de no arranque posterior a intervenir ignición/bomba y la comprobación segura de fusibles.
- Auditoría: `Auditoria_MAN-PARTE-VII-NOSTART-FUSE-001.md`; plan: `Plan_MAN-PARTE-VII-NOSTART-FUSE-001.md`; registro: `Tareas_activas_37.md`.
- No recomendar desconexión de batería; no medir continuidad con circuito energizado; no puentear ni sobredimensionar fusibles.
- Próximo: respaldar M7, implementar el diagnóstico acotado y revisar el diff.


## MAN-CP-MAN-PARTE-VII-NOSTART-FUSE-001 — migración completada (2026-12-06)
- HEAD de implementación: `6bc518aee963177ae0fe6ef250ccc9572fe66748`; auditoría/plan: `ba98d0aea49cc6594376e9d8f9672cf6e6690c4e` / `964e603890edb6d918f81c8e962927ba1556c0ad`.
- M7 §7.1 incorpora diagnóstico de no arranque posterior al bloqueo, comprobación de fusibles y criterios de sustitución segura. M8 no se modificó.
- Backup M7: blob `df0916fce3ed9a38f902ef6c59b94377065e93a4`; comparación exacta PASS al retirar el bloque agregado.
- Code Review focalizado PASS. Beta visual/práctica pendiente; no se declara prueba física ni QA de navegador.
- Siguiente: continuar el triage de Parte VII, en particular los bloques 471–521 restantes y grupos de periféricos/diagnóstico; cotejar cada grupo con M2/M4/M7/M8 antes de decidir migración.


## MAN-CP-MAN-PARTE-VII-BATTERY-IGN-TRIAL-001 — inicio de migración (2026-12-06)
- HEAD documental de inicio: `8c4cce9bb0c0f3f9f1f12ba64aae500132b6d577`; rama `redesign/manual-ux-2026-11-30`; `main` protegida sin cambios.
- Fuente: Parte VII, bloques 706–720; destino M8 §8.4.4. El resto del diagnóstico de consumo parasitario ya está cubierto en M8 §8.4.
- Brecha: falta documentar la prueba temporal y opcional de alimentar el GPS desde ignición verificada, con coordinación de Monitoreo y restauración de funciones.
- Auditoría/plan: `Auditoria_MAN-PARTE-VII-BATTERY-IGN-TRIAL-001.md` / `Plan_MAN-PARTE-VII-BATTERY-IGN-TRIAL-001.md`.
- Backup M8: blob `8e2760edec760546ff3ef772affdaad57bae9bb1`.
- Próximo: implementar el bloque sin instrucciones de conexión física y sin cambiar configuración permanente por defecto.


## MAN-CP-MAN-PARTE-VII-BATTERY-IGN-TRIAL-001 — migración completada (2026-12-06)
- HEAD de implementación: `0d635eb5bc6bc2b39f7637848b1aecda61611eb4`; auditoría/plan: `ae8a06e0bb7ba530591dafcbf67a003e6853f8ea` / `55f2626f5a62af9c346b232fe40e9ce8c97ed067`.
- M8 §8.4.4 incorpora prueba temporal y autorizada de alimentación por ignición, coordinación con Monitoreo, efectos sobre funciones de estacionamiento/alertas y restauración final.
- Backup M8: blob `8e2760edec760546ff3ef772affdaad57bae9bb1`; comparación exacta PASS al retirar el bloque agregado.
- Code Review focalizado PASS. Beta visual/práctica pendiente; no se declara prueba física ni QA de navegador.
- Siguiente: continuar triage de los bloques de Parte VII sobre diagnóstico de descarga de batería y periféricos, separando cobertura existente, omisiones reales y recomendaciones incompatibles con las normas del manual.


## MAN-CP-MAN-PARTE-VII-DIAGNOSTIC-TRIAGE-002 — conciliación de bloques 522–808 (2026-12-06)
- HEAD al iniciar este registro: rama `redesign/manual-ux-2026-11-30`; `main` permanece en `9371492ebe968f9b4f6913d1d6f5e319c5e063e9`.
- Se cotejaron bloques 522–808 de Parte VII contra M2/M4/M7/M8. La cobertura de periféricos, no arranque, movimiento con vehículo apagado y descarga de batería se encuentra mayoritariamente integrada.
- Brechas ya migradas: zumbido del relé → M7 (`6bc518aee963177ae0fe6ef250ccc9572fe66748`); diagnóstico de fusibles/no arranque → M7 (`6bc518aee963177ae0fe6ef250ccc9572fe66748`); prueba temporal por ignición → M8 (`0d635eb5bc6bc2b39f7637848b1aecda61611eb4`).
- No se generalizan los casos específicos de cable blanco/café/pin 85; quedan pendientes de cotejo por modelo. La paridad gráfica continúa pendiente.
- Se documentó que el criterio ±0,60 mA no debe usarse como umbral universal y que la prueba de batería aislada 24–48 h no se aplica automáticamente en el vehículo.
- Auditoría actualizada: `Auditoria_MAN-PARIDAD-PARTE-VII-001.md`; registro de tarea: `Tareas_activas_37.md`.
- Siguiente: continuar el triage restante de Parte VII y luego cotejo gráfico de las fuentes; no iniciar rediseño visual global todavía.


## MAN-CP-MAN-PARTE-VII-PARKING-AREA-CLEANUP-001 — inicio de migración (2026-12-06)
- HEAD de inicio: `f2c1c3874c930ff040231f0fc58c83685516b2e5`; rama `redesign/manual-ux-2026-11-30`.
- `main` protegida verificada en `9371492ebe968f9b4f6913d1d6f5e319c5e063e9`; no se modifica.
- Fuente: Parte VII, párrafos 536–539. Destino: M4 §4.4.5.
- Omisión confirmada: la limpieza de M4 contempla residuos dentro del vehículo, pero no exige expresamente revisar el área donde estuvo estacionado y retirar restos de cable.
- Auditoría: `Auditoria_MAN-PARTE-VII-PARKING-AREA-CLEANUP-001.md`; plan: `Plan_MAN-PARTE-VII-PARKING-AREA-CLEANUP-001.md`.
- Backup exacto de M4: blob `fbe99e9e3eb87f7a5a662ad5a803ae8bd4cbf1c2`.
- Alcance: añadir un único punto de limpieza exterior; no alterar procedimientos eléctricos ni duplicar la limpieza interior.
- Próximo: implementar el punto en M4 §4.4.5, comparar contra el respaldo y realizar Code Review focalizado.


## MAN-CP-MAN-PARTE-VII-PARKING-AREA-CLEANUP-001 — migración completada (2026-12-06)
- M4 §4.4.5 incorpora la revisión del área donde estuvo estacionado el vehículo y la retirada de recortes/restos de cable.
- Commit de implementación: `03a4fd57398948f9e80a6e35375fdfddea5ebb83`.
- Backup exacto M4: blob `fbe99e9e3eb87f7a5a662ad5a803ae8bd4cbf1c2`; diff: una línea agregada, ninguna eliminada.
- Code Review focalizado PASS; no se modificaron procedimientos eléctricos ni la limpieza interior.
- Beta visual/operativa pendiente; no se declara validación de navegador ni prueba de campo.
- Siguiente: continuar con la siguiente omisión confirmada de Parte VII/PDF consolidado y mantener aplazada la auditoría visual global.


## MAN-CP-MAN-PARTE-VII-GPS-STARTUP-001 — inicio de migración (2026-12-06)
- HEAD de inicio: `03a4fd57398948f9e80a6e35375fdfddea5ebb83`; rama `redesign/manual-ux-2026-11-30`.
- `main` protegida verificada en `9371492ebe968f9b4f6913d1d6f5e319c5e063e9`; no se modifica.
- Fuente: Parte VII, párrafos 264–279. Destino: M4 §4.4.2.
- Cobertura parcial: el módulo ya exige verificar indicadores por modelo y no usar secuencias universales, pero falta expresar que se debe esperar el inicio y la comunicación antes de continuar con las pruebas.
- Auditoría: `Auditoria_MAN-PARTE-VII-GPS-STARTUP-001.md`; plan: `Plan_MAN-PARTE-VII-GPS-STARTUP-001.md`.
- Backup exacto M4: blob `ecf9d1bebfe1d6174adccc27e981295a891fc3d3`.
- Límite: no generalizar los estados LED ni la instrucción de no encender el vehículo; no recomendar desconectar la batería.
- Próximo: añadir el párrafo de puesta en marcha en M4 §4.4.2, revisar el diff y realizar Code Review focalizado.

## Trazabilidad de MAN-PARTE-VII-PARKING-AREA-CLEANUP-001
- Commit de implementación confirmado: `03a4fd57398948f9e80a6e35375fdfddea5ebb83`.
- Auditoría, plan y registro de tareas vinculados a ese commit; Beta visual/operativa continúa pendiente.


## MAN-CP-MAN-PARTE-VII-GPS-STARTUP-001 — migración completada (2026-12-06)
- Commit de auditoría/plan: `aebc68a69ae23fa99ce7e6866a3e9d63fb0aba79`.
- M4 §4.4.2 incorpora la puesta en marcha posterior a conectar el arnés: conector asegurado, espera de inicio/comunicación y derivación de estados anormales a M8/Monitoreo.
- Commit de implementación: `967e12dcde21b4acd4ab3d4726b74efcef181ae0`.
- Backup exacto M4: blob `ecf9d1bebfe1d6174adccc27e981295a891fc3d3`; diff: un párrafo agregado, ninguna eliminación.
- Code Review focalizado PASS. La conexión con vehículo apagado se condiciona al procedimiento del modelo; no se generalizan los colores LED ni se recomienda desconectar la batería.
- Beta visual pendiente; no se declara validación de navegador ni prueba de campo.
- Siguiente: continuar el triage de contenido faltante de Parte VII y del PDF consolidado.


## MAN-CP-MAN-PDF-BLOCK-ACTIVE-LOCK-001 — inicio de migración (2026-12-06)
- HEAD de inicio: `967e12dcde21b4acd4ab3d4726b74efcef181ae0`; rama `redesign/manual-ux-2026-11-30`.
- `main` protegida verificada en `9371492ebe968f9b4f6913d1d6f5e319c5e063e9`; no se modifica.
- Fuente: PDF consolidado, bloque de paridad 627. Destino: M8 §8.1.2.
- Cobertura parcial: la fila actual ya remite a Monitoreo para confirmar el bloqueo, pero falta el contexto de solicitudes vigentes de usuarios autorizados o terceros autorizados conforme al servicio.
- Auditoría: `Auditoria_MAN-PDF-BLOCK-ACTIVE-LOCK-001.md`; plan: `Plan_MAN-PDF-BLOCK-ACTIVE-LOCK-001.md`.
- Backup exacto M8: blob `d32b7f544d775282aff73e0fb0d567f96d801e5a`.
- Próximo: ampliar solo la celda existente; no instruir a eludir el bloqueo ni intervenir relés/fusibles durante el triage.

## Trazabilidad de MAN-PARTE-VII-GPS-STARTUP-001
- Commit de implementación confirmado: `967e12dcde21b4acd4ab3d4726b74efcef181ae0`.
- HTML5 conformance run `47707652312`: success; QA visual responsive run `47707652342`: en ejecución.


## MAN-CP-MAN-PDF-BLOCK-ACTIVE-LOCK-001 — migración completada (2026-12-06)
- Commit de auditoría/plan: `70b889fa72e038d8e76f10b57912dc2deb0999b7`.
- M8 §8.1.2 amplía la fila «Vehículo no enciende después de activar el bloqueo» con el contexto de solicitudes vigentes de usuarios o terceros autorizados según el servicio.
- Commit de implementación: `d3147433f112b90d6c2f90c0ddeaaa9f0a5d8220`.
- Backup exacto M8: blob `d32b7f544d775282aff73e0fb0d567f96d801e5a`; diff: una celda modificada, sin filas agregadas/eliminadas.
- Code Review focalizado PASS; se mantiene la consulta a Monitoreo y la prohibición de modificar relés/fusibles durante el triage.
- Beta de tabla móvil/escritorio pendiente.
- Siguiente: continuar con el siguiente candidato de omisión confirmado del PDF consolidado y verificar cobertura antes de modificar.


## MAN-CP-MAN-PARTE-VII-FUSE-FORMATS-001 — inicio de migración (2026-12-06)
- HEAD de inicio: `6d99740d90377e58338dde17261284bbb8ca301b`; rama `redesign/manual-ux-2026-11-30`.
- `main` protegida verificada en `9371492ebe968f9b4f6913d1d6f5e319c5e063e9`; no se modifica.
- Fuente: Parte VII, imagen 23 / párrafo 838. Destino: M7, sección de localización documental de fusibles.
- Omisión confirmada: M7 no enumera los formatos físicos comunes de fusibles que aparecen en la fuente.
- Auditoría: `Auditoria_MAN-PARTE-VII-FUSE-FORMATS-001.md`; plan: `Plan_MAN-PARTE-VII-FUSE-FORMATS-001.md`.
- Backup exacto M7: blob `a10c1cdd7c96551f43e013beae98ad637981a3c9`.
- Límite: no migrar la tabla de colores/amperajes y cargas protegidas de la imagen 22 como regla universal.
- Próximo: añadir la lista textual de formatos y la advertencia de compatibilidad; comparar el diff y realizar Code Review.

## MAN-DOCX-MEDIA-CROSSCHECK-001 — estado de medios (2026-12-06)
- 221 imágenes únicas Word cotejadas contra 170 recursos gráficos actuales.
- 18 coincidencias exactas SHA-256; 133 coincidencias perceptuales preliminares (incluyen las exactas); 88 candidatos sin coincidencia cercana.
- Los 88 candidatos no son omisiones confirmadas: requieren revisión visual/contextual por lotes.
- Lote A: Parte VII y Parte VI. No eliminar ni reemplazar recursos existentes durante el cotejo.

## Trazabilidad MAN-PDF-BLOCK-ACTIVE-LOCK-001
- Commit de implementación confirmado: `6d99740d90377e58338dde17261284bbb8ca301b`.
- HTML5 conformance run `47707958293`: success; QA visual responsive run `47707958348`: en ejecución.


## MAN-CP-MAN-PARTE-VII-FUSE-FORMATS-001 — migración completada (2026-12-06)
- M7 enumera los siete formatos físicos de fusibles y exige confirmar formato, amperaje y especificación OEM.
- No se incorporó la tabla de colores/amperajes y cargas protegidas de la imagen 22.
- Commits de implementación: `f1374f98d475370a39e2f7f198b66e2e134fc611` y `bfa45b632714221fcd2bbb4db4f44107542c41bf`.
- Backup exacto M7: blob `a10c1cdd7c96551f43e013beae98ad637981a3c9`; diff aditivo, sin eliminaciones.
- Code Review focalizado PASS; Beta de lectura móvil/escritorio pendiente.
- Siguiente: continuar el cotejo visual del lote A de medios Word (Partes VII y VI), sin declarar los candidatos perceptuales como omisiones automáticas.


## MAN-CP-MAN-PARTE-VII-FUSE-TEST-001 — inicio de migración (2026-12-06)
- HEAD de inicio: `d3147433f112b90d6c2f90c0ddeaaa9f0a5d8220`; rama `redesign/manual-ux-2026-11-30`.
- `main` protegida verificada en `9371492ebe968f9b4f6913d1d6f5e319c5e063e9`; no se modifica.
- Fuente: Parte VII, imágenes 20–21. Destino: M7, sección de fusibles.
- Omisión confirmada: falta el procedimiento de inspección visual y comprobación de un fusible sospechoso.
- Auditoría: `Auditoria_MAN-PARTE-VII-FUSE-TEST-001.md`; plan: `Plan_MAN-PARTE-VII-FUSE-TEST-001.md`.
- Backup exacto M7: blob `251ffadde407ea560697b24523063f422dd03d8d`.
- Límites: no universalizar llave/tierra/indicador de prueba; continuidad solo con circuito desenergizado según OEM; no desconectar batería como paso general; no aumentar amperaje ni puentear.
- Próximo: añadir la subsección y verificar el diff.


## MAN-CP-MAN-PARTE-VII-FUSE-TEST-001 — migración completada (2026-12-06)
- M7 incluye inspección visual, uso condicionado de probador/multímetro y sustitución por el mismo formato/capacidad OEM.
- No se universalizaron posición de llave, tierra de referencia ni patrón de iluminación de un extremo.
- Commit de implementación: pendiente de publicación en este registro.
- Backup exacto M7: blob `251ffadde407ea560697b24523063f422dd03d8d`; diff aditivo, sin eliminaciones.
- Code Review focalizado PASS; Beta de lectura móvil/escritorio pendiente.
- Siguiente: continuar el cotejo visual del lote A de medios Word (Partes VII y VI).


## MAN-CP-MAN-PARTE-VII-FUSE-TEST-001 — ampliación de seguridad (2026-12-06)
- Se precisa apagar el vehículo antes de retirar/sustituir el fusible.
- Antes de volver a encender, revisar cableado y conexiones intervenidas; si el fusible nuevo vuelve a fundirse, suspender pruebas y localizar la causa.
- No se recomienda desconectar la batería como paso general.
- Backup de esta revisión M7: blob `71f4faf579ea1e4a789f5513795b0a1193e03f6c`; la corrección se limita al paso de inspección y al paso de verificación antes de reiniciar.

## Trazabilidad MAN-PARTE-VII-FUSE-FORMATS-001
- Commit de implementación confirmado: `d3147433f112b90d6c2f90c0ddeaaa9f0a5d8220` (HTML5 conformance PASS; QA visual responsive run `47708996131` en ejecución al último chequeo).


## MAN-CP-MAN-PARTE-VII-MEDIA-TRIAGE-001 — lote A1 (2026-12-06)
- 20 imágenes fuente de Parte VII revisadas y clasificadas.
- La información de imágenes 20–21 y 23 ya se migró en texto a M7; imagen 22 se excluye como tabla universal; LED/sensor combustible requieren validación de modelo y la instrucción de ocultar el micrófono queda pendiente de privacidad/aviso.
- Auditoría: `Auditoria_MAN-PARTE-VII-MEDIA-TRIAGE-001.md`; plan: `Plan_MAN-PARTE-VII-MEDIA-TRIAGE-001.md`.
- Siguiente: Parte VI, lote A2 (21 candidatos); no declarar cerrada la integración visual.


## MAN-CP-MAN-DOCX-MEDIA-CROSSCHECK-001 — clasificación inicial completada (2026-12-06)
- 221 imágenes únicas fuente comparadas con 170 recursos gráficos actuales.
- 18 coincidencias exactas SHA-256; 133 coincidencias perceptuales; 88 candidatos sin coincidencia cercana.
- Los 88 candidatos fueron revisados y clasificados por fuente; seis pares atípicos se inspeccionaron visualmente y se confirmaron equivalentes tras diferencias de compresión/recorte.
- No se integraron imágenes duplicadas ni se eliminaron recursos. Se documentaron los casos pendientes de privacidad/modelo y las figuras cuyo contenido ya está representado.
- Auditoría: `Auditoria_MAN-DOCX-MEDIA-CROSSCHECK-001.md`; plan: `Plan_MAN-DOCX-MEDIA-CROSSCHECK-001.md`.
- Siguiente: continuar el triage textual del PDF consolidado, empezando por el siguiente lote de bloques con baja cobertura.


## MAN-CP-MAN-PDF-GV50LAU-VALIDATION-001 — validación pendiente (2026-12-06)
- HEAD de análisis: `abf9779a9b51d9be6d32a3ded98e265d8261477e`; rama `redesign/manual-ux-2026-11-30`.
- `main` protegida: `9371492ebe968f9b4f6913d1d6f5e319c5e063e9`; sin cambios.
- Fuente: PDF consolidado, bloques 54–56.
- M2 no incluye GV50LAU y no se encontraron referencias en M1–M12.
- Backup M2: blob `37059a661acf464fc40e4b36cdc355880615243a`.
- No migrar pinout ni orden de conexión hasta confirmar vigencia, variante exacta y ficha OEM.
- Auditoría y plan: `Auditoria_MAN-PDF-GV50LAU-VALIDATION-001.md` y `Plan_MAN-PDF-GV50LAU-VALIDATION-001.md`.
- El triage del resto de candidatos continúa.


## MAN-CP-MAN-PARTE-VII-TRIAGE-BATCH-001 — primer lote textual (2026-12-06)
- 60/231 candidatos de Parte VII revisados, priorizados por menor similitud automática.
- 59 cubiertos o migrados en M1–M9; bloque 9 retenido por privacidad/aviso (micrófono oculto).
- Bloque 564 ya migrado a M8 §8.1.2 en commit `6d99740d90377e58338dde17261284bbb8ca301b`.
- Auditoría: `Auditoria_MAN-PARIDAD-PARTE-VII-001.md`; plan: `Plan_MAN-PARIDAD-PARTE-VII-001.md`.
- Siguiente: candidatos 61–120; continuar sin duplicar contenido ni generalizar secuencias/modelos.


## MAN-CP-MAN-PARTE-VII-TRIAGE-BATCH-001 — lote 2 (2026-12-06)
- Candidatos 61–120 revisados; 60/60 tienen cobertura equivalente o son encabezados/acciones ya integradas.
- Acumulado: 120/231; 119 cubiertos/migrados y 1 retenido por privacidad (micrófono oculto); 111 pendientes.
- Auditoría: `Auditoria_MAN-PARIDAD-PARTE-VII-001.md`; plan: `Plan_MAN-PARIDAD-PARTE-VII-001.md`.
- Próximo: candidatos 121–180.


## MAN-CP-MAN-PARTE-VII-TRIAGE-BATCH-001 — lote 3 (2026-12-06)
- Candidatos 121–180 revisados; 60/60 tienen cobertura equivalente en M1–M12.
- Acumulado: 180/231; 179 cubiertos/migrados y 1 retenido por privacidad; 51 pendientes.
- Auditoría: `Auditoria_MAN-PARIDAD-PARTE-VII-001.md`; plan: `Plan_MAN-PARIDAD-PARTE-VII-001.md`.
- Próximo: candidatos 181–231.


## MAN-CP-MAN-PARTE-VII-TRIAGE-BATCH-001 — cierre (2026-12-06)
- 231/231 candidatos textuales de Parte VII revisados.
- 230 cubiertos/migrados o clasificados como específicos/no universales; 1 retenido por privacidad/aviso (micrófono oculto).
- Auditoría: `Auditoria_MAN-PARIDAD-PARTE-VII-001.md`; plan: `Plan_MAN-PARIDAD-PARTE-VII-001.md`.
- Siguiente prioridad: triage de otras fuentes Word y del PDF consolidado; el candidato GV50LAU sigue pendiente de confirmación operativa/OEM.


## MAN-CP-MAN-PARIDAD-PARTE-I-001 — cierre de triage (2026-12-06)
- 52/52 candidatos vigentes de Parte I revisados; el total anterior de 53 era de una extracción previa y se corrige.
- 1 omisión confirmada (Datos de instalación) ya migrada a M10; 48 candidatos cubiertos o no técnicos.
- 2 validaciones abiertas: GV50Lau/GV50LAU vs GV58LAU y explicación del diodo LED interno de probadores digitales.
- Auditoría: `Auditoria_MAN-PARIDAD-PARTE-I-001.md`; plan: `Plan_MAN-PARIDAD-PARTE-I-001.md`.
- Siguiente prioridad: continuar triage de Parte III y resolver en paralelo las validaciones técnicas sin generalizar pinouts.


## MAN-CP-MAN-PART-I-DIGITAL-TESTER-LED-VALIDATION-001 — validación pendiente (2026-12-06)
- Fuente: Parte I, bloque 172.
- La afirmación sobre polarización/retorno por el diodo LED depende del circuito interno del probador; M5 no la generaliza.
- No migrar sin marca/modelo y ficha técnica del instrumento.
- Auditoría y plan: `Auditoria_MAN-PART-I-DIGITAL-TESTER-LED-VALIDATION-001.md` y `Plan_MAN-PART-I-DIGITAL-TESTER-LED-VALIDATION-001.md`.
- El triage de otras partes continúa.


## MAN-CP-MAN-PARTE-III-M6-DISASSEMBLY-001 — inicio de implementación (2026-12-06)
- HEAD auditado: `89f906966e5e0b827c7e98aaefda6db20958d836`; rama `redesign/manual-ux-2026-11-30`; `main` protegida.
- Fuente: Parte III, párrafos 175–177; candidatos 92–94. Destino M6 §§6.2 y 6.5.
- Respaldo exacto M6: blob `a5fc86155170e2c22e2f5e6087f539d6146df82d`.
- Omisiones: localización de tapas/fijaciones alrededor de manijas y portavasos; registro de orientación/posición de piezas; fotografías de paneles, clips y tornillos.
- Párrafo 172: sugerencia de lubricante en aerosol en conflicto con la prohibición vigente de lubricantes genéricos; no generalizar.
- Auditoría: `Auditoria_MAN-PARTE-III-M6-DISASSEMBLY-001.md`; plan: `Plan_MAN-PARTE-III-M6-DISASSEMBLY-001.md`.
- Próximo: aplicar únicamente las dos ampliaciones textuales, comparar contra backup y realizar Code Review focalizado.


## MAN-CP-MAN-PARTE-III-M6-DISASSEMBLY-001 — implementación completada (2026-12-06)
- HEAD documental de inicio: `b2d44d76d6f7e95debb7bf8b83b56742da7efb33`; rama `redesign/manual-ux-2026-11-30`; `main` protegida sin cambios.
- M6 §6.2: ejemplos de fijaciones alrededor de manijas, portavasos y accesorios; uso de desarmador condicionado al diseño de la tapa.
- M6 §6.5: conservar orientación/posición y tomar fotografías de paneles, clips y tornillos cuando sea necesario.
- Backup exacto M6: blob `a5fc86155170e2c22e2f5e6087f539d6146df82d`.
- Diff: dos reemplazos de texto; estructura HTML, estilos, imágenes y scripts sin cambios.
- Code Review focalizado: PASS. No se recomienda lubricante genérico.
- Beta visual móvil/escritorio pendiente.
- Auditoría: `Auditoria_MAN-PARTE-III-M6-DISASSEMBLY-001.md`; plan: `Plan_MAN-PARTE-III-M6-DISASSEMBLY-001.md`.
- Siguiente: continuar el triage textual de Parte III con los candidatos no cubiertos; después cotejar Partes IV–VI.


## MAN-CP-MAN-PARTE-III-M3-TACHOMETER-001 — inicio (2026-12-06)
- HEAD de auditoría: `e067166158c9dc9b4aa1af0107749590048b843c`; rama `redesign/manual-ux-2026-11-30`; `main` protegida.
- Fuente: Parte III, párrafo 87; candidato 38. Destino M3, identificación del voltaje operativo.
- Backup exacto M3: blob `8f6ffb03dcebec0b839d068f75ba330b0aa03fc6`.
- Se añadirá únicamente la referencia al tacómetro como posible ubicación del indicador, manteniendo confirmación con multímetro.
- Auditoría: `Auditoria_MAN-PARTE-III-M3-TACHOMETER-001.md`; plan: `Plan_MAN-PARTE-III-M3-TACHOMETER-001.md`.


## MAN-CP-MAN-PARTE-III-M3-TACHOMETER-001 — implementación completada (2026-12-06)
- HEAD documental de inicio: `369c7a602377146d17c7a65b1c8d665ca3ae0c90`; rama `redesign/manual-ux-2026-11-30`; `main` protegida.
- M3 incluye el tacómetro como posible ubicación del indicador de voltaje, solo cuando el vehículo disponga de esa función.
- La lectura se conserva como referencia y se confirma con multímetro; no se reintroduce la estimación por brillo del probador.
- Backup exacto M3: blob `8f6ffb03dcebec0b839d068f75ba330b0aa03fc6`.
- Diff: una sustitución de frase; sin cambios en estructura, estilos, imágenes ni scripts.
- Code Review focalizado: PASS. Beta visual móvil/escritorio pendiente.
- Auditoría: `Auditoria_MAN-PARTE-III-M3-TACHOMETER-001.md`; plan: `Plan_MAN-PARTE-III-M3-TACHOMETER-001.md`.
- Siguiente: continuar triage de candidatos restantes de Parte III; revisar en paralelo las figuras originales y la paridad textual de las demás partes.


## MAN-CP-MAN-PARIDAD-PARTE-III-001 — cierre de triage textual (2026-12-06)
- Fuente verificada: DOCX SHA `3d1e74284d2afffedefe45fd91a540a8b7f69047`; artefacto de extracción workflow `47674695819` (commit `656fe4793ac435fc7cd7e5742e19dc05b8a57caf`).
- 91/91 candidatos textuales revisados: 85 cubiertos/sin contenido técnico independiente, 4 migrados y 2 retenidos por conflicto técnico.
- M6 candidatos 92–94: commit `e067166158c9dc9b4aa1af0107749590048b843c`.
- M3 candidato 38: commit `6e989bece93d5dfbfe91ddaf8a43e2e7a8f086fb`.
- Candidatos retenidos: 40 (brillo del probador como estimación de voltaje) y 89 (lubricante aerosol sin compatibilidad identificada).
- Candidatos 114 y 152 ya cubiertos en M4 y M7.
- Auditoría: `Auditoria_MAN-PARIDAD-PARTE-III-001.md`; plan: `Plan_MAN-PARIDAD-PARTE-III-001.md`.
- Siguiente prioridad: cotejo visual de 13 medios originales de Parte III; después continuar Partes IV–VI.


## MAN-CP-MAN-PARTE-III-MEDIA-001 — inicio de cotejo visual (2026-12-06)
- HEAD de inicio: `c3c8479ac12b939307c5d42d7db04b48886ffc3c`; rama `redesign/manual-ux-2026-11-30`; `main` protegida.
- Fuente Parte III DOCX SHA Git: `3d1e74284d2afffedefe45fd91a540a8b7f69047`.
- Auditoría global: 13 medios de Parte III sin coincidencia perceptual cercana; el triage textual 91/91 no cierra la paridad visual.
- Se añade al workflow una extracción selectiva de medios originales con hash/contexto; backup del workflow: blob `ad409925a7992fe9ab4c73bc5511298748869d3e`.
- Auditoría: `Auditoria_MAN-PARTE-III-MEDIA-001.md`; plan: `Plan_MAN-PARTE-III-MEDIA-001.md`.
- Siguiente: ejecutar extracción, inspeccionar los medios y comparar con los recursos actuales sin recrear ni alterar los originales.


## MAN-CP-MAN-PARTE-III-MEDIA-001 — corrección del workflow (2026-12-06)
- Primer run: `47738899788`, fallo en `Prepare selective Parte III media` porque el inventario aún no existía.
- Causa: el paso se ejecutaba antes de `extraer_medios_fuentes.py`; el log confirma `FileNotFoundError: extraccion/inventario_medios_fuentes.tsv`.
- Corrección: mover el paso selectivo después de generar el inventario; los pasos previos y la verificación del DOCX pasaron.
- No se alteró el documento fuente ni los medios.
- Siguiente: commit de corrección y rerun `[parity-only]`.


## MAN-CP-MAN-PARTE-III-MEDIA-001 — selección visual (2026-12-06)
- Extracción selectiva completada en workflow run `47739108297`: 49 medios únicos, 58 contextos de párrafo; 11 candidatos seleccionados para integración y 2 clasificados como equivalentes visuales.
- 11 imágenes: 5 M3 (baterías serie/paralelo, indicador de voltaje, toma 12/24 V), 3 M2 (arnés GV300/GV58LAU), 3 M7 (relé GV58LAU).
- Imagen 22 equivalente a la figura coaxial/fibra de M5; imagen 26 equivalente a los guantes ya mostrados en M5/M6. No duplicar.
- Se creó `scripts/integrar_medios_parte_iii_visuals.py` para copiar y verificar los bytes originales y actualizar M2/M3/M7.
- Backup del workflow previo a la nueva integración: blob `27dbe1ce1ca755ee37a7ee302349492c52a0aea0`.
- Próximo: ejecutar validación `--dry-run`, integrar y registrar el commit generado por Actions.


## MAN-CP-MAN-PARTE-III-MEDIA-001 — ejecución automatizada preparada
- Commit de script/workflow: `5b884704d3ade7e3e5f4fe0abd0b2abf8b20a784`.
- El workflow ejecutará el integrador solo cuando el mensaje incluya `[part-iii-media-only]`; `[parity-only]` excluye los demás integradores.
- Se ajustó el mensaje del dry-run para informar los grupos pendientes de inserción.
- Próximo: disparar la ejecución selectiva, verificar el dry-run y revisar el commit de imágenes generado por Actions.


## MAN-CP-MAN-PARTE-III-MEDIA-001 — corrección de configuración del workflow
- Se detectó un error de edición en el filtro de rutas: el script visual quedó concatenado en la ruta del integrador M4 y faltaba en py_compile.
- Corrección: rutas separadas y script añadido a py_compile; no se modifican las funciones del integrador.
- Run disparado con commit `ee22859be8b2f14c4164302bc4128fc611fa3440` queda como intento previo; el siguiente commit vuelve a disparar la ejecución aislada.


## MAN-CP-MAN-PARTE-III-MEDIA-001 — integración ejecutada
- Workflow run: 47740334163; fuente DOCX verificada por SHA Git 3d1e74284d2afffedefe45fd91a540a8b7f69047.
- Se copiaron 11 imágenes originales con SHA-256 verificado: 5 a M3, 3 a M2 y 3 a M7.
- Imagen 22 (coaxial/fibra) e imagen 26 (guantes) se reconocieron como equivalentes visuales existentes; no se duplican.
- Las figuras nuevas mantienen el archivo original y reciben alt/pie contextual; no se alteraron los binarios.
- QA visual móvil/escritorio pendiente. El hash del commit de integración se añadirá en el checkpoint de seguimiento.


## MAN-CP-MAN-PARTE-III-MEDIA-001 — commit de integración verificado (2026-12-06)
- Commit de integración generado por Actions: `6c3e22b9a7f8c396059b6075209b9791570941b0`.
- Workflow run `47740334163`: **success**, 46 pasos completados, 0 fallos.
- Integración: 11 archivos originales, 5 figuras en M3, 3 en M2 y 3 en M7.
- Los pasos de validación de medios, verificación de referencias de imágenes del manual y publicación de assets terminaron correctamente.
- El script comprobó SHA Git del DOCX, tamaño y SHA-256 de los 11 medios; los bytes copiados coinciden con los originales.
- Imagen 22 (coaxial/fibra) e imagen 26 (guantes) no se duplicaron porque ya tienen equivalentes visuales.
- Rama de trabajo HEAD: `6c3e22b9a7f8c396059b6075209b9791570941b0`; `main` continúa en `9371492ebe968f9b4f6913d1d6f5e319c5e063e9`, sin cambios.
- Pendiente: QA visual/Beta en móvil y escritorio; revisar composición y legibilidad de las figuras nuevas.


## MAN-CP-DOCX-NONSTANDARD-OOXML-003 — cierre de trazabilidad OOXML (2026-12-07)
- HEAD de trabajo verificado antes del registro: `2ee9a614559c9db4cabcc7d5a729d450925d50c8`; rama `redesign/manual-ux-2026-11-30`.
- `main` permanece en `9371492ebe968f9b4f6913d1d6f5e319c5e063e9`; no se modifica.
- Se contrastó la tarea pendiente antigua con `Auditoria_MAN-DOCX-NONSTANDARD-OOXML-003.md` y el árbol actual de Git.
- Parte II `rId13` / `hdphoto1.wdp` está contextualizado en párrafo 151 y su figura `m7_rele_carcasa_sellada.png` existe y está referenciada en M7.
- Parte II `rId16` / `hdphoto2.wdp` es duplicado SHA-256 del icono de advertencia ya representado; exclusión justificada.
- Los tres WDP únicos aprobados están presentes en assets y M7; las relaciones restantes tienen decisión de integración o exclusión documentada.
- Se actualiza `Tareas_activas.md` para cerrar la brecha de trazabilidad/migración binaria; no se marca Beta visual como completada.
- Próxima prioridad normativa: continuar la migración y cotejo de contenido fuente pendiente de las 14 fuentes; mantener la auditoría visual global para después de completar esa migración.


## MAN-CP-MAN-PARTE-IV-IGNITION-CUT-001 — inicio de auditoría (2026-12-07)
- HEAD de inicio: `027a304c6db310611b6504ddfff9e53deaca5234`; rama de trabajo `redesign/manual-ux-2026-11-30`.
- `main` protegida y sin modificaciones.
- Se verificó el DOCX Parte IV: blob Git `8cd3a2a4a845585b8d93b209df58bc72fbb9642e`.
- Brechas confirmadas: distancia de 20 cm desde el conector más cercano (párrafo 229), ubicaciones alternativas (párrafo 230) y ejemplo Ford Escape 2013–2019 (párrafo 265).
- Dos figuras originales por inspeccionar: image34.png (998,173 bytes; SHA-256 `3cd143097b273cb310b0b3bec7cfd439eaca4874274f17470079cf67ed53080f`) e image36.png (702,303 bytes; SHA-256 `83fd187790f3114fe0bed1dddabea66bf84fe6fec4fa9c811db87f573b1796d4`).
- M7 no contiene actualmente los textos «20 cm» ni «Ford Escape 2013»; no se modifica M7 en esta fase.
- Próximo: extracción selectiva, inspección visual de los dos binarios y cotejo de duplicados antes de integrar.


## MAN-CP-MAN-PARTE-IV-IGNITION-CUT-001 — extracción selectiva preparada (2026-12-07)
- Commit documental de auditoría/plan: `ef67f65a7bc4cecccaa9fc8a70e4f306b5c348e8`.
- Backup exacto del workflow previo: blob `0b5b8f4c03938820d3ffc439a744e36605deb2e8`.
- Se añade una extracción de solo dos PNG originales de Parte IV; valida SHA Git del DOCX, tamaño, SHA-256 y contexto OOXML antes de publicar el artefacto.
- No se modifica M4/M7 ni se integran imágenes en esta fase.
- Próximo: revisar el artefacto selectivo, confirmar contenido/duplicados y definir integración mínima.



## MAN-MEDIA-FUEL-IGNITION-001 — integración de figuras originales
- Medios extraídos de Manual Borrador_parte V.docx y publicados como WebP en assets/images: ford-territory-2025-rele-encendido-ry02.webp, ford-territory-2025-fusible-encendido-f29.webp y honda-africa-twin-2022-fusible-bomba-combustible.webp.
- M7 incorpora las tres figuras en contexto, con texto alternativo, pies, carga diferida y proporción conservada mediante CSS responsive.
- image17 continúa excluida; revisión visual Beta móvil/escritorio pendiente.
- Integración reproducible desde el flujo de extracción; no se publican asignaciones universales.


## MAN-CP-MAN-PARTE-IV-IGNITION-CUT-001 — integrador preparado (2026-12-07)
- Artefacto selectivo `parte-iv-ignition-media-selective`, run `47811936404`, publicado correctamente.
- Inspección visual: image34 es una fotografía de arnés/conexiones detrás del tablero (1280 × 573); image36 es un diagrama de Ford Escape 2013–2019 con tres ubicaciones (886 × 571).
- Se conserva la composición completa y se integran como figuras independientes; no hay recreación ni recorte.
- Script: `scripts/integrar_parte_iv_ignition_cut_m7.py`, valida DOCX, hashes, contexto OOXML y backup M7 antes de editar.
- Backup exacto workflow previo: blob `7678de5026fbd711998496e4d347fdd1f0e7432f`.
- Siguiente: ejecutar únicamente este integrador con etiquetas `[parity-only][part-iv-ignition-media-only]`.

## MAN-CP-MAN-PARTE-IV-IGNITION-CUT-001 — implementación (2026-12-07)
- M7 backup exacto previo: blob 7e26eaa46f3e4274d2f0d4ddae6a77103a74e1b6.
- Se integran los originales image34 (1280 × 573) e image36 (886 × 571), con tamaño y SHA-256 comprobados contra el DOCX.
- M7 conserva el criterio de 20 cm, ubicaciones alternativas y el ejemplo Ford Escape 2013–2019; ambas figuras permanecen independientes y en orden.
- No se migra la prueba de corte con motor encendido ni el pinout 30/87a genérico.
- Beta visual móvil/escritorio pendiente.


## MAN-CP-MAN-PARTE-IV-IGNITION-CUT-001 — cierre técnico (2026-12-07)
- Commit de integración: `ad25f49796738d7ad1d10f79ad5502b66960cb71`.
- Commit de registro/checkpoint: pendiente de publicación en esta actualización.
- Workflow run `47813044576`: SUCCESS, 0 pasos fallidos.
- M7 final blob: `97ea05ac10a4156426e05a70968cf5dbf42a8c90`.
- Dos figuras originales publicadas: image34 (1280 × 573) e image36 (886 × 571); bytes sin transformar, SHA-256 verificados.
- Texto y figuras contextualizados en M7; referencias HTML únicas y assets presentes.
- La revisión visual en navegador móvil/escritorio no se declara completada; queda como tarea Beta.
- `main` permanece intacta en `9371492ebe968f9b4f6913d1d6f5e319c5e063e9`.


## MAN-CP-MAN-PARTE-IV-MOTO-RELAY-001 — migración textual (2026-12-07)
- M7 backup previo: blob `97ea05ac10a4156426e05a70968cf5dbf42a8c90`.
- Fuente: Parte IV, sección 2.9; se cotejaron los párrafos sobre relé de pulso negativo.
- Se añade junto al diagrama original que 87a no se utiliza en esta configuración, que no se corta el conductor original y que la referencia negativa recomendada es el borne negativo de la batería.
- La configuración queda condicionada al diagrama exacto del vehículo y del GPS; no se universalizan terminales ni polaridad.
- No se migra la prueba exploratoria de apagado con motor encendido.
- Próximo: comprobar diff, HTML y build de Pages; Beta visual queda pendiente.


## MAN-CP-MAN-PARIDAD-PARTE-IV-001 — triage 20/20 (2026-12-07)
- Se revisaron los 20 candidatos POSIBLE_OMISION del informe Word→HTML de Parte IV.
- Resultado: 11 cubiertos, cinco migrados/completados, una referencia de página obsoleta y tres excluidos/bloqueados por riesgo o falta de contexto técnico.
- Las migraciones están registradas en MAN-PARTE-IV-IGNITION-CUT-001 y MAN-PARTE-IV-MOTO-RELAY-001.
- No se publica el pinout blanco/café 85/30 ni el esquema 30/87a sin validación específica; tampoco se migra la prueba de corte con motor encendido.
- El triage de POSIBLE_OMISION está cerrado, pero los candidatos REVISAR_PARAFRASIS y PROBABLEMENTE_PRESENTE aún requieren revisión.
- Siguiente prioridad: continuar la paridad textual de Parte IV y luego Parte V; auditoría visual global permanece aplazada.


## MAN-CP-MAN-PARTE-IV-CUT-SAFETY-001 — migración textual (2026-12-07)
- M7 backup previo: blob `07fe776f0c5bdc2c1f19091753150d9ff1a47fec`.
- Fuente: Parte IV, párrafos 219 y 250.
- Se añade la precaución de mantener separados y aislados los extremos de un conductor cuando un procedimiento autorizado requiera interrumpirlo.
- Si el conductor no corresponde a la función buscada, M7 indica suspender la intervención y restaurar la continuidad con conector/terminal aprobado conforme al procedimiento del vehículo.
- No se migran pruebas exploratorias con el motor encendido.
- Beta visual/editorial pendiente.


## MAN-CP-MAN-PARTE-IV-CUT-ENDS-001 — inicio (2026-12-07)
- Fuente Parte IV DOCX blob: `8cd3a2a4a845585b8d93b209df58bc72fbb9642e`.
- Se detectó una figura adicional image35.png en el contexto de identificación de extremos del conductor (párrafo 263), 1,026,898 bytes, SHA-256 `ebf07867cc7bbbdf62e6c3401a43676f944209d3c565cd81ed63413d65edd72f`.
- M7 no contiene una referencia a image35 ni el paso explícito de identificación de extremos después del aislamiento.
- Backup exacto del workflow previo: blob `dd040d966c185de025e5a293530669f1e4cee929`.
- Próximo: extraer image35 selectivamente, inspeccionar su contenido y verificar duplicados antes de integrarla.


## MAN-CP-MAN-PARTE-IV-CUT-ENDS-001 — preparación de integración (2026-12-07)
- HEAD verificado: `7c9cf415829e6167eff33995b50e3ae52acf1ef5`; rama `redesign/manual-ux-2026-11-30`.
- Extracción selectiva run `47815186048`, artefacto ID `16057770927`, SUCCESS.
- Inspección visual: PNG 1280 × 572, probador de línea aplicado a conductor del arnés; tamaño y SHA-256 verificados.
- Backup M7: blob `da8dc21d7e45ad5a91cf29ed6835beff04c04bb2`.
- Integrador y workflow aislado `[part-iv-image35-only]` preparados; siguiente paso: commit, ejecución, diff/Code Review.


## MAN-CP-MAN-PARTE-IV-CUT-ENDS-001 — ejecución selectiva (2026-12-07)
- Commit de preparación: `66395a2fdfe1753cdf6a08c3cf1ddfd33b233421`.
- Integrador `scripts/integrar_parte_iv_cut_ends_m7.py` y workflow preparados; la compilación sintáctica incluye el script.
- Se dispara exclusivamente el paso `[part-iv-image35-only]`; el script valida el backup M7 y el DOCX antes de copiar la imagen.
- Próximo: revisar run, commit generado, diff y resultados del Code Review.


## MAN-CP-MAN-PARTE-IV-CUT-ENDS-001 — disparo del integrador (2026-12-07)
- Commit de preparación `66395a2fdfe1753cdf6a08c3cf1ddfd33b233421` validado por workflow de extracción: SUCCESS; compilación sintáctica completada.
- El commit de activación previo `9d0c203ef3645cef889dc676143496528f3f8cc0` ejecutó Pages correctamente, pero no disparó Extracción porque solo modificaba registros (filtro de rutas).
- Se modifica únicamente un comentario de trazabilidad del script para incluir una ruta de código en el push y activar el workflow aislado.
- El integrador sigue validando el blob original de M7 antes de escribir.


## MAN-CP-MAN-PARTE-IV-CUT-ENDS-001 — ajuste del filtro de rutas
- El push `8013ea3150c272eb7a6fcb7740c080defb334dbb` no disparó el workflow de extracción: el nuevo integrador estaba en py_compile y en los pasos, pero faltaba en el filtro `paths`.
- Se añade `scripts/integrar_parte_iv_cut_ends_m7.py` al filtro de rutas para que el próximo push active la ejecución aislada.
- No se modifica el código funcional del integrador.

## MAN-CP-MAN-PARTE-IV-CUT-ENDS-001 — implementación (2026-12-07)
- M7 backup exacto: blob da8dc21d7e45ad5a91cf29ed6835beff04c04bb2.
- image35 inspeccionada: fotografía de probador de línea sobre conductor de arnés, 1280 × 572 px.
- Tamaño 1,026,898 bytes y SHA-256 ebf07867cc7bbbdf62e6c3401a43676f944209d3c565cd81ed63413d65edd72f verificados contra DOCX.
- Figura original integrada en M7 después de la precaución de separación/aislamiento, con alt y pie contextualizados.
- No se migra asignación universal +12 V/30/87a ni prueba con motor encendido.
- Pendiente: Code Review/diff y Beta visual móvil/escritorio.


## MAN-CP-MAN-PARTE-IV-CUT-ENDS-001 — cierre técnico (2026-12-07)
- Commit de integración: `5b92e5cd2633f968f70fc9daf2266583ef69dcb2`.
- Workflow de extracción run `47826251466`: SUCCESS; integrador ejecutado sin pasos fallidos.
- Diff revisado: solo se añadió la figura image35 después de la precaución existente y se actualizaron auditoría, plan, tarea, changelog y checkpoint.
- M7 referencia el PNG una sola vez; la clase CSS existente mantiene `width:100%`, `height:auto`, `object-fit:contain` y `max-height:75vh`.
- Code Review focalizado: PASS; no se alteró el procedimiento existente ni se publicó asignación universal +12 V/30/87a.
- Pages build del commit de integración: run `47826526938`, pendiente al registrar este checkpoint.
- Beta visual móvil/escritorio sigue pendiente; no se declara verificada.
- Siguiente tarea prioritaria: continuar triage de paridad textual Parte IV para candidatos `REVISAR_PARAFRASIS` y `PROBABLEMENTE_PRESENTE`.


## MAN-CP-MAN-PARTE-IV-CUT-ENDS-001 — complemento textual (2026-12-07)
- Backup M7 previo: blob `650757544b444bd251e5fb56d44bb36561694e66`.
- Se añade después de la precaución de aislamiento la identificación de ambos extremos mediante diagrama OEM e instrumento compatible.
- No se determina función por color/posición ni se publica mapeo universal +12 V/30/87a.
- La figura image35 permanece inmediatamente después del texto, con CSS responsive existente.
- Próximo: diff/Code Review focalizado y registro del commit.


## MAN-CP-MAN-PARTE-IV-CUT-ENDS-001 — corrección de salto de línea (2026-12-07)
- Code Review del commit `93e80feb1cf83d833e2c6466b38cf6f79b45db50` detectó que el complemento textual introdujo los caracteres literales `\\n` en el HTML en lugar de un salto de línea.
- Se corrige únicamente ese separador; contenido, figura y orden permanecen sin cambios.
- Backup exacto del M7 con el defecto: blob `c7a2208758fb2c5ad75203c89af78d4f18c5d91c`.
- Los workflows HTML5, QA visual y Pages del commit previo están en ejecución; sus resultados se revisarán tras la corrección.


## MAN-CP-MAN-PARIDAD-PARTE-IV-001 — cierre del triage textual (2026-12-07)
- Evidencia: artefacto `fuentes-texto-trazabilidad`, run `47815186048`.
- Se revisaron 62 candidatos restantes: 36 `REVISAR_PARAFRASIS` y 26 `PROBABLEMENTE_PRESENTE`.
- M1/M2/M4/M7 cubren los conceptos de alimentación BAT+, señales ACC/IGN/START, botón de pánico, empalmes/encintado, terminales, conexiones a chasis/batería y relé de motocicletas.
- El paso de identificación de extremos y image35 quedó integrado en M7 en commits `5b92e5cd2633f968f70fc9daf2266583ef69dcb2` y `93e80feb1cf83d833e2c6466b38cf6f79b45db50`, con corrección de salto de línea en `5a362b29a126ff03ff9f23211a8665560fae3154`.
- No se requieren más cambios de código en Parte IV por estos candidatos; no se publican prueba con motor encendido ni pinout universal +12 V/30/87a.
- Próxima prioridad: iniciar cotejo de Parte V según la matriz de fuentes.


## MAN-CP-MAN-PARIDAD-PARTE-V-001 — inicio de auditoría (2026-12-07)
- HEAD de inicio: `4cd8934385c12ab65ff0a35e4760ac818b63f4aa`; rama de trabajo `redesign/manual-ux-2026-11-30`.
- Parte IV: triage textual de 62 candidatos restantes registrado como completado; migración de imagen35 y texto de identificación en M7 integrada.
- Parte V: 124 bloques en artefacto de paridad; 24 POSIBLE_OMISION, 70 REVISAR_PARAFRASIS, 28 PROBABLEMENTE_PRESENTE y 2 EXACTO.
- Prioridad: revisar 24 POSIBLE_OMISION, contrastar M1/M2/M3/M4/M7 y evaluar medios faltantes.
- No modificar contenido fuente hasta completar auditoría de cada candidato y verificar restricciones OEM/seguridad.


## MAN-CP-QA-VISUAL-M7-001 — resultado de QA responsive (2026-12-07)
- Run `47827519079` sobre commit `5a362b29a126ff03ff9f23211a8665560fae3154`: FAILED; 149 ejecuciones y 32 incidencias reportadas por el job Chromium responsive.
- HTML5 conformance run `47827519013`: SUCCESS.
- Navegación/teclado: SUCCESS; axe-core WCAG: SUCCESS.
- El log resumido no enumera las 32 incidencias individualmente; no se atribuyen a image35 ni se declara que sean solo errores externos.
- Pages run `47827516681`: SUCCESS.
- Pendiente: revisar el reporte de QA de forma selectiva y crear correcciones independientes según incidencias confirmadas; no descargar el artefacto de 388 MB sin necesidad justificada.


## MAN-CP-MAN-PARIDAD-PARTE-V-001 — extracción selectiva de image28
- Se confirma el blob Git del DOCX Parte V: `74d3f58116a5b4f46ab42037edec2c91a651e80c`.
- Workflow preparado para extraer únicamente `word/media/image28.png` (párrafo 246), con tamaño 2,529,195 bytes y SHA-256 `7b4845b4cb94de29db418f375cda3a29e48f4889fd1bbab9b62b76cb1d6b059f`.
- Extracción/publicación aislada por etiqueta `[part-v-image28-only]`; no se ejecutan integradores de contenido.
- Próximo: disparar workflow, inspeccionar figura y decidir si existe equivalencia en M7.


## MAN-CP-MAN-PARIDAD-PARTE-V-001 — image28 revisada (2026-12-07)
- Run de extracción selectiva `47829359578`, artifact ID `16064445803`, SUCCESS en los pasos de extracción/publicación.
- image28: 2,529,195 bytes; SHA-256 `7b4845b4cb94de29db418f375cda3a29e48f4889fd1bbab9b62b76cb1d6b059f`.
- Comparación visual: composición idéntica a `assets/images/m7_moto_kill_switch_arnes.png`, ya contextualizada como Yamaha WR155. No se duplica.
- Próximo: completar triage individual de los 24 POSIBLE_OMISION; prestar especial atención a bloques de continuidad, pruebas de señal, EPC/BCM y selección de circuitos.


## MAN-CP-MAN-PARIDAD-PARTE-V-001 — contraste HTML e image28 (2026-12-07)
- La extracción selectiva `47829359578` confirmó image28 (2,529,195 bytes; SHA-256 `7b4845b4cb94de29db418f375cda3a29e48f4889fd1bbab9b62b76cb1d6b059f`).
- Comparación visual: equivalente a `assets/images/m7_moto_kill_switch_arnes.png`, ya contextualizada como Yamaha WR155; no se duplica.
- Contraste HTML: M7 ya cubre pulso negativo condicionado al esquema, restricciones de bomba, acceso posterior, continuidad con circuito desenergizado, recorrido por estribo y nomenclatura IG/IGN; M4 cubre límites Push Start y verificación final.
- Pendiente cotejo exacto de bloques 52–54, 81–82, 88, 97, 108 y 112. Sin cambios en módulos en esta pasada.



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
