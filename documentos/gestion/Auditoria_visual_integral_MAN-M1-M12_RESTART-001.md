# Auditoría visual integral — reinicio M1–M12

## Registro de sesión — 2026-12-09
### MAN-M1-IMG-FLOW-001 — figura del multímetro junto al texto

- **Módulo:** 1 — Introducción, §1.4 Herramientas y equipamiento técnico.
- **Archivos inspeccionados:** `modulos/modulo1.html`, `assets/css/style.css`, `assets/js/image-layout.js` y el recurso `assets/images/m5_multimetro_digital.png`.
- **Recurso:** `m5_multimetro_digital.png`; la referencia existe en el repositorio y el HTML apunta a la ruta correcta.
- **Hallazgo:** la figura estaba después del párrafo, en un contenedor independiente marcado `data-image-layout="static"`. La regla editorial común fija una altura de 260 px y no establece una composición conjunta con el texto. El script de disposición omite expresamente las figuras marcadas como estáticas.
- **Composición solicitada:** figura a la izquierda y título/descripción a la derecha, compartiendo el mismo espacio horizontal.
- **Impacto:** la imagen quedaba separada de la explicación y podía ocupar una franja vertical completa en móvil.
- **Corrección definida:** envolver figura y texto introductorio en una cuadrícula CSS específica del módulo 1; reservar una columna proporcional para la imagen y otra flexible para el texto. Mantener ambas columnas en móvil, limitar la altura de la imagen y conservar `object-fit: contain`.
- **Alcance:** solo la introducción de la figura del multímetro y sus estilos específicos. No alterar advertencias, contenido posterior, infografías ni estilos globales.
- **Respaldo previo:** blobs originales conservados por Git antes del cambio: `modulos/modulo1.html` = `eaf4b56db0e97b7f62e925d200eb02f3f20ab8ae`; `assets/css/style.css` = `760a578dc6cf217291652df4cb5c2ff93a3fb23e`.
- **Comparación de fuente:** la instrucción de disposición lateral se toma del criterio explícito de esta sesión. No se ha declarado una verificación de página fuente específica porque aún no se ha identificado la página exacta del multímetro en el documento de origen.
- **Pruebas:** inspección estática del DOM/CSS y comprobación de referencias de imagen. Render real en navegador y comparación visual multi-viewport pendientes; no se declara PASS visual hasta ejecutar esas pruebas.

## Criterios de revisión por módulo
- Comparar texto, imágenes, orden, dimensiones, alineación y relación de cada figura con su párrafo.
- Distinguir fotografías/figuras contextuales de infografías y formularios que deben conservar formato de página.
- Revisar escritorio, tablet y móvil; detectar imágenes rotas, recortes, deformaciones y desbordamiento horizontal.
- No eliminar ni sustituir recursos fuente por recreaciones.
