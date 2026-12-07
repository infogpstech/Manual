# Auditoría MAN-PARTE-IV-IGNITION-CUT-001 — ubicación y figuras del corte de ignición

- Fecha: 2026-12-07.
- Rama: `redesign/manual-ux-2026-11-30`; base protegida `main`.
- Fuente: `documentos/fuentes/Manual Borrador_parte IV.docx`, blob Git `8cd3a2a4a845585b8d93b209df58bc72fbb9642e`.
- Destino: M7, procedimiento de identificación y corte de ignición en vehículos con llave.
- Evidencia de extracción: artefacto `fuentes-texto-trazabilidad`, run `47740334163`; cotejo de texto fuente→HTML y del manifiesto de assets.

## Hallazgos confirmados

1. Parte IV, párrafo 229: indica una distancia mínima de 20 cm desde el conector más cercano para realizar el corte y facilitar la instalación, reduciendo el riesgo de dañar el arnés original. M7 no contiene la medida ni una indicación equivalente.
2. Parte IV, párrafo 230: describe como ubicaciones alternativas el reverso de la fusilera de cabina, detrás del clúster, detrás del radio o del módulo de control del aire acondicionado. M7 contiene orientación general, pero no conserva completa esta lista dentro del procedimiento de corte.
3. Parte IV, párrafo 232: contiene la figura original `image34.png` (998,173 bytes; SHA-256 `3cd143097b273cb310b0b3bec7cfd439eaca4874274f17470079cf67ed53080f`), asociada a la separación respecto del switch y a la identificación de los extremos.
4. Parte IV, párrafo 265: documenta el caso Ford Escape 2013–2019 con llave y tres posibles zonas de localización del conductor de ignición: switch, detrás del módulo de control del clima y fusilera detrás de la guantera. M7 no contiene este ejemplo.
5. El mismo párrafo contiene la figura original `image36.png` (702,303 bytes; SHA-256 `83fd187790f3114fe0bed1dddabea66bf84fe6fec4fa9c811db87f573b1796d4`).

## Inspección del módulo y riesgos

- M4 blob actual: `2a677c59a1dca8d718e3c08489de54f5ebc740e0`.
- M7 blob actual: `7e26eaa46f3e4274d2f0d4ddae6a77103a74e1b6`.
- Búsqueda literal en M4/M7: no aparecen «20 cm», «distancia mínima de 20» ni «Ford Escape 2013».
- El texto de Parte IV también contiene una prueba de corte con motor encendido y asignaciones de relé 30/87a. No se incorporan en esta tarea como procedimiento general: requieren auditoría técnica específica y no son necesarias para conservar el criterio de ubicación ni el ejemplo visual.
- La figura image34 debe revisarse para identificar qué detalles muestra; image36 debe confirmarse como figura contextual del Ford Escape. No se insertará ninguna figura antes de verificar sus bytes, dimensiones, contenido y equivalencia con assets actuales.

## Respaldo y estado

- Backup previo del workflow de extracción: se crea como blob Git antes de modificar el workflow.
- No se modifican todavía M4 ni M7.
- **Resultado:** dos brechas textuales/visuales confirmadas; inspección de los binarios originales pendiente.

## Inspección visual e integración (2026-12-07)
- image34: fotografía original de arnés/conexiones detrás del tablero junto a la fusilera; 1280 × 573 px, RGB. Se conserva completa.
- image36: diagrama original de Ford Escape 2013–2019 con tres ubicaciones numeradas; 886 × 571 px, RGBA. Se conserva completo.
- Tamaños y SHA-256 coinciden con el DOCX; no se transforman ni recortan los PNG.
- Ambas figuras se integran en M7, en orden y junto al texto correspondiente.
- Se excluye de este lote la prueba de corte con motor encendido y el pinout 30/87a genérico por requerir revisión técnica independiente.
- Backup M7 previo: blob 7e26eaa46f3e4274d2f0d4ddae6a77103a74e1b6.


## Verificación de implementación — 2026-12-07

- Commit de integración: `ad25f49796738d7ad1d10f79ad5502b66960cb71`.
- Workflow run `47813044576`: SUCCESS; sin pasos fallidos.
- M7 blob posterior: `97ea05ac10a4156426e05a70968cf5dbf42a8c90`.
- Se verificaron las dos referencias únicas, la existencia de ambos PNG y la coincidencia de tamaño/SHA-256 con la fuente.
- El diff productivo se limitó a M7 y los dos assets originales; registros de auditoría, plan, Beta, tareas y checkpoint se actualizaron.
- La prueba automatizada no sustituye la revisión visual real en navegador móvil/escritorio.


## Figura adicional identificada — image35 (2026-12-07)
- Parte IV, párrafo 263, acompaña la identificación de extremos del conductor mediante multímetro o probador de línea.
- Tamaño 1,026,898 bytes; SHA-256 `ebf07867cc7bbbdf62e6c3401a43676f944209d3c565cd81ed63413d65edd72f`.
- No se integra hasta inspeccionar visualmente su contenido y descartar equivalencia con assets actuales.
