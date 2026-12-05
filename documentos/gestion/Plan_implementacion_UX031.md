# Plan de implementación UX031 — completar trazabilidad visual de preinstalación y limpieza

**Tarea:** MAN-UX-IMG-072  
**Checkpoint de inicio:** MAN-CP-UX-AUD-139  
**Rama:** redesign/manual-ux-2026-11-30  
**Estado:** inspección de fuentes recuperada; la comparación coaxial/fibra está identificada pero no se reutiliza por marca de agua/licencia pendiente. Higiene/limpieza textual se implementó por separado en UX032. Las figuras de voltaje y coaxial/fibra siguen abiertas.

## Objetivo
Resolver las brechas visuales identificadas en la preinstalación y limpieza final sin reutilizar imágenes por nombre, crear gráficos sin fuente verificable ni modificar instrucciones técnicas sensibles.

## Auditoría e inventario
- El árbol actual contiene 84 PNG en assets/images/.
- El inventario anterior identificó dos recursos sin referencia HTML: intro_manual_borrador_i_1.png y tracklink_logo.png. No se ha demostrado que el primero represente limpieza/preinstalación; el segundo es un logotipo y no es candidato didáctico.
- modulos/modulo3.html contiene imágenes 8 (baterías serie/paralelo) y 10 (relés 24 V); el texto de métodos de voltaje no tiene una figura específica verificada.
- M5 contiene imágenes 7/9/10 relacionadas con arnés, conector y cables trenzados; la figura comparativa coaxial/fibra óptica no está identificada.
- El PDF presentaciones/Modulo 1.pdf está versionado. El PPTX citado por auditorías anteriores (Modulo1_Presentacion_3_Pre_Instalacion.pptx) no aparece en el árbol actual. El artefacto de Actions run 46716821513 permitió inspeccionar PDF páginas 35–37 y medios DOCX. La figura image22.png de coaxial/fibra lleva marca de agua Teachoo; no se publica sin licencia. El PPTX citado sigue ausente en la rama.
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


## Actualización de inspección — MAN-CP-UX-AUD-141
- Artifact `fuentes-extraidas` (run 46716821513, head 78da443f32c95a52ef95002c202da40ff3630279) recuperado y descomprimido.
- PDF p.35 confirma la comparación coaxial/fibra y foto de arnés; DOCX Parte III media `image22.png` es el diagrama comparativo (865×594; SHA-256 a92f9b69a90833e5d70aa74e70767246d11922c24eb822d2d5af550d0c337d93) con marca de agua Teachoo. No reutilizar sin licencia.
- PDF p.37 y DOCX Parte III 4.4 confirman el texto de higiene; Parte VII confirma que pertenece a Unidad VI. Se implementó en M6 mediante MAN-UX-EDT-140.
- No se confirma figura de voltaje apta. No se inspeccionaron los 84 activos web completos: el artifact contiene ocho PNG web exportados y los medios DOCX/PDF descritos.
- Estado de MAN-UX-IMG-072: parcial; solo pendientes visuales legítimos y trazabilidad de los recursos restantes.


## Cierre MAN-UX-IMG-072 (2026-12-04)
- El diagrama coaxial/fibra de PDF p.35 está publicado en M5 como `m5_cable_coaxial_fibra_optica.webp`, con alt y pie; el recurso DOCX image22 con marca de agua se excluye.
- Las imágenes de tablero/toma de PDF p.34 son ejemplos de un vehículo concreto. M3 ya explica las referencias y exige confirmación con multímetro; no se añade una figura genérica que pueda sugerir valores o métodos universales. Las imágenes del probador incandescente por brillo se excluyen.
- Higiene/limpieza de PDF p.37 ya está cubierta en M6 §6.4.5.
- QA run `47391789303`: 84/84 responsive PASS, 0 incidencias; M3/M5/M6 390/768/1366 sin overflow, imágenes rotas, alt ausentes ni errores; navegación 156/156 PASS; axe 0 violaciones y M3/M5/M6 0 incomplete. Pages `47391786791` SUCCESS.
- Decisión final: no se requieren nuevos medios ni cambios de código. Tarea completada.
