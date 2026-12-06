# Auditoría — publicación selectiva de medios PDF de manuales de dispositivo

- Rama: `redesign/manual-ux-2026-11-30`.
- Fuente: `GPS Tracker ST.pdf` y `Dashcam_JC371_Manual_v2.pdf`.

## Resultado de extracción
- Workflow `47672550114` completó la extracción de las 14 fuentes y el inventario de medios: 752 filas, 330 imágenes PDF únicas, 261 medios DOCX auditados, 156 duplicados reutilizados y cero errores.
- El paso que copia los medios PDF únicos de ST/Dashcam falló por un delimitador TSV definido como cadena de dos caracteres; la extracción y los archivos fuente no fallaron.
- Corrección preparada: `delimiter=chr(9)` en el paso de selección y publicación. Debe confirmarse en el siguiente workflow.

## Alcance
- El artefacto selectivo debe contener las 4 imágenes únicas del PDF GPS Tracker ST y las 10 del PDF Dashcam.
- El recurso de Dashcam p.15 `p015_img002_xref146.png` (7,885 bytes; SHA-256 `544394cb2c45fbfdb46d2379b43570b352d65b6c41d0b1f277bd7ed0e2bb14aa`) es uno de los elementos que debe inspeccionarse.
- No se descarga el artefacto global de 241 MB; se conserva el método selectivo.

## Estado
- Extracción e inventario: PASS.
- Publicación selectiva: pendiente de nuevo run tras la corrección.
- Migración de cualquier imagen PDF única: pendiente de inspección y cotejo contextual.
