# Auditoría — P1 rediseño

| Fecha | Archivo | Hallazgo | Impacto | Estado |
|---|---|---|---|---|
| 2026-11-30 | index.html | Tarjetas y portada con reglas inline y paleta azul, títulos de módulo numéricos. | Jerarquía visual y mantenibilidad. | Modificado |
| 2026-11-30 | style.css | Estilos de acordeón/portal con tonos azules, espacios amplios, sin preferencia de movimiento reducido. | Consistencia, accesibilidad y móvil. | Modificado |
| 2026-11-30 | main.js | Acordeón sin atributos ARIA sincronizados. | Accesibilidad del estado. | Modificado |
| 2026-11-30 | modulo1-10.html | Encabezados largos/genéricos. | Navegación y legibilidad. | Modificado parcialmente |
| 2026-11-30 | documentos/Manual Borrador.pdf | Fuente documental de gran tamaño; no fue posible inspeccionar páginas e imágenes con la sesión de conector. | Cotejo preciso de contenidos, imágenes, QR y videos pendiente. | Beta/pendiente |
| 2026-11-30 | documentos/manual.pdf | Archivo registrado como 1 byte en el árbol; no es una fuente legible en el estado actual. | No puede cotejarse. | Pendiente |
| 2026-11-30 | índice TOC de modulo1.html | No se validaron exhaustivamente todos los anchors, QR y referencias de imagen por limitación de inspección. | Revisión de enlaces y contenido pendiente. | Beta/pendiente |

## Revisión comparativa
La interfaz de portada y hoja de estilo central se sustituyeron en la rama de trabajo. La comparación con el contenido base se realizó mediante lectura previa y hashes SHA de archivos al momento de cada actualización. No se dispone de ejecución local de navegador ni de backup en disco en esta sesión; el registro de base se mantiene en Git y los diffs de commits son comparables.
