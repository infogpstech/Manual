# MAN-UX-IMG-FLOW-003 — fase semántica de figuras y leyendas

- Fase: UX100.
- Estado inicial: implementación contextual previa y pruebas estáticas existentes; pendiente completar auditoría semántica de los diez módulos.
- Requisito derivado: las leyendas de figuras deben permanecer visualmente asociadas a su imagen; una leyenda en cursiva dentro del párrafo adyacente impide aplicar float a la figura.
- Auditoría: 97 figuras .img-container en M1–M10: M1 0, M2 15, M3 30, M4 15, M5 27, M6 1, M7 9, M8–M10 0. De ellas, 14 son hijas directas de .text-block, seis están anidadas en descendientes de .text-block y 77 están fuera. Se detectó un caso en M5: m5_multimetro_digital.svg, seguida por la leyenda en cursiva «Ilustración referencial; el diseño y las funciones pueden variar según el modelo».
- Plan: documentos/gestion/Plan_implementacion_UX100.md.
- Alcance de implementación: detectar un EM en el párrafo hermano inmediato anterior o posterior y mantener la figura en bloque. No cambiar HTML, texto, assets, orden DOM ni CSS.
- Pendiente: respaldo SHA del JS, implementación, pruebas Node/harness, Code Review, comparación y QA visual real responsive. No cerrar la tarea antes de la validación visual.
