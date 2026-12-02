# Plan UX083 — revisión cruzada de seguridad Partes IV–VI

**Tarea:** MAN-SRC-011-P  
**Fase:** auditoría P0 de procedimientos técnicos  
**Rama:** `redesign/manual-ux-2026-11-30`  
**Commit de inicio:** 282fd0d89e59c928821c6183aa41cca354163bb9

## Fuentes y evidencia
- Artifact GitHub Actions: 15602995648; ZIP SHA-256 `a0a66e1644477cd272bea430ed4e591263d592e7c645402b8115e5c8051e34a4`.
- DOCX Partes IV, V y VI, secciones 2.9, 3–6 y 6.5.1–6.10.
- M7 blob `f2a07294533cfc709e2d1d330e17dbede6c4c94d`; M9 blob `bef3fddd9d9c16334f266d02fc1c73a805a8ebb6`; M4 blob `5a265bad08b99fcd3a85c0040a976faa5343e710`; M2 blob `aff9be2533c5a0c5d62c740740e974f6b0f64c66`.

## Hallazgos
- M7 contiene instrucciones históricas para relés, caso L200 y motocicletas, además de una prueba de corte invasiva; las advertencias generales al final no retiran esos pasos.
- M9 tiene criterios generales de factibilidad, pero no toda la lista de modelos restringidos de la fuente. No añadirla sin cotejo de año/versión/OEM.
- M2/M4 cubren periféricos, arnés y terminales en forma general; no prueban por sí mismos pinouts específicos de micrófono, altavoz, antena o vehículo.
- Push Start, bomba, ignición, BCM, arranque, CDI, fusibles, alimentación y apertura de seguros tienen dependencias técnicas y riesgo de fallas/apagado no previsto.
- Micrófono: falta política explícita de consentimiento/aviso, acceso y retención de audio.

## Decisión
La auditoría queda registrada, sin cambios funcionales. No modificar ni ampliar procedimientos eléctricos/de bloqueo sin ficha/diagrama OEM por modelo, año, versión y mercado y aprobación del responsable técnico. No tratar las advertencias genéricas como sustituto de una revisión de las instrucciones heredadas.

## Verificación y siguiente
- Confirmar que la matriz K refleje cada estado parcial/bloqueado.
- Mantener la prueba invasiva de corte y relés 85/86/L200 como P0 pendientes de corrección autorizada.
- No declarar cierre de la auditoría completa Partes IV–VI hasta mapear cada requisito y medio.

## Resultado
- La matriz K incorpora la revisión dirigida de los procedimientos críticos de Partes IV–VI.
- Se registra que las advertencias generales de M7 no eliminan las instrucciones técnicas heredadas.
- No se modifica código ni se declara aprobada ninguna conexión o procedimiento.
- La auditoría exhaustiva de Partes IV–VI permanece abierta.


## Actualización de auditoría — 2026-12-02
- Se cotejaron los blobs actuales M2/M4/M7/M9; la matriz K ya refleja los estados generales de Parte IV–VI.
- M7 conserva la prueba invasiva de ignición en líneas 367–370 (la referencia previa línea 361 quedó desplazada), además de instrucciones de relé/L200 en líneas 120–139 y método de motocicleta en líneas 168–180.
- La afirmación «el corte de motor de arranque es el más seguro en carretera» carece de validación comparativa y no debe tratarse como regla universal.
- M9 mantiene evaluación general de factibilidad y suspensión, sin lista específica de modelos.
- M2/M4 no resuelven la gobernanza/privacidad de audio.
- **Resultado:** revisión cruzada dirigida actualizada; la auditoría exhaustiva de Partes IV–VI sigue abierta. No se modifica código ni contenido técnico; los bloqueos OEM/P0 continúan.
