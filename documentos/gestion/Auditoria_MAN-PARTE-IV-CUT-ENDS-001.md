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
