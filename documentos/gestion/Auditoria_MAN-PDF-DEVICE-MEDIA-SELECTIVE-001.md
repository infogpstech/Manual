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


## Corrección de inventario tras inspección del artefacto (2026-12-06)
- **Total real:** 43 medios PDF únicos, no 14: 38 de `Dashcam_JC371_Manual_v2.pdf` y 5 de `GPS Tracker ST.pdf`. El primer recuento de 14 fue incorrecto y queda sustituido.
- Se inspeccionó la hoja de contacto y los recursos individuales del ST-907:
  - p.1 image1: fotografía interna del equipo (8,924 bytes, SHA-256 `a8101bdd233c87bfbb40dcd78e097a94d3822a21c8c8bc729d40f56fd1af7b61`); se integra en M11.
  - p.1 image2: diagrama del arnés; M11 ya tiene una figura equivalente, pendiente cotejo visual con el original PDF.
  - p.1 image3: logotipo; elemento de marca decorativo, no se inserta como contenido técnico.
  - p.2 image2: imagen negra sin información visible; no se migra como contenido.
  - p.2 image3: formulario con datos manuscritos de ejemplo; M11 ya muestra el formulario de trabajo sin datos manuscritos, por lo que no se duplica el ejemplo rellenado.
- Dashcam: 38 medios únicos; se observan diagramas de identificación de componentes, accesorios, cableado, fusileras, instalación y cámaras adicionales, además de imágenes de marca/registro. **No se consideran migrados** hasta cotejarlos uno a uno con los 33 medios raster del DOCX y las 29 referencias de imagen actuales de M12.
- PDF Dashcam p.15 image2 es el logotipo Tracklink; no es contenido técnico y no requiere una figura adicional en M12.
- El artefacto `device-docx-media` se añade para comparar las imágenes originales DOCX con los medios PDF únicos.
