# Checkpoint de continuidad — Manual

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


## Continuidad de implementación — 2026-12-05, actualización M7 y lotes de medios
- HEAD verificado: `f0f124a30f527807833c1a0a86933f17b58e0254`; rama `redesign/manual-ux-2026-11-30`; `main` intacta en `9371492ebe968f9b4f6913d1d6f5e319c5e063e9`.
- MAN-MEDIA-FUEL-IGNITION-001 completado en binarios: imágenes originales image15/image16 (Ford Territory 2025 RY02/F29 10 A) e image31 (Honda Africa Twin 2022 FUEL PUMP 10 A) integradas como WebP en `assets/images/`; image17 sigue retenida por correspondencia no confirmada.
- M7 §7.5 amplía la explicación didáctica de lectura de las tablas y el diagrama: identificación de la caja, consulta separada de relés/fusibles y verificación OEM. La referencia Honda se limita al modelo/año documentado. No incluye instrucciones de corte ni conexiones.
- Flujo de extracción run `47554689750` SUCCESS. Commits automatizados: `78440390394092d1a123b9774fd5c9285e1559ef` (ST-907), `962e7e77c98611ea14a6aa5fcbdc3514477cf762` (Dashcam JC371 M12), `83f75800eb83bf9d7617610336c4bfc0b9dcd482` (relé motocicletas M4), `887c0f8e032a9cac7c8061c49b42cec00a7af35e` (medios M7).
- La revisión estática de M7 confirma los tres archivos y pies/alt. Beta visual en navegador móvil/escritorio sigue pendiente.
- Auditoría Partes V–VI: los pasos fuente de corte de bomba, Push Start, señal positiva/negativa, relé y CDI no se publican como instrucciones generales por depender de modelo y arquitectura. Se conserva el flujo seguro de identificación documental y se incorporan ejemplos específicos sin universalizar.
- Próximo: cotejar contenido restante no condicionado por modelo de Partes II–VI y corregir brechas reales en módulos, priorizando herramientas, recepción, preinstalación, instalación y pruebas. Mantener la validación visual focalizada; no esperar CI para implementar.

- Actualización de trazabilidad M7 (lote 18): auditoría y matriz de imágenes de Parte V reconciliadas con los binarios publicados; image15/image16/image31 integradas, image17 retenida y image5/image6 excluidas por marcas de agua. La explicación de lectura de las tablas se encuentra en M7 §7.5. Beta visual pendiente.


## Continuidad — auditoría estática de medios M7 y reconciliación de HEAD (2026-12-05)
- Rama de trabajo: `redesign/manual-ux-2026-11-30`; HEAD verificado antes de este checkpoint: `ae83bdba0875a7de5c9709c5f783bb5d7692cd86`. Rama base protegida `main`: `9371492ebe968f9b4f6913d1d6f5e319c5e063e9`; no se modifica.
- Comparación de ramas: divergencia confirmada; la rama de trabajo contiene el historial de desarrollo y `main` tiene cuatro commits posteriores respecto de la base común. No se realiza merge, rebase ni actualización de `main`.
- Auditoría estática de `modulos/modulo7.html`: se confirman las referencias únicas a las tres figuras integradas (Ford Territory 2025 RY02/F29 y Honda Africa Twin 2022 FUEL PUMP), cada una con texto alternativo, pie y carga diferida. Los tres binarios existen en `assets/images/` y sus SHA de blob son: RY02 `7d953d10a47beb036076d958bc78071c2dfa6235`; F29 `b19f4e8c2f52bbd8e1998db7f9e5217533ce10aa`; Honda `2a397a72b0f658e566da466472deef0935ab4499`.
- CSS: `.m7-source-figure` limita el ancho al contenedor, usa imagen al 100% con altura automática, `object-fit:contain`, máximo 75vh y pie legible. El contenedor general `.img-container` también mantiene ancho máximo y comportamiento responsive. No se modificó HTML, CSS ni binarios.
- Resultado: integración binaria ya estaba completada en el HEAD real, aunque algunos registros históricos conservan el estado previo de “pendiente”. La comprobación realizada es estática; no equivale a una prueba visual real en navegador móvil/escritorio.
- Pendiente inmediato: reconciliar las entradas antiguas de `Tareas_activas_34.md`, `Matriz_trazabilidad_fuentes_web.md` y planes/auditorías para que reflejen la integración ya existente; después ejecutar la aceptación visual Beta en navegador/dispositivos reales cuando estén disponibles. Mantener image17 retenida y image5/image6 excluidas.
- Siguiente trabajo de contenido: la auditoría global de MAN-ELECTRICAL-CONTENT-102 declara cerrado el cotejo general seguro; no reabrir secciones ya implementadas. Los bloqueos independientes son estados LED sin modelo/firmware, diagramas/pinouts sin validación OEM, medios retenidos y pruebas Beta físicas.
- **Reconciliación ejecutada:** `Tareas_activas_34.md` actualiza MAN-MEDIA-FUEL-IGNITION-001 a integración binaria completada; la matriz de trazabilidad, auditoría global, plan del lote 19 y changelog reflejan el mismo estado. Beta visual permanece pendiente.
- **Commits de documentación:** checkpoint de auditoría `28eb65ee14870ef93a82668a2a591a2bdb5bf133`; registro de tareas `72a5dc11e936797637928383b0c516f14e0ada53`; matriz `1d3ed3855cb50d8cb4acdb787a6e9cd0ad530448`; auditoría `768ca6020b58e7633e53ebbb01194e8bc2dcff55`; changelog `a5c7a7457a12511e344e969e35c2c83c49e9227e`; plan `8e3e04f83bc9ba9b056472f1d16dfd8927a88dbf`.
- **Mantenimiento de checkpoint:** se trasladaron 28 registros antiguos a `checkpoint_historico.md`; `checkpoint.md` queda en el límite normativo de 30 registros. Commits: histórico `f8302edef55db27da695b065bededd3062a194d5`; compactación `3b60018b13e1a02f482d6274e2fe649bdfc3d023`.
- **HEAD posterior a los cambios anteriores:** `3b60018b13e1a02f482d6274e2fe649bdfc3d023`. `main` continúa en `9371492ebe968f9b4f6913d1d6f5e319c5e063e9` y no fue modificada.
- **Beta M7:** `Pruebas_Beta_Manual.md` ahora separa lo verificado estáticamente (alt, pies, carga diferida, límites de modelo/año, image17 retenida y ausencia de instrucciones universales) de lo que requiere navegador/dispositivo real (carga, proporción renderizada, legibilidad y responsive). Commit: `8e14f284d17498252a5167889c8a46b6ccdf30be`.
- **HEAD posterior:** `8e14f284d17498252a5167889c8a46b6ccdf30be`. No se ejecutó ni simuló una aceptación visual Beta.
- **Beta M11:** verificación estática adicional confirma el binario del arnés (blob `e8e377577aaefe415655c080b823f43d1dadead9`), alt, pie, tabla de pines y ausencia de PDF/iframe. La lista Beta y el plan separan esos hechos de la inspección visual real, que continúa pendiente. Commits: lista `b5adb0afe165222507836f258a3e3ad151ba46c8`; plan `a565362d8536d4be6c8326f006e40c893b5f812b`.
- **HEAD posterior:** `a565362d8536d4be6c8326f006e40c893b5f812b`. No se ejecutó ni simuló aceptación visual Beta para M7 ni M11.
- **Beta M1/M2/M5:** verificación estática del contenido HTML completada para precisión GNSS/A-GPS/IMEI-ICCID, conectores GV58LAU/GV75W y seguridad del multímetro. La lista Beta mantiene pendientes la revisión responsive/legibilidad y la práctica supervisada con instrumento real. Commits: checklist `08d7d6323ecfdfd4aa05e2db8658e7d682c3aa1a`; changelog `e3e22b0f7e59b41e68a192af57a6a1049f0d4405`.
- **HEAD posterior:** `e3e22b0f7e59b41e68a192af57a6a1049f0d4405`. No se declara aceptación visual ni práctica de M1/M2/M5/M7/M11.

- **Continuidad 2026-12-05 — reconciliación de trazabilidad lotes 27–30:** rama verificada `redesign/manual-ux-2026-11-30`; HEAD inicial `c8c85eb610708e7d4d582778e217e41128529aaf`; `main` protegida no modificada. La matriz ahora refleja M7 §7.5 con image15/image16/image31 integradas, M9 §9.1, M4 §4.4.6 y M8 §§8.2–8.3 según los lotes 27–30. Se corrigieron estados históricos que aún indicaban binarios pendientes y se registró la reconciliación en tareas activas y changelog.
- **Commits de esta actividad:** matriz `458a40c37be794acce42d4e02646aaf05c1a03c8`; tareas `9d258d877970ed93bf2a3eb7a939e709cbe1c2f3`; changelog `fdca621a48151bbecd007a8cec744cf04ceae449`.
- **Pendientes:** aceptación visual real M7/M11 y responsive M1/M2/M5; práctica supervisada con multímetro; validación OEM de diagramas/pinouts; estados LED por modelo/firmware; image17 retenida. La reconciliación documental/estática no equivale a Beta física.
- **Siguiente:** continuar el cotejo fuente→módulo en las brechas pendientes de Partes I–VI, priorizando contenido no condicionado por pinouts/modelos, y registrar cualquier hallazgo antes de modificar módulos.

- **Siguiente bloque auditado — Parte V.3 / área de trabajo:** inspección estática de `modulos/modulo3.html` localiza §3.1.3, cinco verificaciones y la infografía `m3_aseguramiento_area_trabajo.webp`; la matriz deja de indicar «No localizado». No se modificó producción ni se declaró paridad DOCX. Beta registra presencia HTML como verificada y mantiene pendientes cotejo fuente, revisión de figura, responsive y aplicación práctica. Commits: matriz `10f337e31a8e1901f16a5f8797f06c1988191cde`; Beta `378f12eb2a9c6349ecb7070b8eb60cbc40cb9cbc`; tareas `5abab7d1b3d3e6e3be4b2c1d2d7c0b82a61934c4`; changelog `ed56489d43b909fc7341f42d42582532d4bcaaa7`.
- **Siguiente paso:** obtener el bloque V.3 de la fuente original para cotejarlo, o continuar con la próxima brecha no bloqueada de Parte IV/V si la fuente no puede recuperarse; no inferir contenido a partir del HTML existente.

- **Implementación siguiente — MAN-CONTENT-PARITY-PART-II-002:** cotejo de `Manual Borrador_parte I.docx`, párrafos 210–216, detectó que M2 omitía el supuesto de tecnología de comunicación obsoleta. M2 ahora define unidades descontinuadas como equipos que el fabricante ya no suministra para nuevas instalaciones o cuya tecnología quedó obsoleta, con ejemplo 2G/apagón tecnológico. El flujo de reemplazo y reporte existente permanece intacto.
- **Respaldo y revisión:** blob original M2 `3e3481fae46f9887ad11c6a90e7b6bd27b00c6ac`; copia exacta en `documentos/gestion/respaldo/2026-12-05_MAN-CONTENT-PARITY-PART-II-002/modulos__modulo2.html`. Auditoría `Auditoria_MAN-CONTENT-PARITY-PART-II-002.md`; plan `Plan_MAN-CONTENT-PARITY-PART-II-002.md`. Diff de producción único: primer párrafo del bloque «Unidades Descontinuadas»; Code Review favorable.
- **Commits:** auditoría `52f9a4f7de0d4e225099853850f9f8d6c5307684`; plan `2d4d2901c0b23e20b2da4d55699085725bb5fa33`; respaldo `546506a635d16cd289bce6777df5a449aad17d1f`; M2 `de62932fc7514f5aec07714dab4309436ee177f7`; matriz `b0de237a3d5e93f5e905ea5f9d31936c831f0c73`; tareas `665146def5d692026f2ff92c57dab27253c867b1`; Beta `ab2ffdfee81d757dfe46b7445f3d719f84ae124d`; changelog `6a9ec5b7905cd585511014c46d021b2d02ee92d0`.
- **Próxima brecha:** Parte I, V.3 (área de trabajo) tiene texto/figura en M3; la fuente Parte II DOCX conserva el contenido en image16, cuyo contenido visual todavía requiere inspección. No declarar paridad hasta revisar esa figura. Continuar después con la siguiente brecha no bloqueada.

- **Siguiente bloque — MAN-CONTENT-PARITY-PART-II-003:** Parte I DOCX, párrafos 276–279 y 317–319, exige comparar el arnés GV300 con la infografía lateral antes de energizar. M2 incorpora esa comprobación y la limita a etiqueta/ficha técnica de variante y revisión exactas; no se alteran pinouts, tablas, colores ni imágenes. Respaldo M2 blob `5cc6e5ede29a70b255ce72499818a8ec86776a83`; Code Review focalizado favorable.
- **Auditoría/plan/respaldo:** `Auditoria_MAN-CONTENT-PARITY-PART-II-003.md`; `Plan_MAN-CONTENT-PARITY-PART-II-003.md`; respaldo en `documentos/gestion/respaldo/2026-12-05_MAN-CONTENT-PARITY-PART-II-003/modulos__modulo2.html` (commit `3a0c1cd6e6228caa88886908fca679269d17b12f`).
- **Commits:** auditoría `4d224a46b1a38a8acdde907e1815f51fcda7a518`; plan `bb83a3f5b1ff71fbc9fe7ba18fc0706e533ba92b`; M2 `3dc134b8810ad5d8d6671d8a1c1798931e6383be`; matriz `7807fcfb27bd8d088835ab070a530c82dce2468e`; tareas `71010fefb584f788f163523ae2b8cdc3ee39182c`; Beta `cff786f8a34cfc7cac5d6be5e38d7a96b410230a`; changelog `e156232263ce0d029610d882f981069615d24781`.
- **Pendiente:** validación OEM y eléctrica de la unidad física; no se ha ejecutado. Continuar con otra brecha de fuente no bloqueada.

- **Reconciliación siguiente — Parte I, III / herramientas M5:** se cotejó la fuente, párrafos 419–476, con M5. La cobertura de multímetro digital y probador de línea, incluyendo funciones y precauciones, ya estaba implementada; la matriz pasó de parcial a implementado en el alcance textual seguro. Se mantiene la corrección de seguridad que distingue resistencia/continuidad desenergizadas de corriente medida en serie. Práctica real pendiente. Commits: matriz `f4733c53d3ddee51ac476a109f6607e0dd7c6366`; tareas `17d5936e770bd62dbf50ad63818565c5b5e90ea3`; changelog `9bd596dacd8b930d9cba7beac15afec3381485a2`.

- **Reconciliación siguiente — Parte II, V.1 / recepción:** se cotejó `Manual Borrador_parte II.docx`, párrafos 182–205, con M3 §3.1.4. El HTML cubre taller/domicilio, saludo, presentación formal, solicitud de llaves/control y documentación del vehículo. Matriz y Beta se actualizaron; infografía y práctica supervisada siguen pendientes. Commits: matriz `5f31949622290e475f92d80cf51d87fbd2ef85bd`; Beta `15ac56f0d44046aa7075afa3ad1a4facab0575fb`; tareas `27b125ce50f51163e2aa7db5801f1516b3879d2e`; changelog `bf7468dcd19209e3b711f6f9ef0622cda1651433`.

- **Reconciliación siguiente — Parte II, V.5 / encendido:** cotejo de `Manual Borrador_parte II.docx`, párrafos 239–245, con M3. El HTML cubre llave mecánica en START, Smart Key según fabricante, freno/embrague cuando corresponde y registro de testigos persistentes. Se evita una secuencia universal de pulsaciones. Matriz y Beta actualizadas; el resto de V.4–V.8 y la prueba supervisada quedan pendientes. Commits: matriz `d3123b63b91834a5fbe5159aab75f1627ebb87d8`; Beta `2380e0152f30cf33db06b86e82b9172e0f047ed1`; tareas `d533be6d856b5575ce358934486c7862cb3e26f8`; changelog `d15e685b77e50bebb356693b551655faba716f24`.

- **Implementación de seguridad — M3 / batería:** auditoría de `Manual Borrador_parte III.docx` párrafos 50–62 y `Normas_repositorio.md` detectó la ausencia de la regla de no desconectar la batería. M3 ahora advierte que no debe desconectarse durante la instalación; limita el riesgo de testigos a determinados modelos y el ejemplo Honda a algunos vehículos; prohíbe conducir para apagarlos y remite a escalamiento autorizado. Diff limitado a una advertencia. Respaldo M3 blob `4fe6cf8156f6a67cc529b0040e91022e11f10d77`; auditoría/plan y copia exacta registrados.
- **Commits:** auditoría `36e397dafaa03bbc230bad2aaf461590d252eda9`; plan `cf969f87458303973c4cfdfbee8681a4747e30d3`; respaldo `bb8a8814eef1ca5f0e1f2c96744f6e0a34b53bf2`; M3 `50fa194678d9c2ea292b758cb627825d35af6ee1`; matriz `b1bd1daf5868855e4d7bcbe44f9c738cfefc4f62`; Beta `c5bb379d03a8554c8bd9536660bae5e24eb876f7`; tareas `cb72ee2a1ec56f78d6eb0a9b026a4ab5095c2eaf`; changelog `ed2b595c9c4f30447dbedfd31c4197d4b7c7e91e`.
- **Pendiente:** prueba práctica autorizada sin desconectar batería; revisar las demás brechas de Parte III y seguir con el siguiente bloque no bloqueado.

- **Reconciliación siguiente — Parte III, VI.4.4 / higiene:** cotejo de `Manual Borrador_parte III.docx`, párrafos 136–161, con M4 §4.4.5 confirmó cobertura textual de limpieza durante y después de instalación, protección de superficies, retiro de residuos/adhesivos y checklist de entrega. La matriz se actualizó de parcial a implementado; Beta registra la inspección física pendiente. Commits: matriz `3ac25e9fd5c0692784f4018bcba1d296c640bd10`; Beta `2a51e1885bd3af18e0fe2fa0b8d2fa5e6fa2a9ce`; tareas `f5b3b68af8d6ad7d5a587552cf6fb80562f8478c`; changelog `e9d13a31499b9cb6ff65b519456f035b4d33b3ff`.

- **Reconciliación siguiente — Parte III, VI.4.1–4.3 / conductores:** cotejo de `Manual Borrador_parte III.docx`, párrafos 108–131, con M5. Se confirma cobertura textual de coaxial, fibra óptica y conductores comunes, junto con advertencias para sensores trenzados, líneas sensibles y SRS/airbag. La matriz y Beta se actualizaron; figura responsive y práctica supervisada siguen pendientes. Commits: matriz `6ce0c576c9c8d3e2994dd5662b3f784d4ea311b3`; Beta `a82bd3186473c33a90e9894359e3106dfb5ae595`; tareas `26acade1c286d37695b8784b59e8aed3dfa6ec60`; changelog `3b8c19fda895b37685e4a301d8ca4f70660e3a9b`.

- **Reconciliación siguiente — Parte III, VII.1.1–1.6 / desmontaje:** cotejo de `Manual Borrador_parte III.docx`, párrafos 163–193, con M6 §§6.1–6.5 confirmó herramientas plásticas, fijaciones ocultas, fuerza gradual, protección de superficies, desconexión segura, fotos de referencia, almacenamiento y reporte de daños. La matriz y Beta se actualizaron. Se excluye la sugerencia de lubricante en aerosol sin validación de compatibilidad. Prueba práctica y revisión visual pendientes. Commits: matriz `3b3e8cc6b908721f187879f275577f519ac7a198`; Beta `091770fa06c0ec5a4ef5248dda0d3a6d87266993`; tareas `1984a042ecd4c7624add447f7cd7a78b7ac9a432`; changelog `8a4542037ba7ea8bce98325ec84f643b32531890`.


### Cierre MAN-ELECTRICAL-CONTENT-102 — M3 §3.1.3 / figura de área de trabajo (2026-12-05)
- Rama: `redesign/manual-ux-2026-11-30`; `main` permanece sin modificaciones.
- Extracción selectiva: workflow `47561905399` SUCCESS; artifact `parte-ii-image16-selectiva` ID `15950236500`. PNG recuperado: 1,751,641 bytes, 1090 × 1042 px, SHA-256 exacto `61bbbe5d18d6e31b8d20f9fed98c3b05b566862716d0fbc34e9e651282433cad`.
- Cotejo visual con `assets/images/m3_aseguramiento_area_trabajo.webp` (blob `1d18362f106989747527ef2bc2da527ad0391a1b`): cinco bloques, textos, iconografía, fotografías, marca y orden coinciden; no se detectan omisiones ni añadidos. Sin cambios de producción.
- La diferencia de indexación TSV (240) frente al párrafo DOCX (226) se conserva como discrepancia de metadatos.
- Auditoría, plan, tareas, Beta y changelog actualizados. Validación de figura cerrada; aceptación práctica y responsive en dispositivos reales sigue pendiente.
- Próxima tarea: continuar la siguiente actividad editorial/UX no bloqueada, sin reabrir lotes completados.


### Continuidad de fuente→M7 — MAN-ELECTRICAL-CONTENT-102 / relé Parte III §2.6–2.8 (2026-12-05)
- HEAD de inicio: `15abe160a66fd2fe696dbc106b9c3b9fc254b89e`; rama `redesign/manual-ux-2026-11-30`; `main` protegida sin cambios.
- Se cotejaron los párrafos 241–294 de Parte III. La topología 30/87a y puente 30–85 se contradice con la excepción L200 2025 descrita en la misma fuente, que exige otra configuración.
- M7 §7.5 ya establece la selección según arquitectura y documentación OEM exacta. Se excluyen pines, puentes y colores de cualquier regla general; no hubo cambios productivos ni QA de código.
- Auditoría/plan: `Auditoria_MAN-ELECTRICAL-CONTENT-102-LOTE31-PARTEIII-RELAY.md` y `Plan_MAN-ELECTRICAL-CONTENT-102-LOTE31-PARTEIII-RELAY.md`. Próximo: extracción selectiva de image16.png para M3 §3.1.3.
- **Cierre de image17 Parte V:** run `47562251079` SUCCESS; artifact `15951310143`; PNG SHA-256/tamaño exactos, 755×947 px. La foto muestra una caja de fusibles/relés y flecha naranja, pero no permite identificar modelo/variante ni referencia de caja. Se mantiene excluida; sin cambios productivos. Solo reconsiderar con evidencia OEM verificable.



### Continuidad MAN-ELECTRICAL-CONTENT-102 — extracción selectiva M3 image16 (2026-12-05)
- HEAD de inicio: `cafdaf43d50f3d805b7516ef93e7f5ba30299173`; rama `redesign/manual-ux-2026-11-30`; `main` sin modificaciones.
- Se inspeccionó el workflow de extracción y se confirmó que la fuente DOCX original está versionada. Para evitar descargar el artifact general de 181,774,337 bytes, se añadió un paso que extrae únicamente `word/media/image16.png`, valida SHA-256 y tamaño conocidos y publica un artifact selectivo.
- El commit documental usa `[parity-only]` para impedir que se ejecuten los integradores productivos. No se modifican módulos, CSS ni assets.
- Estado: extracción selectiva preparada; ejecución CI y comparación visual pendientes. Próximo: revisar exclusivamente el artifact `parte-ii-image16-selectiva`; después continuar la siguiente brecha fuente no bloqueada.

### MAN-ELECTRICAL-CONTENT-102-PARTEII-V4-IMG-001 — extracción selectiva instrumentada (2026-12-05)
- Respaldo exacto del workflow antes del cambio: blob `4d7d188958280e90aff49ff7b6dcfdcab0fb7952`.
- Se añadió un paso aislado para extraer `word/media/image17.png` de Parte II DOCX, verificar 9,103,894 bytes y SHA-256 `95ea05805a1dd07ea80b10f4109e0a5242c2d566bb9bd77c868977fb1722666a`, y publicar `parte-ii-image17-selectiva` (retención 5 días).
- El commit de workflow debe usar `[parity-only]` para impedir que se ejecuten integradores productivos.
- Sin cambios en módulos ni assets.

### Inicio — MAN-ELECTRICAL-CONTENT-102-PARTEII-V2-IMG-001 (2026-12-05)
- HEAD auditado: `1efbc59cf6cadbc05909e3556f58bbfe1e352d5e`; rama de trabajo exclusiva; `main` intacta.
- Fuente: Parte II DOCX §V.2, image15.png, 1,386,998 bytes, SHA-256 `3be90545ca18e2fae785c240b3384671308d2721b20f3c1ee37f910ccba312e3`.
- Destino: M3 §3.1.6.1, `m3_identificacion_vehiculo.webp` blob `95cf1e1c30e5e83c949f73a2da30f256ef61b82c`.
- Auditoría/plan registrados; sin cambios productivos. Siguiente: extracción selectiva y cotejo visual.

### MAN-ELECTRICAL-CONTENT-102-PARTEII-V2-IMG-001 — extracción selectiva instrumentada (2026-12-05)
- Respaldo exacto del workflow antes del cambio: blob `4d7d188958280e90aff49ff7b6dcfdcab0fb7952` (secuencia previa de instrumentación).
- Se añade extracción aislada de Parte II `word/media/image15.png`, validación de 1,386,998 bytes y SHA-256 `3be90545ca18e2fae785c240b3384671308d2721b20f3c1ee37f910ccba312e3`, artifact `parte-ii-image15-selectiva`.
- Ejecutar con `[parity-only]`; no se modifican módulos ni assets productivos.


## MAN-ELECTRICAL-CONTENT-102-PARTEII-V2-IMG-001 — extracción y cotejo semántico parcial (2026-12-05)
- Rama `redesign/manual-ux-2026-11-30`; HEAD de instrumentación `54a658699068a52a1d16875a1f3ba06ef5ef196c`. Base `main` sin modificaciones.
- Workflow `47563230602` SUCCESS; artifact `15950883092` (`parte-ii-image15-selectiva`). PNG: 1,386,998 bytes; SHA-256 `3be90545ca18e2fae785c240b3384671308d2721b20f3c1ee37f910ccba312e3`.
- La figura contiene marca/fabricante, modelo, color, año, placa y VIN; incluye comparación con orden de trabajo/vehículo físico y reporte inmediato de discrepancias. M3 cubre semánticamente esos seis campos y exige detener recepción, registrar/reportar discrepancias antes de intervenir.
- **Pendiente:** comparación visual directa con `m3_identificacion_vehiculo.webp` (blob `95cf1e1c30e5e83c949f73a2da30f256ef61b82c`) porque no se logró recuperar el binario WebP en esta sesión. No marcar cotejo visual completo ni modificar producción.
- Próximo: recuperar WebP y terminar cotejo gráfico; luego continuar V.5–V.8 de Parte II.


## MAN-ELECTRICAL-CONTENT-102-PARTEII-V5-IMG-001 — procedimiento de encendido
- **Estado:** AUDITORÍA/PLAN Y EXTRACCIÓN SELECTIVA INSTRUMENTADOS; CI y cotejo visual pendientes.
- Fuente: Parte II DOCX §V.5, párrafo 239 y párrafos 241–245; image18.wmf, image19.png, image20.jpeg, image21.emf, image22.jpeg, image23.png, image24.jpeg.
- Destino: M3 §3.1.6, procedimiento de encendido.
- Alcance: verificar secuencia mecánica/Smart Key, testigos y registro posterior; revisar procedencia y marcas de agua. No universalizar procedimientos Smart Key ni requisitos de embrague.
- Auditoría: `Auditoria_MAN-ELECTRICAL-CONTENT-102-PARTEII-V5-IMG-001.md`; Plan: `Plan_MAN-ELECTRICAL-CONTENT-102-PARTEII-V5-IMG-001.md`.
- Siguiente: validar CI, descargar artifact selectivo y cotejar cada figura antes de cualquier cambio productivo.


## Inicio MAN-ELECTRICAL-CONTENT-102-PARTEII-V5-IMG-001 (2026-12-05)
- Próxima tarea editorial: cotejar Parte II V.5 / M3 §3.1.6, procedimiento de encendido. Fuente image18–image24; siete archivos, dos vectoriales WMF/EMF.
- Se crea auditoría/plan y se instrumenta extracción selectiva con validación de SHA-256/tamaño por archivo. Activar con commit `[parity-only]`; integradores productivos quedan omitidos.
- No se modifica producción hasta inspección y cotejo.


## MAN-ELECTRICAL-CONTENT-102-PARTEII-V5 — fallo de validación del workflow (2026-12-05)
- Las ejecuciones `47571712792` y `47571842258` terminaron FAILURE sin jobs/artifacts; no se generó extracción selectiva. El fallo ocurrió antes de iniciar el job.
- Se restaura `.github/workflows/extraccion-fuentes.yml` a la versión conocida como válida, blob `a1f2f882bcf9099e5faa67d750a9edc2c26be015`. No se modifica contenido productivo.
- V.5 permanece abierta. Próximo: rediseñar instrumentación y validar el workflow antes de reintentar. `main` permanece intacta.


## MAN-WORD-MIGRATION-002-GV58LAU-VOLTAGE-001 — migración complementaria iniciada (2026-12-05)
- Fuente: Parte I DOCX, blob `49f85292df0ae2eabe6e7ec538f9025ef462ce84`; tabla 4 del bloque GV58LAU registra conductor rojo como positivo 8–32 V. Extracción run `47522657129`, artifact `15933674195`.
- Destino: M2, bloque «Modelo GV58LAU». Los seis colores ya estaban migrados; faltaba expresar el rango en texto.
- Cambio: una frase en el elemento «Rojo» registra 8–32 V y exige confirmar etiqueta/ficha técnica de la revisión exacta. No se extrapola a otros modelos.
- Ambigüedad preservada: el párrafo 373 llama «GV50Lau» al modelo, aunque el encabezado/contexto identifica GV58LAU. No se normaliza sin confirmación.
- Respaldo exacto M2: blob `0273c2f491102fe0b8b45c172f0004f8bc6d76e1`. Code Review focalizado sin bloqueantes; inspección visual y validación OEM pendientes.
- Auditoría/plan: `Auditoria_MAN-WORD-MIGRATION-002-GV58LAU-VOLTAGE-001.md` / `Plan_MAN-WORD-MIGRATION-002-GV58LAU-VOLTAGE-001.md`.


## MAN-WORD-MIGRATION-002-PARTEII-V6-V8-TEXTO-001 — conciliación textual (2026-12-05)
- Fuente Parte II, párrafos 248–259; artifact de trazabilidad `15933674195`, run `47522657129`.
- V.6 testigos: M3 ya enumera los indicadores y exige registrar los que persisten tras el arranque. V.7 funciones eléctricas: M3 ya requiere revisar, comunicar y registrar anomalías. V.8 aspectos/funciones: M3 ya requiere revisar funciones disponibles y documentar anomalías.
- Resultado: cobertura textual existente; sin cambios de producción ni duplicación de texto.
- Medios: image25 SHA `e465472c...`; image26 SHA `c2f882e0...`; image27/29 duplicados SHA `f41d1f48...`; image28/30 duplicados SHA `10f1e7f6...`. Paridad visual y responsive pendiente.
- Auditoría/plan: `Auditoria_MAN-WORD-MIGRATION-002-PARTEII-V6-V8-TEXTO-001.md` / `Plan_MAN-WORD-MIGRATION-002-PARTEII-V6-V8-TEXTO-001.md`.
