# Auditoría — MAN-PDF-MEDIA-M4-M7-001

## Alcance
Cotejo selectivo de medios exclusivos del PDF consolidado en páginas 41–42 y 67–73, contra las fuentes Word y módulos M4/M7.

## Inventario y correspondencia visual
| Página/medio | Resultado del cotejo | Destino/decisión |
|---|---|---|
| p.41 img001, 314 B | Imagen completamente negra | No visible en el render completo de p.41; se registra sin contenido visual |
| p.41 img002 | Icono triangular de advertencia | Ya representado por el icono de advertencia de M7; no duplicar |
| p.41 img003 | Diagrama de ubicaciones: switch/Push Start, clúster, fusilera y posapié | Posible omisión en M4; integrar tras validar render y respaldo |
| p.42 img001 | Fotografía del recorrido de cableado en puerta/estribo | Posible omisión en M4; integrar tras validar render y respaldo |
| p.67 img001 | Tabla F29/diagrama de fusilera Ford Territory | Visualmente representado en `ford-territory-2025-fusible-encendido-f29.webp` |
| p.67 img002 | Tabla RY02 | Visualmente representado en `ford-territory-2025-rele-encendido-ry02.webp` |
| p.68 img001 | Fotografía de fusilera Ford Territory | Visualmente representada en `ford-territory-2025-fusilera-fisica.webp` |
| p.68 img002, 1109 B | XObject negro; no aparece como contenido visible en el render completo de p.68 |
| p.68 img003 | Diagrama de conexión de relé | Visualmente representado en `m7_rele_ignicion_bobina_diagrama.png` |
| p.72 img002, 1585 B | XObject extraído negro; el render de p.72 muestra un QR legible y el destino fue decodificado. El primer asset tomó la fotografía; recorte corregido pendiente |
| p.72 img003 | Fotografía de arnés de motocicleta Yamaha | Visualmente representada por `m7_moto_kill_switch_arnes.png`; el rótulo PDF añade Yamaha WR155 |
| p.73 img001, 1173 B | XObject negro; no aparece como contenido visible en el render completo de p.73 |
| p.73 img002 | Fotografía de señal en CDI | Visualmente representada por `m7_moto_cdi_senal_apagado.jpg` |
| p.73 img003 | Diagrama de relé para señal Shock | Visualmente representado por `m7_rele_interfaz_senal_positiva.png` |

## Estado de verificación
- Run `47678069602`: extracción SUCCESS; artefacto `main-pdf-m4-m7-media` publicado con 14 medios.
- Los renders de página completa confirmaron tres XObjects sin contenido visible (p.41 img001, p.68 img002, p.73 img001). El recurso p.72 img002 corresponde a un QR visible y se decodificó como https://youtu.be/IfSSr1jprfs?si=5DtpX2IAdShgsib6. El primer PNG generado no era el QR; el siguiente run lo reemplazará con el recorte correcto.
- Los recursos duplicados se documentan para evitar duplicación visual; los dos medios nuevos (p.41 img003 y p.42 img001) ya están integrados en M4.
- No se publica ningún pinout como universal; se conserva el contexto específico de la fuente y el modelo.

## Cierre de cotejo PDF M4/M7 — MAN-PDF-MEDIA-M4-M7-001 (2026-12-06)
- Se integró en M4 el texto PDF de extensión del arnés y los cuatro puntos de localización de conexiones (switch/Push Start, clúster, fusilera y posapié/estribo).
- Se incorporaron las dos imágenes PDF que no estaban representadas:
- m4_puntos_conexion_arnes.jpg — SHA-256 be107d2c711d39fdfa4f20443f1c50b05c92c8a600a8408901d2e4ba9467c43e.
- m4_ruta_cableado_puerta_estribo.jpg — SHA-256 74b62e9560cd2b0349d7567d3b5dbb79df514a09248f0d4d7e82e18691bd6531.
- M7 conserva los recursos Ford Territory y motocicleta que ya estaban representados. Se añadieron los contextos PDF Yamaha WR155 e Italika DM150 a sus figuras existentes.
- El XObject QR de p.72 se extraía negro; el render de la página completa mostró el código legible. Se recuperó el QR mediante recorte de la página original renderizada y se vinculó al destino decodificado https://youtu.be/IfSSr1jprfs?si=5DtpX2IAdShgsib6. SHA-256 del PNG recuperado: ca644a5e30dbea1508bb4d292ba5ab089e89266ad2318d4ed554086b46edc5ce.
- p.41 img001, p.68 img002 y p.73 img001 no aparecen como contenido visible en el render de sus páginas; se registran como recursos sin contenido visible. p.72 img002 queda recuperado como QR.
- No se duplican los iconos, tablas, diagramas ni fotografías ya representados en M7.
- Respaldo M4: af81f3369aabf9c5dd55c2707208a1a94f54cb61. Respaldo M7: 6e91dcab58b4af3c8fcdedaa6452687e596d860c.
- Estado: migración de contenido y medios de este lote completada; Beta visual responsive pendiente.


## Incidencia de ejecución del integrador — run 47681791751 (2026-12-06)
- La extracción y los integradores previos finalizaron; el nuevo script recuperó el recorte QR, pero falló en el mensaje de log por una referencia residual a la variable pix (NameError). No se publicó el commit M4/M7 del script ni el artefacto histórico.
- Corrección aplicada: el log usa qr.width/qr.height. El siguiente run repetirá el integrador de forma idempotente y publicará los 37 medios históricos.

## Corrección de recuperación del QR Yamaha WR155 — 2026-12-06
- La primera ejecución tomó el rectángulo de la fotografía y no el QR; se detectó al inspeccionar el asset generado.
- Se corrigió el recorte: ahora se usa la región del código visible en el render completo de PDF p.72 a 3x, con margen blanco. La región se verificó y decodifica a https://youtu.be/IfSSr1jprfs?si=5DtpX2IAdShgsib6.
- Nuevo SHA-256 del QR recuperado: 04bddb72e6c61806dd1e1aa7257e63a15b98662a2bc1cf116d8ab3cc7e079d84.
- El enlace de M7 apunta al mismo destino decodificado. No se modifica el contenido del video ni se afirma que haya sido auditado externamente.


## PDF p.67 — rótulo Ford Territory (2026-12-06)
- Se añade a la figura F29 el rótulo de procedencia «Información obtenida del manual de usuario del vehículo Ford Territory 2025».
- Diferencia de orden para la auditoría visual: el PDF presenta F29 antes de RY02; el Word y M7 mantienen RY02 antes de F29. Se conserva por ahora el orden de Word y se deja registrada la discrepancia.

## Caption PDF Ford Territory 2025 — 2026-12-06
- Se preservó el rótulo de la página PDF que identifica la información como obtenida del manual de usuario del Ford Territory 2025; se añadió a la figura F29 ya integrada.
- El orden visual de las figuras difiere entre PDF y Word: el PDF presenta F29 antes de RY02; M7 conserva el orden Word (RY02 antes de F29). Registrar para comparación visual/editorial, sin reordenar en esta etapa.


## Resultado de inspección visual individual — 2026-12-06

Se inspeccionaron los 14 recursos del artefacto `main-pdf-m4-m7-media` (run `47678069602`, SUCCESS), con estas decisiones:

| Recurso PDF | Resultado de cotejo | Destino/decisión |
|---|---|---|
| p.41 img001 (124×121) | Recurso oscuro sin información visual recuperable en la extracción | No insertar por ahora; revisar render de página completa si el auditor detecta discrepancia |
| p.41 img002 | Símbolo de advertencia | Representado por `m7_advertencia_circuito.png`; no duplicar |
| p.41 img003 | Fotografía con puntos de conexión del vehículo | Representada en M4 por `m4_puntos_conexion_arnes.jpg` |
| p.42 img001 | Fotografía del recorrido del arnés en puerta/estribo | Representada en M4 por `m4_ruta_cableado_puerta_estribo.jpg` |
| p.67 img001–img002 | Tablas Ford Territory 2025 / referencia RY02-F29 | Figuras equivalentes ya integradas en M7; PDF las ordena F29→RY02, Word/M7 RY02→F29. Mantener registrada la diferencia para la auditoría/editoría; no reordenar aún |
| p.68 img001 | Fotografía de la fusilera física Ford Territory 2025 | Representada en M7 por `ford-territory-2025-fusilera-fisica.webp` |
| p.68 img002 | Recurso oscuro sin información visual recuperable | No insertar; revisar render de página completa si se requiere |
| p.68 img003 | Diagrama de relé con terminales 30/85/86/87/87a | Diagrama de la misma familia funcional ya representada en M7; verificar en auditoría visual si la composición/leyendas exactas coinciden. No tratar como pinout universal |
| p.72 img002 | Recurso oscuro sin información visual recuperable | No insertar; el QR Yamaha se recuperó separadamente desde el render de página completa y se decodificó al destino ya enlazado en M7 |
| p.72 img003 | Fotografía de localización del conductor en Yamaha WR155 | Representada en M7 por `m7_moto_kill_switch_arnes.png`; pie identifica WR155 y pide validar la versión atendida |
| p.73 img001 | Recurso oscuro sin información visual recuperable | No insertar; revisar render completo si es necesario |
| p.73 img002 | Fotografía del conector/circuito de Italika DM150 | Representada en M7 por `m7_moto_cdi_senal_apagado.jpg`; pie identifica DM150 y limita el ejemplo al caso ilustrado |
| p.73 img003 | Diagrama de relé con leyendas adicionales, incluida «No es necesario cortar ningún cable» | Candidato a figura exclusiva. No se da por duplicado hasta comparar la composición exacta con los diagramas actuales de M7; queda pendiente de integración o justificación explícita en la etapa de migración |

### Resultado
- 10 de los 14 recursos tienen contenido técnico/visual identificable; 9 se encuentran representados por figuras actuales equivalentes. El recurso p.73 img003 permanece como posible figura exclusiva pendiente de cotejo exacto.
- Los cuatro recursos oscuros no se eliminan de la fuente; solo se excluyen temporalmente de la publicación porque la extracción individual no aporta información visual legible. Las páginas completas quedan como evidencia para la etapa auditor/editor.
- El QR Yamaha fue recuperado de la página renderizada, decodifica a `https://youtu.be/IfSSr1jprfs?si=5DtpX2IAdShgsib6` y coincide con el enlace ya publicado en M7.
- El workflow de extracción finalizó SUCCESS (run `47678069602`) y Pages build/deploy para HEAD `c3c32fa9f1fc16d295655427adaa11130fab5450` finalizó SUCCESS (run `47683786933`).
- **Estado del lote: PARCIALMENTE COTEJADO; no cerrar hasta resolver p.73 img003 y hacer la comparación visual global de orden/figuras en fase auditor/editor.**


## Hallazgo de auditoría — PDF consolidado p.73 img003 (2026-12-06)
- Fuente: `Manual Borrador.pdf`, página 73, XObject `p073_img003_xref617.png` (69,768 bytes; SHA-256 `136db1811ae1fa26c4f9bd5e94303a331ed1355e7d4910b91987d35d02687681`).
- Contenido: diagrama de relé con las señales de ignición/apagado del GPS, terminales 30/85/86/87/87a y la leyenda «No es necesario cortar ningún cable».
- M7 ya tiene dos diagramas de relé cercanos al párrafo sobre señal Shock/Italika DM150, pero no se ha demostrado que reproduzcan todas las leyendas y la configuración de esta figura. La similitud de función no basta para declarar equivalencia.
- Hallazgo: posible omisión visual de un recurso fuente. Requiere migrar el PNG original a `assets/images` y ubicarlo junto al texto de señal Shock, con pie que limite el ejemplo a la configuración representada. No modificar ni generalizar terminales.
- Archivo HTML afectado: `modulos/modulo7.html`, bloque de «Señal de ahogador (Shock)», inmediatamente después del párrafo que exige que el relé corresponda al diagrama exacto del CDI/GPS y antes de los diagramas de interfaz existentes.
- Script reproducible afectado: `scripts/integrar_medios_pdf_m4_m7.py`; debe validar bytes y SHA-256 de la fuente antes de copiar el recurso y agregar la figura idempotentemente.
- Respaldo previo a cambios: M7 blob `f21d46006616373981628e0140f3aac1afb3920b`; script blob `e0abe3e7547fecc81a503fb51b3a7924c0fce490`.
- Riesgo: omitir la leyenda de «no cortar» pierde parte del contenido gráfico; interpretar el diagrama como universal puede inducir conexiones incorrectas. Mitigación: mantener texto/imagen originales y contexto explícito de configuración.
- Estado: hallazgo auditado; implementación pendiente.


## Resolución de p.73 img003 — decisión de migración (2026-12-06)
- Se inspeccionó la figura original de 69,768 bytes (SHA-256 `136db1811ae1fa26c4f9bd5e94303a331ed1355e7d4910b91987d35d02687681`).
- La composición incluye leyendas operativas adicionales y la indicación «No es necesario cortar ningún cable» que no están garantizadas por las figuras actuales. Se migra como recurso separado, junto al bloque de señal Shock/Italika DM150, sin reemplazar los diagramas existentes.
- El pie debe conservar el alcance de la configuración representada y evitar extrapolar terminales a otros relés/CDI.
- Implementación prevista en `scripts/integrar_medios_pdf_m4_m7.py` y `modulos/modulo7.html`; respaldos previos: script `e0abe3e7547fecc81a503fb51b3a7924c0fce490`, M7 `f21d46006616373981628e0140f3aac1afb3920b`.


## Incidencia de staging — run 47685986095
- El script generó las imágenes y terminó con PASS, pero el step de Git falló al hacer pull/rebase porque los dos nuevos PNG no estaban incluidos en la lista `git add`.
- Corrección en workflow: validar referencias HTML/archivos y agregar ambos assets al staging antes del commit.


## Incidencia de rebase — run 47686519302
- Staging corregido: ambos PNG y M7 quedaron incluidos en el commit local generado por el integrador.
- El rebase falló porque `extraccion/` mantiene artefactos no rastreados; se retira el pull/rebase y se conserva push directo fast-forward con control de concurrencia.


## Corrección final del flujo Git
- Se retiraron ambas llamadas a `git pull --rebase` de los pasos automáticos de integración; los artefactos temporales de extracción no deben intervenir en la actualización de la rama.

## Integración reproducible de diagrama PDF p.73 img003 — 2026-12-06
- Se incorporó el recurso original p.73 img003 (69,768 bytes; SHA-256 136db1811ae1fa26c4f9bd5e94303a331ed1355e7d4910b91987d35d02687681) como m7_moto_rele_sin_corte.png.
- Se conserva la leyenda fuente «No es necesario cortar ningún cable» y se limita la figura a la configuración ilustrada.
- No reemplaza ni altera los diagramas de relé existentes.


## Cierre de cotejo PDF M4/M7 (2026-12-06)
- Se inspeccionaron las páginas completas 41, 42, 67, 68, 72 y 73 del PDF consolidado. Los cuatro XObjects oscuros extraídos individualmente (p.41 img001, p.68 img002, p.72 img002 y p.73 img001) no aparecen como figuras visibles en los renders completos; no se omite contenido visible.
- M4 mantiene las figuras de puntos de conexión p.41 y tendido p.42. M7 mantiene advertencia, Ford Territory, Yamaha WR155, Italika DM150 y QR.
- Se añadieron a M7 dos recursos originales antes no referenciados: `m7_interruptor_ignicion_conectores.png` (histórico II p.25, 577,445 bytes; SHA-256 validado) y `m7_moto_rele_sin_corte.png` (PDF consolidado p.73, 69,768 bytes; SHA-256 validado).
- Integrador reproducible ejecutado en run `47687194942` SUCCESS; commit de integración `4ba87284b08a8085334fc4e878e56fbef21c9b23`; Pages build/deploy run `47687354139` SUCCESS.
- El lote de medios PDF M4/M7 queda migrado. Revisión de presentación y orden de figuras queda para auditoría/editoría global.
