# Auditoría — MAN-UX-PARTV-IMG-006C: recursos Sleep Mode y testigo de motor
Fecha: 2026-12-03
Rama: redesign/manual-ux-2026-11-30
HEAD auditado: 5a2d16589d79a2b55a16db4f90b6651f1351491e

## Hallazgo
El integrador antiguo pretende publicar una imagen compuesta de varios candados (m7_sleep_mode_locks.webp), pero el usuario confirmó que esa extracción está recortada/incorrecta. El proyecto ya retiró el WebP compuesto y mantiene los dos PNG individuales lock/unlock inline en M7. El testigo de motor WebP ya está publicado.

## Evidencia y decisión
- M7 contiene m7_sleep_mode_locks.png y m7_sleep_mode_unlocks.png como iconos inline en §7.2.1/§7.2.2, con alt específicos.
- M7 contiene m7_testigo_motor.webp con alt descriptivo en su contexto de avería.
- La tarea MAN-UX-IMG-LOCK-001 registra la retirada del WebP compuesto y la conservación de los dos PNG individuales; el asset compuesto fue eliminado en commit 786431b9712167b1e1303ae3e864eaca59a8b180.
- La tarea MAN-UX-INDICATORS-001 confirma QA Chromium M3/M7, imagen de testigo motor visible y cero imágenes rotas/alt ausentes.
- Respaldo exacto del script: blob 32ef4beddc6a1a65f8505f5ba91b7d411148b99c.

## Corrección
- El integrador se convierte en auditor idempotente sin escritura.
- Verifica hash de fuente image14, PNG lock/unlock legibles, WebP de motor legible, tres referencias únicas con alt exacto, IDs únicos y CSS balanceado.
- Bloquea cualquier reaparición del WebP compuesto, tanto como referencia como archivo publicado.
- No procesa image13 compuesta, no sobrescribe assets ni altera M7.
- Se agrega el script a on.push.paths y py_compile.

## Validación
- Run previo 47131638220 no llegó a M7 porque falló el integrador M5; no hay QA actual de este script.
- py_compile y workflow completo pendientes.


## Validación final (2026-12-04)
- Workflow `47132382449` SUCCESS. `py_compile` del script y ejecución del auditor de M7 incluidos.
- Log del auditor confirma: iconos PNG lock/unlock individuales y testigo WebP validados; imagen compuesta excluida; sin escritura.
- Los integradores y la auditoría de paridad del workflow completaron SUCCESS; artefactos de extracción/trazabilidad publicados.
- MAN-UX-PARTV-IMG-006C COMPLETADA.
