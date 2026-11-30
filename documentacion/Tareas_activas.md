# Tareas activas

## MAN-UX-001 — Rediseño, navegación y actualización del manual
- **Fase:** P1 — Análisis, documentación e implementación
- **Estado:** En curso
- **Requisitos iniciales:** mejorar presentación y distribución; nombrar módulos por tema; títulos breves; reparar TOC y enlaces internos; actualizar contenido a partir de `manual/documentos/`; ajustar posición y tamaño de imágenes; reemplazar QR por enlaces o video embebido cuando sea viable; responsive móvil/escritorio.
- **Requisitos derivados de análisis comparativo:** navegación clara y consistente; índice accesible; jerarquía visual; contenidos responsivos; controles de lectura con estado visible; enlaces semánticos; navegación móvil compacta; accesibilidad básica (contraste, foco, alt text); minimización de carga y espacio desperdiciado. Referencias de patrones: manuales web de fabricantes, documentación modular, sitios de documentación técnica con índices persistentes y contenidos responsive. La consulta web externa no estuvo disponible en esta sesión; estos hallazgos son criterios de diseño, no afirmaciones verificadas sobre plataformas concretas ni testimonios.
- **Auditoría:** index.html utiliza estilos inline duplicados y tarjetas con tonos azules/sombras; style.css mantiene color azul como dominante, imágenes con márgenes generosos y navegación genérica; los módulos usan títulos numerados poco informativos; módulos 6, 8 y 9 presentan contenidos breves; el módulo 1 contiene TOC y anchors que requieren validación; el archivo de fuente PDF en documentos no pudo inspeccionarse visualmente desde el conector.
- **Plan:** Plan_implementacion_P1.md
- **Implementación:** reducir estilos inline de portada, mejorar tarjetas, navegación, header/footer, CSS responsive, títulos y documentación de control.
- **Beta:** validar enlaces, imágenes, vista móvil y video/QR. Las verificaciones que requieren servicios desplegados quedan en beta y no bloquean esta fase.
- **Pendientes:** cotejo completo de contenidos e imágenes con PDF fuente; validación visual de todos los anchors y QR/video; pruebas beta en navegador real.

## MAN-UX-002 — Normativa y control documental
- **Fase:** P1
- **Estado:** En curso
- **Requisitos iniciales:** crear reglas internas de checkpoint, tareas, planes y changelog; proceso cíclico con investigación, auditoría, plan, respaldo, checkpoint, implementación, comparación, CodeReview, pruebas, changelog, limpieza y checkpoint final.
- **Requisitos derivados:** trazabilidad, registro incremental, límites documentales, documentación separada por fase, evitar duplicación CSS, estilo sobrio y botones compactos.
- **Pendientes:** revisar cumplimiento operativo en ciclos futuros.

## Gestión del registro
No eliminar registros. Al superar 10,000 caracteres, abrir `Tareas_activas_2.md` y siguientes, manteniendo este índice de archivos.
