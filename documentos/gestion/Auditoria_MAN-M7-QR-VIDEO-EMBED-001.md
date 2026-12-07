# Auditoría MAN-M7-QR-VIDEO-EMBED-001 — sustitución de QR por reproductores integrados

- Fecha: 2026-12-07.
- Rama: `redesign/manual-ux-2026-11-30`; HEAD auditado: `391d2cc8a37f5d77d22dd50dd4f391ad96c6aa45`.
- Archivo: `modulos/modulo7.html`; respaldo exacto previo (blob): `f50a9e255459b886d662eed4ef3305057d512852`.
- Requisito: sustituir imágenes QR que enlazan videos por reproductores integrados y reproducibles, conservando posición y contexto.

## Hallazgos
1. M7 contenía cinco apariciones QR: bomba tradicional, bomba tipo ignición, alimentación temporizada, ejemplo Yamaha WR155 y métodos de apagado en motocicletas.
2. Las cinco apariciones corresponden a cuatro IDs: `gukqmK_ywoU`, `Cn7qpCiL9WU`, `qtF-RcteLsk` e `IfSSr1jprfs`. Los videos temporizado/Sleep Mode comparten ID; Yamaha y métodos de apagado en motocicletas también comparten ID.
3. Existían cuatro reproductores (Sleep Mode, bomba tradicional, tipo ignición y motocicletas). Los de bomba tradicional/ignición estaban desplazados fuera de sus elementos de lista; no había reproductor en la posición del QR temporizado ni en la posición Yamaha.
4. `assets/css/style.css` define `.video-embed-block` y `.video-embed` (líneas 227–232): 16:9, max-width 900 px y adaptación móvil. No requiere cambios.
5. La auditoría previa `Auditoria_MAN-UX-PARTV-QR-011.md` verificó HTTP 200, elemento video y player ready para cuatro IDs; `playbackVerified=false`. No demuestra reproducción audiovisual manual.
6. La lista Beta previa marcaba conservar QR como imágenes. Ese criterio queda supersedido por el requisito del responsable del proyecto. Los archivos QR se conservan en el repositorio, pero dejan de mostrarse/referenciarse en M7.

## Controles
- Mantener reproductores independientes cuando un mismo video aparece en dos contextos; usar títulos descriptivos y enlaces de respaldo.
- Mantener `youtube-nocookie.com`, `loading=lazy`, título accesible, `referrerpolicy` y permisos de reproducción.
- No cambiar texto técnico, orden, destinos ni IDs; no eliminar archivos QR fuente.
- Reutilizar el CSS existente sin cambios.

## Verificación
- Revisión estática: cero referencias `video_qr`, seis iframes, cuatro IDs únicos y seis bloques adaptables.
- Pendiente Beta: pulsar Play en cuatro videos únicos y revisar 360/390/768/1366 px. No se declara reproducción audiovisual confirmada.
