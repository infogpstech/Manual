# Plan de implementación UX031 — completar trazabilidad visual de preinstalación y limpieza

**Tarea:** MAN-UX-IMG-072  
**Checkpoint de inicio:** MAN-CP-UX-AUD-139  
**Rama:** redesign/manual-ux-2026-11-30  
**Estado:** auditoría de inventario completada; inspección binaria/visual y decisión editorial bloqueadas por disponibilidad de las fuentes.

## Objetivo
Resolver las brechas visuales identificadas en la preinstalación y limpieza final sin reutilizar imágenes por nombre, crear gráficos sin fuente verificable ni modificar instrucciones técnicas sensibles.

## Auditoría e inventario
- El árbol actual contiene 84 PNG en assets/images/.
- El inventario anterior identificó dos recursos sin referencia HTML: intro_manual_borrador_i_1.png y tracklink_logo.png. No se ha demostrado que el primero represente limpieza/preinstalación; el segundo es un logotipo y no es candidato didáctico.
- modulos/modulo3.html contiene imágenes 8 (baterías serie/paralelo) y 10 (relés 24 V); el texto de métodos de voltaje no tiene una figura específica verificada.
- M5 contiene imágenes 7/9/10 relacionadas con arnés, conector y cables trenzados; la figura comparativa coaxial/fibra óptica no está identificada.
- El PDF presentaciones/Modulo 1.pdf está versionado. El PPTX citado por auditorías anteriores (Modulo1_Presentacion_3_Pre_Instalacion.pptx) no aparece en el árbol actual. El canal GitHub usado rechaza blobs PNG/PDF/PPTX binarios como UTF-8; no es posible inspeccionarlos visualmente en esta sesión.
- Las fuentes originales DOCX I–VII están en documentos/fuentes/, pero no se ha recuperado contenido visual verificable en esta sesión.

## Correspondencia por resolver
1. PPTX diap. 6 / métodos de voltaje: localizar figura fuente y determinar si corresponde a un activo web existente.
2. PDF p.35 / coaxial y fibra óptica: localizar la imagen comparativa original y cualquier equivalente exacto en los activos.
3. PPTX diap. 11–12 y PDF p.37 / higiene y limpieza: identificar figuras, texto y orden exacto; determinar destino editorial después de la instalación y antes de entrega.
4. Recurso sin referencia intro_manual_borrador_i_1.png: abrir e inspeccionar antes de clasificar; no asignarlo por nombre.
5. No usar tracklink_logo.png como recurso didáctico; verificar su uso en presentaciones/documentación de marca.

## Fases
1. Recuperar PDF/PPTX y PNG en un canal que preserve bytes; registrar tamaño y SHA-256.
2. Crear hojas de contacto y revisar individualmente cada recurso candidato.
3. Elaborar matriz fuente→figura→activo web→anclaje HTML con evidencia visual.
4. Proponer ubicación y texto alternativo; separar contenido editorial de procedimientos eléctricos que requieren aprobación OEM/técnica.
5. Respaldar archivos HTML/activos antes de cualquier cambio.
6. Implementar solo recursos confirmados y aprobados; probar rutas, alt, orden y responsive.
7. Comparar contra respaldos, Code Review, pruebas y actualización de registros/checkpoint.

## Restricciones
- No inventar equivalencias visuales ni deducir contenido a partir del nombre del archivo.
- No generar ni sustituir imágenes sin fuente, pertinencia y derechos confirmados.
- No alterar procedimientos de voltaje, baterías, probador de línea o cableado sin validación técnica.
- No marcar la tarea completada mientras la fuente no esté disponible y las figuras no se hayan inspeccionado.
- No declarar pruebas de navegador que no se ejecutaron.

## Criterios de aceptación
Matriz visual completa; imágenes originales identificadas; ubicación editorial aprobada; alt fiel; rutas existentes; comparación limpia; Code Review favorable y pruebas registradas.
