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