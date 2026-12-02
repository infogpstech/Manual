# MAN-UX-IMG-FLOW-003 — fase semántica de figuras y leyendas

- Fase: UX100.
- Estado inicial: implementación contextual previa y pruebas estáticas existentes; pendiente completar auditoría semántica de los diez módulos.
- Requisito derivado: las leyendas de figuras deben permanecer visualmente asociadas a su imagen; una leyenda en cursiva dentro del párrafo adyacente impide aplicar float a la figura.
- Auditoría: 97 figuras .img-container en M1–M10: M1 0, M2 15, M3 30, M4 15, M5 27, M6 1, M7 9, M8–M10 0. De ellas, 14 son hijas directas de .text-block, seis están anidadas en descendientes de .text-block y 77 están fuera. Se detectó un caso en M5: m5_multimetro_digital.svg, seguida por la leyenda en cursiva «Ilustración referencial; el diseño y las funciones pueden variar según el modelo».
- Plan: documentos/gestion/Plan_implementacion_UX100.md.
- Alcance de implementación: detectar un EM en el párrafo hermano inmediato anterior o posterior y mantener la figura en bloque. No cambiar HTML, texto, assets, orden DOM ni CSS.
- Pendiente: respaldo SHA del JS, implementación, pruebas Node/harness, Code Review, comparación y QA visual real responsive. No cerrar la tarea antes de la validación visual.


## Resultado de implementación — MAN-UX-IMG-FLOW-003 / UX100 (2026-12-02)
- Se inspeccionaron las 97 figuras y se corrigió el único caso candidato a float con leyenda adyacente: m5_multimetro_digital.svg.
- image-layout.js ahora detecta un elemento EM en el párrafo hermano inmediato anterior o posterior; la figura queda en bloque mediante figure-block-context.
- No se modificaron HTML, CSS, texto, assets, rutas ni orden DOM.
- Respaldo exacto: blob SHA d645db8af11fbcfd521971dc37901199414f2400.
- Pruebas: node --check PASS; harness DOM 6/6 PASS para leyenda, float sin leyenda, imagen horizontal, dimensiones desconocidas, contexto lista/heading y secuencia.
- Code Review estático: 0 blocking, 0 non-blocking; heurística conservadora documentada.
- **Pendiente:** QA visual real desktop/tablet/móvil; revisar que la leyenda permanezca junto a la imagen en navegador. No cerrar la tarea hasta ejecutar esa prueba.
