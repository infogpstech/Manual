# Auditoría — MAN-UX-RECEPTION-IMG-009F: idempotencia del formulario
Fecha: 2026-12-03
Rama: redesign/manual-ux-2026-11-30
HEAD auditado: d0741b5885f79fbcc2f63f33aaaf24bb2cdb7eaa

## Hallazgo
El integrador compara una inserción HTML exacta que ya no coincide con M3 porque después se añadió el enlace accesible «Ver formulario ampliado». Al no reconocer el estado completo, puede volver a insertar el formulario y duplicar el recurso.

## Evidencia
- M3 contiene una única imagen `m3_formato_orden_trabajo_recepcion.webp` en el contenedor `.img-formato-orden-trabajo` y un enlace ampliado seguro `target="_blank"`, `rel="noopener noreferrer"`.
- image12.png e image13.png se registraron como duplicados exactos (SHA-256 `97e8f40d7ff0be8aa553656f4145e8e87608e668c43591ab0e348457a64d68e8`, 1294×1112).
- El recurso WebP ya existe y la tarea 009F se completó previamente con QA 47125309976 y Pages 47125307949 SUCCESS.
- Respaldo exacto del script: blob 21417d5eec9bbe55ba8ceb05c1b2de216c62bed4.

## Corrección
El script pasa a auditar: hash y dimensiones de ambos duplicados, WebP 1200×1031, imagen única con alt, contenedor, enlace ampliado único y atributos seguros, CSS, IDs e infografías circundantes. No reescribe M3/CSS/assets ni crea commit funcional.
Se agrega el script a on.push.paths y py_compile.
Code Review estático preliminar; py_compile y workflow pendientes.
