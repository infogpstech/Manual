# Checkpoint — 2026-12-09

- **Repositorio:** `infogpstech/Manual`
- **Rama de trabajo:** `redesign/manual-ux-2026-11-30`
- **Rama base protegida:** `main` — NO MODIFICAR.
- **HEAD de partida:** `2f27bf1e468c0a05168d62e8b884fad2e6473644`.
- **Regla visual vigente:** VIS-REF-001 en `documentos/gestion/Regla_visual_imagenes_referencia.md`. Aplicar a imágenes de referencia explicativas.
- **Criterio de aprobación del usuario:** omitir pruebas locales y visuales; comprobar sintaxis y diff/alcance, sin eliminar ni alterar código ajeno a la tarea.
- **Tarea:** MAN-M1-IMG-FLOW-003 — reubicar exclusivamente cuatro imágenes en M1: `m1_herramientas_necesarias_2.png`, `m1_herramientas_necesarias_4.png`, `m1_herramientas_necesarias_5.png` y `m1_herramientas_necesarias_6.png`.
- **Respaldo previo HTML:** blob `eefd3d7601175f80422c78bc3451ed6bbf87bd4a`.
- **Implementación:** cada imagen se integra en `.m1-tool-intro` a la izquierda del título/descripción inicial. Se conserva la ubicación de la imagen 6 dentro de la sección «Remachadora» sin modificar su contenido.
- **Límite estricto:** no modificar ninguna otra imagen, ruta, texto alternativo, CSS, JavaScript, advertencia ni texto técnico. Mantener los nombres y las rutas de los cuatro recursos.
- **Validación:** revisar etiquetas HTML del bloque y el diff para asegurar que solo se trasladaron las cuatro figuras y se actualizaron los registros. No ejecutar pruebas locales ni visuales.
- **Resultado:** APROBADO. Los cuatro bloques de sección tienen etiquetas `div` y `p` balanceadas; las cuatro etiquetas `img` están cerradas; cada recurso aparece exactamente una vez. La comparación de referencias `src` antes/después confirma que no se agregó, eliminó ni sustituyó ninguna otra imagen. La revisión del patch confirma que solo se movieron las cuatro figuras y se actualizaron los registros. No se ejecutaron pruebas locales ni visuales.
- **Commit:** `48492b3ed7a20cdcfe98aeeafce2623601483973`.
- **Siguiente paso:** continuar M1 aplicando VIS-REF-001 únicamente a las imágenes que el usuario indique.
