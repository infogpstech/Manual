# Auditoría MAN-DOCX-NONSTANDARD-OOXML-003 — contexto e integración de medios

Fecha: 2026-12-06
Fuente de evidencia: artefactos `docx-nonstandard-reference-audit` y `docx-media-nonstandard`, run 47695747574.

## Contexto OOXML recuperado

- Parte II `rId13` (`hdphoto1.wdp`): párrafo OOXML 151, bajo el rótulo «Relay 12v o 24V» / «Otros materiales utilizados». Se integra como referencia física en M7.
- Parte II `rId16` (`hdphoto2.wdp`): párrafos 151, 189 y 302; SHA-256 idéntico al icono de advertencia de Parte I. Se excluye como duplicado.
- Parte II `rId19` (`hdphoto3.wdp`): párrafo OOXML 186, «1.2. Formulario de Tracklink». Es un formulario de marca ya representado por el formato limpio de M3; no se duplica.
- Parte II `rId25` WMF y `rId28` EMF: párrafos OOXML 253, 259, 261, 285 y 287, dentro del protocolo de inspección y encendido. Las figuras equivalentes están representadas en M3; no se duplica el medio vectorial.
- Parte III `rId23` (`hdphoto1.wdp`) y `rId25` (`hdphoto2.wdp`): párrafo OOXML 108, junto al texto «Brillo del Probador de Línea». La fotografía de brillo tenue ya está representada por `m2_prevencion_de_corto_circuito_3.png`; se integra la vista de brillo alto en M7 para conservar la comparación de la fuente.
- Parte III `rId27` (`hdphoto3.wdp`): párrafo OOXML 109, inmediatamente después del texto de selección de relé 12V/24V. Se integra la fotografía de los dos relés y sus marcados.

## Recursos integrados en M7

| Asset | Fuente | SHA-256 WDP |
|---|---|---|
| `m7_rele_carcasa_sellada.png` | Parte II `hdphoto1.wdp` | `f0302b52392787a4753a42e271fb12f0ac1d4acbbe5d04197b9645a02e80cef2` |
| `m7_probador_linea_brillo_alto.png` | Parte III `hdphoto1.wdp` | `f11933e526214e9a754d93f274213fd5349568db15741b1417992b8f214e78d7` |
| `m7_reles_prolink_12v_24v.png` | Parte III `hdphoto3.wdp` | `85b0301e96ba87b41a0fd565f05064039444136d7a1033e7ca84b2f0ad9b6753` |

## Exclusiones justificadas

- Dashcam JC371 WDP: logotipo de Tracklink, ya cubierto por la identidad visual común.
- GPS Tracker ST WDP: formulario de servicio diligenciado; se conserva el formato limpio de M11 y no se publica la copia con datos manuscritos.
- Parte I WDP y Parte II `hdphoto2`: mismo icono de advertencia (SHA-256 `8bc29505ea87bb8c6b759b513c9e41aa89b4a45598773f846fa717b026e3cebf`).
- Parte II `hdphoto3`: formulario Tracklink anotado, ya cubierto por el formato limpio de M3.
- Parte III `hdphoto2`: vista tenue del probador, visualmente equivalente a `m2_prevencion_de_corto_circuito_3.png`.
- WMF/EMF de Parte II: material de inspección/encendido con equivalencia visual ya representada en M3.

## Observación para la fase auditor/editor

La fuente relaciona el brillo de un probador de línea con la estimación de voltaje y la selección de relé. Se conserva la referencia visual para completar la migración, pero la afirmación técnica debe verificarse antes de la edición final; el brillo no debe presentarse como medición cuantitativa de voltaje sin validación.

## Verificación

- Los tres WDP integrados se verifican por SHA-256 antes de convertirlos.
- La conversión se realiza desde el archivo fuente WDP, sin modificar los originales.
- La inserción en M7 es idempotente y comprueba los anclajes HTML.
- Pendiente: ejecución de workflow, HTML5/Pages y revisión visual Beta.
