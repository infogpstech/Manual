# Plan — MAN-PDF-MEDIA-M4-M7-001

- Rama: `redesign/manual-ux-2026-11-30`; base protegida `main` sin modificar.
- Fuente: `documentos/fuentes/Manual Borrador.pdf`, páginas 41–42 y 67–73.
- Destinos: M4 (tendido del arnés) y M7 (localización de ignición, ejemplo Ford Territory y motocicletas).

## Inventario y primer cotejo
- 14 recursos PDF únicos en las páginas seleccionadas.
- p.41: img001 es completamente negro (314 B); img002 es el icono de advertencia ya representado por `warning_icon1.png`/M7; img003 es un diagrama de localización de puntos de acceso en el vehículo, sin figura equivalente localizada en M4.
- p.42: img001 es una fotografía de ruta del cableado en zona de puerta/estribo; no hay figura equivalente localizada en M4.
- pp.67–68: tablas/diagrama RY02, F29 y foto de fusilera coinciden visualmente con tres assets Ford Territory ya integrados en M7. El diagrama de relé p.68 img003 coincide con `m7_rele_ignicion_bobina_diagrama.png`.
- p.72 img003 coincide visualmente con `m7_moto_kill_switch_arnes.png`; el texto PDF añade el contexto específico Yamaha WR155. p.72 img002 es completamente negro (1585 B).
- p.73 img002 coincide con `m7_moto_cdi_senal_apagado.jpg`; img003 coincide con `m7_rele_interfaz_senal_positiva.png`. img001 es completamente negro (1173 B).
- p.68 img002 también es completamente negro (1109 B).

## Verificación obligatoria de recursos negros
Los renders de página completa confirmaron que p.41 img001, p.68 img002 y p.73 img001 no contienen información visible. El XObject p.72 img002 se extraía negro, pero el render de la página muestra un QR legible y se decodificó su destino. El primer asset generado tomó la fotografía por un rectángulo de XObject incorrecto; el script se corrigió para recortar la región QR del render completo.

## Implementación prevista
1. Confirmar con renders la apariencia de los cuatro recursos negros.
2. Incorporar los dos recursos aparentemente nuevos (p.41 img003 y p.42 img001) con bytes originales, proporción y contexto; verificar nuevamente duplicidad antes de publicar.
3. Añadir a la figura ya existente de Kill Switch el contexto Yamaha WR155 que aporta el PDF, sin presentarlo como método universal.
4. Mantener como representados los recursos Ford Territory y los diagramas/fotografías de motocicleta que coinciden con assets actuales; no duplicarlos.
5. Actualizar registros y checkpoint en el commit de cierre.

## Estado
La extracción selectiva y los renders de página completa completaron en run `47679120901`. Se confirmó la correspondencia visual de los recursos existentes y se identificaron dos imágenes PDF nuevas para M4, el contexto Yamaha WR155 y el QR del video. Integración M4/M7 ejecutada; el QR debe reemplazarse por el recorte corregido en el siguiente run. Beta visual pendiente.

## Cierre de integración — 2026-12-06
- Texto e imágenes de extensión/tendido del arnés de páginas 41–42 integrados en M4.
- Yamaha WR155 e Italika DM150 identificados como ejemplos específicos en M7; QR de Yamaha identificado y enlazado; el asset se corrige desde el render completo porque el primer recorte tomó la fotografía.
- Recursos restantes cotejados como duplicados de assets existentes o sin contenido visible en la página renderizada.
- Migración del lote completada. Pendiente Beta visual móvil/escritorio y verificación de lectura del QR desplegado.


## Incidencia de ejecución del integrador — run 47681791751 (2026-12-06)
- La extracción y los integradores previos finalizaron; el nuevo script recuperó el recorte QR, pero falló en el mensaje de log por una referencia residual a la variable pix (NameError). No se publicó el commit M4/M7 del script ni el artefacto histórico.
- Corrección aplicada: el log usa qr.width/qr.height. El siguiente run repetirá el integrador de forma idempotente y publicará los 37 medios históricos.

## Corrección de recuperación del QR Yamaha WR155 — 2026-12-06
- La primera ejecución tomó el rectángulo de la fotografía y no el QR; se detectó al inspeccionar el asset generado.
- Se corrigió el recorte desde la región del código visible en el render completo de PDF p.72 a 3x, con margen blanco.
- Nuevo SHA-256 del QR recuperado: 04bddb72e6c61806dd1e1aa7257e63a15b98662a2bc1cf116d8ab3cc7e079d84; destino decodificado: https://youtu.be/IfSSr1jprfs?si=5DtpX2IAdShgsib6.


## PDF p.67 — rótulo Ford Territory (2026-12-06)
- Se añade a la figura F29 el rótulo de procedencia «Información obtenida del manual de usuario del vehículo Ford Territory 2025».
- Diferencia de orden para la auditoría visual: el PDF presenta F29 antes de RY02; el Word y M7 mantienen RY02 antes de F29. Se conserva por ahora el orden de Word y se deja registrada la discrepancia.

## Caption PDF Ford Territory 2025 — 2026-12-06
- Añadido el rótulo fuente del manual de usuario Ford Territory 2025 a la figura F29.
- Se registra una diferencia de orden: PDF F29→RY02; Word/M7 RY02→F29. Se conserva el orden Word para revisión en la etapa auditor/editor.


## Inspección de los 14 recursos — resultado (2026-12-06)
- Artefacto `main-pdf-m4-m7-media` del run `47678069602` inspeccionado individualmente.
- M4: puntos de conexión p.41 y ruta de cableado p.42 ya están representados por figuras actuales.
- M7: símbolo de advertencia, tablas/relés Ford Territory, fusilera física, foto Yamaha WR155 y foto Italika DM150 están representados. QR Yamaha fue recuperado desde el render completo, decodificado y coincide con el enlace del módulo.
- Diferencia de orden Ford: PDF F29→RY02; Word/M7 RY02→F29. Se conserva pendiente para auditoría/editoría, sin alterar el orden durante migración.
- Cuatro recursos oscuros no aportan información visual recuperable al extraerlos individualmente; se conservan como pendientes de contraste contra render de página completa.
- p.73 img003 contiene un diagrama de relé con leyendas adicionales (incluye «No es necesario cortar ningún cable»). Su equivalencia exacta con los diagramas M7 no está demostrada: cotejar e integrar si es exclusivo.
- Estado: cotejo parcial; no cerrar este lote hasta resolver p.73 img003 y revisar los recursos oscuros en el render completo.
