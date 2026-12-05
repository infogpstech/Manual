# Auditoría — MAN-WORD-MIGRATION-002-PARTEII-V6-V8-TEXTO-001

- Fecha: 2026-12-05.
- Fuente: `documentos/fuentes/Manual Borrador_parte II.docx`, apartados V.6–V.8, párrafos 248–259; extracción del run `47522657129`, artifact `15933674195`.
- Destino: `modulos/modulo3.html`, bloque de inspección del tablero y funciones eléctricas previo a «3.1.7 Inspección interior».
- Alcance: migración textual y ubicación de figuras; no se modifica código productivo en esta reconciliación.

## Hallazgos de cobertura textual
1. **V.6 — testigos del tablero (párrafos 248–249):** M3 inspecciona el tablero, enumera Check Engine, control de estabilidad, TMS/TPMS, ABS, airbag, batería y presión de aceite, y ordena registrar los testigos que permanezcan encendidos después del arranque. Añade que esta observación no sustituye un diagnóstico mecánico/electrónico. Cobertura textual presente.
2. **V.7 — funciones eléctricas (párrafo 251):** la fuente pide revisar los componentes eléctricos, comunicar anomalías y registrarlas. M3 mantiene esa instrucción antes de la sección de funciones ilustradas. Cobertura textual presente.
3. **V.8 — aspectos y funcionalidades (párrafos 257–258):** M3 pide revisar las funciones disponibles y comunicar/registrar anomalías. Incluye dos figuras de controles y funciones del vehículo. Cobertura textual presente.

## Recursos visuales
- V.6: fuente `word/media/image25.png`, 148,181 bytes, SHA-256 `e465472c14e16dfd91019d3e76a0aa5ad5bb30ba39c7db5e65540183e3444609`.
- V.7: fuente `word/media/image26.png`, 306,804 bytes, SHA-256 `c2f882e0a7381f5717e4fbce3f929041151517e7bfcd9bc88e07035d61bb7d69`.
- V.8: `image27.png` y `image29.png` son duplicados exactos (622,800 bytes; SHA-256 `f41d1f489e5a24a39fb2495b0c3e6949c725616e4666148bf081e8735cb2cf02`); `image28.png` y `image30.png` son duplicados exactos (334,942 bytes; SHA-256 `10f1e7f6c980d443cb2e0d8d7213f03510e41cd9c3d67892fa891a0ad045dab9`). No duplicar los medios por nombre.
- M3 referencia figuras existentes de testigos y funciones interiores, pero no se ha completado la inspección visual lado a lado en este alcance.

## Resultado
- Migración textual V.6–V.8: COBERTURA PRESENTE; no se requieren inserciones textuales adicionales.
- Paridad visual de image25/image26/image27–image30: pendiente de comparación directa.
- No se declara verificación Beta física/responsive por esta auditoría.
