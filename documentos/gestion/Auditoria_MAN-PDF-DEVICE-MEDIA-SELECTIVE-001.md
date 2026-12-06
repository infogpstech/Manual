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


## Cierre de cotejo de medios ST-907 / Dashcam (2026-12-06, run 47674695819)

### Dashcam JC371
- Inventario PDF: 38 recursos únicos; Word: 33 imágenes raster y un medio WDP. El cotejo de hojas de contacto y de recursos individuales identifica 28 figuras técnicas/funcionales útiles, que corresponden a las 28 imágenes WebP únicas integradas en M12 (29 referencias HTML, una repetición del mismo recurso).
- Los 10 recursos PDF restantes se clasifican como no migrables: dos logotipos Tracklink (p.1 y p.15) y ocho recursos negros/transparentes sin información visual útil (p.9, p.10 y p.12). Se evita duplicar marcas o insertar elementos vacíos.
- Las figuras técnicas cubren unidad y componentes, accesorios, diagrama de cableado, ubicación, fusilera, tendido de cableado, montaje de cámaras, aplicaciones en camiones, indicadores LED, vista posterior del equipo y formulario de trabajo.
- PDF p.15 contiene el texto completo de Consideraciones finales; el contenido ya está en M12. El recurso gráfico de esa página es únicamente el logotipo.
- DOCX: 69 bloques; los dos candidatos automáticos de omisión (tabla/encabezado 1.2 LED) están presentes en M12. PDF: 56 bloques; el candidato de omisión 1.2 también está presente. El resto de diferencias son coincidencias exactas, paráfrasis o candidatos que requieren juicio semántico, no omisiones confirmadas.

### GPS Tracker ST-907
- PDF: 5 recursos únicos; Word: 3 imágenes. M11 conserva el diagrama del arnés y el formulario de orden de trabajo, y añade la fotografía interna del dispositivo extraída del PDF p.1 image1 (SHA-256 `a8101bdd233c87bfbb40dcd78e097a94d3822a21c8c8bc729d40f56fd1af7b61`). El logotipo y la imagen negra sin información se excluyen; el formulario manuscrito se representa mediante el formulario de trabajo sin datos de ejemplo.
- El texto sobre alimentación independiente, pines, registro R2 y prueba limitada a ubicación está en M11. La referencia de pines 30/87a se expresa como no utilizados en la configuración documentada, no como pinout universal.
- DOCX: 7 bloques y PDF: 8 bloques; el comparador no marcó omisiones posibles. El texto específico del PDF sobre pines y ubicación de la orden se cubre en M11.

### Publicación y pruebas
- Run de extracción e integración `47674695819`: SUCCESS; publicó `device-pdf-unique-media`, `device-docx-media` y `fuentes-texto-trazabilidad`; integradores ST-907 y Dashcam JC371 SUCCESS.
- Commit M12: `e492fe9ab3497bdeefd7510997113395890f898f`.
- Commit M11: `0472e663a16711a89f550e21023afbfdd470a45d`.
- Build/deploy Pages: run `47674857613` SUCCESS.
- Estado: cotejo textual y visual de medios de estos dos manuales completado en esta fase de migración. La auditoría visual/editorial global de presentación sigue aplazada hasta cerrar las otras fuentes.
