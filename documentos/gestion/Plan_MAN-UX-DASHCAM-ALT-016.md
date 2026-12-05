# Plan — MAN-UX-DASHCAM-ALT-016, textos alternativos restantes de M12

Rama: `redesign/manual-ux-2026-11-30`  
Base protegida: `main` (NO MODIFICAR).

1. **Registro y auditoría:** tarea, hallazgos, contextos y riesgos documentados; completar el checkpoint de inicio y su commit.
2. **Respaldo:** conservar el blob exacto previo de `modulos/modulo12.html` (`ca4d3f54a7c9c7bfc68d62d8b1e3b081f00bb504`) como referencia no versionada.
3. **Implementación:** corregir únicamente los siete atributos `alt`, con descripciones basadas en la inspección visual individual.
4. **Comparación:** comparar el HTML resultante con el respaldo y comprobar que las únicas diferencias sean los siete valores `alt`; verificar que `src`, orden, texto, IDs y estructura no cambien.
5. **Code Review:** revisar precisión visual, concisión, redundancia, ausencia de inferencias técnicas y que no se transcriban datos del formulario.
6. **QA proporcional:** ejecutar validación HTML5 puntual y comprobar que las figuras y rutas sigan presentes. Consultar resultados recientes de responsive/navegación/axe; repetir solo los casos necesarios por la naturaleza del cambio.
7. **Registro y limpieza:** actualizar tarea, auditoría, changelog y checkpoint; eliminar respaldos temporales versionados si se hubieran creado (no versionar copias).
8. **Continuidad:** continuar con la siguiente tarea editorial/visual prioritaria sin esperar la Beta física.

**Límite de seguridad:** la imagen del formulario parece contener datos de ejemplo, pero su carácter ficticio no está acreditado. No se alterarán sus bytes en esta tarea. La anonimización o sustitución del recurso requiere confirmación y tarea independiente.


## Implementación aplicada
- Siete atributos `alt` actualizados conforme a la inspección visual individual.
- Comparación normalizada contra el blob de respaldo: PASS; no hay diferencias fuera de los siete atributos `alt`.
- Pendiente: Code Review final y QA HTML5 puntual; verificar rutas y número de imágenes sin descargar ni modificar los assets.


## Resultados de validación (2026-12-05)
- HTML5: run `47523880589` SUCCESS, 154 info, 0 errores/0 warnings; JS PASS; CSS 0 errores.
- Navegación/teclado: run `47523880703` 230/230 PASS.
- axe: 28 escaneos, 0 violaciones y 0 críticos/serios; estado REVIEW por incomplete.
- Pages: run `47523880259` SUCCESS.
- Responsive: run `47523880703` continúa en ejecución; esperar conclusión antes de cerrar la tarea.
