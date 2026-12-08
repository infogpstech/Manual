# Checkpoint único — ejecución del plan general de implementación

## MAN-CP-PLAN-MANUAL-WEB-IMAGENES-M7-002 — 2026-12-08

- **Estado:** M1, M2, M4, M5 revisados; M3 parcial con dos hallazgos; M6 cotejado y QA responsive registrado; M7 inventariado y QA responsive ejecutado, cotejo visual parcial.
- **Plan rector:** `documentos/gestion/Plan_general_implementacion_manual_web.md`.
- **Rama:** `redesign/manual-ux-2026-11-30`.
- **HEAD anterior:** `7a674e1e8050cdddd4cbc6f8af8827ed622ead54`.
- **M5/M6:** QA en ocho anchos; sin imágenes rotas, alt ausentes ni overflow. Hallazgo BLK-007: cinco iconos M5 y uno M6 deformados a 34×34 frente a proporción 1798×1963.
- **M7:** 52/52 imágenes cargadas; cero rotas, cero alt ausentes y cero overflow global en ocho anchos. Se inspeccionaron visualmente las páginas fuente 63–74. Hallazgo M7-IMG-003: el EPC de p.66 aparece como texto pero no se localiza su recurso gráfico independiente en web. M7-IMG-004: test de embeds espera cuatro iframes aunque existen seis válidos (cinco contextos QR + Sleep Mode).
- **M7-IMG-001:** dos galerías mixtas de relés/motocicletas alcanzan 2692/2934 px de contenido horizontal en móvil 390 px y tienen diferencia vertical de 11 px entre filas; aunque cuentan con región accesible y aviso de desplazamiento, requieren corrección responsive posterior.
- **M7-IMG-002:** icono rojo 34×34 px frente a proporción original 1798×1963; se suma a BLK-007.
- **QR M7:** cinco contextos QR convertidos más un reproductor Sleep Mode preexistente; seis iframes, cuatro IDs únicos. Destinos cotejados históricamente; reproducción real Beta pendiente. El test que espera cuatro iframes exactos está obsoleto.
- **Siguiente paso:** completar cotejo imagen por imagen de M7 y sus iconos; registrar todos los hallazgos restantes. Después continuar M8. No modificar código durante auditoría visual.
- **Commits:** checkpoint actualizado en cada commit.
- **Rama protegida `main`:** sin modificaciones.
