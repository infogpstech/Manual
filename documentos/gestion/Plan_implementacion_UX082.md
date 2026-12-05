# Plan UX082 — reconciliar matriz de trazabilidad con implementaciones recientes

**Tarea:** MAN-SRC-011-O  
**Fase:** auditoría documental y trazabilidad de fuentes  
**Rama:** `redesign/manual-ux-2026-11-30`  
**Commit de inicio:** 7db335e0c19566fba94d2a13780aee446b37f915

## Alcance
Añadir una actualización fechada a la matriz de trazabilidad de fuentes web, sincronizando estados de cobertura con implementaciones verificadas de M3, M4 y M6.

## Evidencia
- Matriz actual: `documentos/gestion/Matriz_trazabilidad_fuentes_web.md`, secciones MAN-SRC-011-I/J/L/M/N.
- M3 recepción: commit `45ae8d9702acdcc3108cf758a584823679122126`, GitHub Pages run 46899989411 SUCCESS.
- M6 desmontaje: commit `61588526cfedc667cd3fcfbe404b8b47a175eb61`.
- M6 higiene/limpieza: sección 6.4 ya desarrollada y registrada en tareas/auditoría.
- Respaldo exacto matriz: blob `4bf5d928dc99d0d0abe14e5614a0dab00218d512`.

## Criterios de actualización
1. Conservar todas las filas históricas y añadir un bloque fechado.
2. Marcar como implementados solo los requisitos con cambios y pruebas registradas.
3. Mantener parciales los bloques con cobertura incompleta.
4. Mantener bloqueados los diagramas/relés/mediciones que requieren OEM y revisión técnica.
5. Diferenciar Pages SUCCESS de QA visual responsive/teclado real pendiente.

## Verificación
- Comparación del documento: contenido previo íntegro conservado como prefijo.
- Referencias a commits y runs verificables.
- Sin cambios en HTML/CSS/JS/assets.
- Revisión de coherencia entre matriz, tareas, auditoría y checkpoint.

## Resultado
- Actualización añadida al final de la matriz; el contenido histórico se conserva íntegro.
- Estados de M3/M4/M5/M6/M7 alineados con commits y auditorías existentes.
- Bloqueos OEM, derechos y QA navegador permanecen visibles y no se declaran resueltos.
- Sin cambios funcionales en el sitio.
