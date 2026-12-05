# Plan MAN-ELECTRICAL-CONTENT-102 — lote 10, Parte I / M2

## Objetivo
Completar en M2 el protocolo fuente para unidades GPS descontinuadas, sin ampliar el alcance ni alterar las referencias técnicas de modelos actuales.

## Fase A — auditoría
- Fuente: Parte I §II.1.1–1.2.
- Destino: M2, bloque «Unidades Descontinuadas».
- Hallazgo: falta el criterio de reporte y reemplazo ante fallas de comunicación, reinicios constantes o daños físicos.
- Auditoría: Auditoria_MAN-ELECTRICAL-CONTENT-102-LOTE10-PARTEI.md.
- Backup exacto previo: blob 114b1b08eaabbf52754737103224598bab58ec37.

## Fase B — implementación controlada
- Insertar un solo párrafo después de la definición existente de «Unidades Descontinuadas».
- Incluir solo los síntomas descritos por la fuente, el reporte a Central de Monitoreo y a un superior, y el reemplazo por un modelo vigente como procedimiento estándar.
- No inventar responsables nominales, autorizaciones, tiempos, garantía, excepciones ni criterios adicionales.
- No modificar imágenes, modelos, tablas de pines, cableado ni otros apartados.

## Fase C — verificación
- Comparar M2 contra el blob de respaldo y confirmar una única inserción, sin eliminaciones.
- Code Review estático de contenido, estructura HTML y alcance editorial.
- Ejecutar las suites existentes de HTML5, CSS/JS, responsive, navegación/teclado, axe y Pages.
- Registrar resultados y cualquier incomplete sin declarar conformidad WCAG global.

## Aceptación
Cambio limitado al párrafo del protocolo; respaldo exacto conservado para comparación; Code Review favorable; pruebas ejecutadas y resultados documentados. Si alguna suite falla, diagnosticar y corregir antes de cerrar.

 
## Estado de implementación
Se insertó el párrafo aprobado bajo «Unidades Descontinuadas». La aceptación sigue pendiente hasta completar comparación contra el backup, Code Review y suites de QA.

 
## Verificación y cierre
Lote 10 aceptado. Comparación de M2 contra backup: exactamente un párrafo añadido y cero líneas eliminadas. Code Review favorable. QA: HTML5 154 informativos/0 errores/0 warnings; CSS 0 errores; responsive 136/136 PASS; navegación/teclado 200/200 PASS; axe 26 escaneos/0 violaciones/0 críticas-serias con 7 incomplete documentados; Pages deploy SUCCESS. Beta física y lector de pantalla continúan pendientes.
