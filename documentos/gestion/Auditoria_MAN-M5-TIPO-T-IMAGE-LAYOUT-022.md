# Auditoría — MAN-M5-TIPO-T-IMAGE-LAYOUT-022

- Fecha: 2026-12-16.
- Rama de trabajo: `redesign/manual-ux-2026-11-30`; `main` fuera del alcance.
- Solicitud: retirar `manual049.png` del manual web y del árbol actual del repositorio; presentar `m5_empalme_tipoT_1.png` a la izquierda del texto de §5.3.2, con el título alineado a la izquierda encima de la composición y una distribución horizontal 50/50.
- Archivos afectados previstos: `modulos/modulo5.html`, `assets/css/style.css`, y eliminación de `documentos/fuentes/manual/manual049.png`.
- Recursos comprobados en el árbol Git de la rama:
  - Imagen compuesta actual: `documentos/fuentes/manual/manual049.png`, blob `25ef4ae7733f598417453d9f501ab0bbedd2de5b`, 645192 bytes.
  - Imagen a utilizar: `assets/images/m5_empalme_tipoT_1.png`, blob `b7c7891957e3d38ef413c73f496910789ccfd6b3`, 673299 bytes.
- Hallazgo HTML: §5.3.2 tiene el título seguido de cuatro párrafos; la imagen compuesta aparece en una galería entre el tercer y cuarto párrafo. Se retirará esa figura y se agruparán los cuatro párrafos en una columna derecha junto a la imagen nueva a la izquierda. Se conservarán íntegros y en el mismo orden los cuatro párrafos.
- Hallazgo CSS: los estilos globales `.m5-splice-figure` y `.m5-splice-gallery` gobiernan figuras compartidas. No se modificarán; se añadirán clases específicas para §5.3.2.
- Dependencias e impacto: la figura antigua solo aparece como recurso en la sección 5.3.2 inspeccionada; el recurso nuevo existe en `assets/images`. El archivo fuente se eliminará del árbol actual por instrucción expresa. La historia Git previa no se reescribirá.
- Riesgo controlado: evitar alterar §5.3.1, §5.4, otros recursos fuente y reglas CSS compartidas.
- Validación prevista: referencia única a `m5_empalme_tipoT_1.png`; cero referencias a `manual049.png` en el HTML publicado; cuatro párrafos idénticos y en orden; título antes de la composición; figura izquierda y texto derecho en columnas iguales; HTML/CSS balanceados; comparación con respaldos y Code Review estático.
- QA visual real en navegador: pendiente; no se declarará ejecutado.
- Estado inicial: auditoría registrada antes de cambios.

## Implementación y cierre de validación estática
- Respaldo exacto previo de `modulos/modulo5.html`: blob `1f7775e9504bd9176ec5f81c95c9b88e6e92a361`; respaldo exacto de `assets/css/style.css`: blob `1d4e54a01bfafcb435863b3ce08d074cee92ae56`.
- HTML: reemplazada únicamente la composición de §5.3.2. El encabezado conserva el texto y usa la clase específica `.m5-type-t-heading`; la figura `m5_empalme_tipoT_1.png` precede al bloque de texto en la estructura HTML; los cuatro párrafos se conservan literalmente y en el orden original.
- CSS: reglas nuevas agregadas al final para columnas iguales 50/50, imagen al 100% del ancho disponible sin deformación y ajuste tipográfico móvil. Comparación confirma que todo el CSS anterior es idéntico al respaldo.
- Archivo retirado: `documentos/fuentes/manual/manual049.png`, blob previo `25ef4ae7733f598417453d9f501ab0bbedd2de5b`; eliminado del árbol actual. No quedan rutas de archivo que contengan `manual049` ni referencias en `modulos/modulo5.html`. El historial Git no fue reescrito.
- Recurso nuevo: `assets/images/m5_empalme_tipoT_1.png`, blob verificado previamente `b7c7891957e3d38ef413c73f496910789ccfd6b3`.
- Validación estática: PASS — una referencia a la imagen nueva; cero referencias a `manual049.png` en el HTML; cero rutas `manual049` en el árbol actual; cuatro párrafos idénticos; título sobre la composición; HTML balanceado; CSS agregado sin modificar reglas previas y llaves balanceadas.
- Code Review estático: PASS — sin cambios globales ni modificaciones fuera de §5.3.2 y los registros requeridos. No se detectan bloqueantes estáticos.
- QA visual real en navegador: pendiente; no se declara ejecutado.
- Commits: auditoría inicial `340b14379922a729e06171f847f1bd6ccf02f283`; respaldos HTML/CSS `bdaece648a94b625a6b3a663dac7a95739925fc0` / `a141c510d0d36183ed0e21367f10129e173627ed`; HTML `06bf60a0edd8f8b3d6e8120a749f4df35c832c36`; CSS `d0b957976b5111a4dc752ef2fde07b215e078449`; eliminación de imagen compuesta `1caa8b21c9c0657e010468ac41d89b04a5cda832`; changelog `08e901612f8a339393dc2bb8e5e5825294c5f574`.
