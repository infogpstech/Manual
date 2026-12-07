# Auditoría MAN-PARTE-IV-CUT-ENDS-001 — identificación de extremos del conductor

- Fecha: 2026-12-07.
- Fuente: Parte IV, párrafos 250–263; DOCX blob Git `8cd3a2a4a845585b8d93b209df58bc72fbb9642e`.
- Destino: M7, apartado de corte de ignición.
- M7 previo a esta tarea: blob `07fe776f0c5bdc2c1f19091753150d9ff1a47fec`.

## Hallazgo
La fuente describe que, después de separar y aislar los extremos del conductor, deben identificarse con un multímetro o probador de línea. El módulo ya incluye la precaución de aislamiento, pero no explica el paso de identificación de ambos extremos ni conserva la figura original image35 asociada a ese paso.

## Medio fuente
- Archivo: `word/media/image35.png`.
- Contexto OOXML: párrafo 263.
- Tamaño: 1,026,898 bytes.
- SHA-256: `ebf07867cc7bbbdf62e6c3401a43676f944209d3c565cd81ed63413d65edd72f`.
- Extracción selectiva: workflow run `47815186048`, artefacto pendiente de publicación.

## Restricciones
- No migrar el pinout 30/87a como asignación universal.
- No instruir pruebas de corte con el motor encendido.
- No deducir el lado de alimentación por color o posición; la identificación debe depender del diagrama OEM y del instrumento/procedimiento autorizado.
- No insertar image35 hasta inspeccionarla y descartar equivalencias visuales.

## Estado
Auditoría inicial completada; inspección visual e integración pendientes.


## Inspección visual y diseño de integración — 2026-12-07
- Artefacto selectivo run `47815186048`, ID `16057770927`; PNG 1,026,898 bytes, SHA-256 `ebf07867cc7bbbdf62e6c3401a43676f944209d3c565cd81ed63413d65edd72f`.
- La fotografía (1280 × 572 px) muestra un probador de línea aplicado a un conductor del arnés, con la punta iluminada. Contexto OOXML: párrafo 263, después de separar y aislar extremos.
- No se encontró equivalencia visual directa en el bloque de corte de ignición de M7.
- Se integrará después de la precaución existente, con pie que exige diagrama OEM e instrumento compatible.
- Se excluye la asignación genérica +12 V/30/87a y cualquier prueba de corte con motor encendido.
- Backup M7: blob `da8dc21d7e45ad5a91cf29ed6835beff04c04bb2`.

## Inspección visual de image35 — 2026-12-07
- La imagen original es una fotografía horizontal (1280 × 572 px) de un probador de línea aplicado a un conductor dentro del arnés, con la punta iluminada.
- El contexto OOXML confirma su asociación con el paso posterior a separar y aislar los extremos (párrafo 263).
- Tamaño (1,026,898 bytes) y SHA-256 coinciden con el DOCX; se conserva el PNG original, sin recorte, conversión ni recomposición.
- No se considera que la fotografía determine por sí sola la función o el lado de cada extremo. Se excluye el mapeo genérico +12 V/terminales 30 y 87a del texto fuente; se mantiene la identificación condicionada al diagrama OEM y al instrumento/procedimiento autorizado.
- No se detecta una equivalencia visual directa en el bloque de corte de ignición M7.
- Backup exacto M7 antes de integrar: blob da8dc21d7e45ad5a91cf29ed6835beff04c04bb2.


## Integración textual complementaria del paso de identificación — 2026-12-07
- El párrafo fuente 263 indica identificar cada extremo con multímetro o probador de línea después de separarlos y aislarlos.
- Se añade en M7 una instrucción contextual para identificar cada extremo con el diagrama OEM y un instrumento compatible, bajo el procedimiento aprobado.
- Se excluye la asignación automática +12 V/terminales 30 y 87a de la fuente por carecer de contexto universal de vehículo/relé y por estar expresamente bloqueada en la auditoría.
- No se añaden pruebas de corte con motor encendido ni identificación por color/posición.
- Backup exacto de M7 antes de este complemento: blob `650757544b444bd251e5fb56d44bb36561694e66`.
