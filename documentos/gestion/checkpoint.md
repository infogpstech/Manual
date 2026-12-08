# Checkpoint único — ejecución del plan general de implementación

## MAN-CP-PLAN-MANUAL-WEB-IMAGENES-M7-001 — 2026-12-08

- **Estado:** M1, M2, M4, M5 revisados; M3 parcial con dos hallazgos; M6 cotejado y QA responsive registrado. M7 iniciado, auditoría parcial.
- **Plan rector:** `documentos/gestion/Plan_general_implementacion_manual_web.md`.
- **Rama:** `redesign/manual-ux-2026-11-30`.
- **HEAD anterior:** `413c959b9eeadb3cdad43b8db8d15432b495ca1e`.
- **M5/M6:** QA responsive en ocho anchos; sin imágenes rotas, alt ausentes ni overflow. Hallazgo BLK-007: seis iconos de aviso (cinco M5 y uno M6) deformados a 34×34 frente a proporción natural 1798×1963; corrección reservada para fase posterior.
- **M7:** 52 elementos img; 0 rutas inexistentes verificadas estáticamente. Lock/Unlock independientes identificados; cotejo visual detallado pendiente.
- **QR M7:** cinco apariciones fuente (bomba tradicional, tipo ignición, alimentación temporizada, ejemplo Yamaha WR155 y métodos de apagado en motocicletas), cinco contextos convertidos y un iframe Sleep Mode preexistente. Seis iframes, cuatro IDs únicos; duplicados conservados por contexto. La auditoría histórica registra cotejo de destinos/IDs; reproducción real en Beta sigue pendiente. El test que esperaba cuatro iframes exactos está desactualizado.
- **Siguiente paso:** continuar auditoría visual detallada M7, cotejar imágenes/íconos y decodificar los cuatro QR. No modificar código durante la fase de auditoría.
- **Commits:** checkpoint actualizado en cada commit.
- **Rama protegida `main`:** sin modificaciones.
