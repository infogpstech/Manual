# Auditoría — MAN-IMG-HORIZONTAL-GROUPS-002
Fecha: 2026-12-03
Rama: redesign/manual-ux-2026-11-30
HEAD auditado: 60b7ea28120cf44ef472378b61b628afda46fcf8
Base protegida observada: main 9371492ebe968f9b4f6913d1d6f5e319c5e063e9 (no modificar).

## Archivos y respaldos
- modulos/modulo7.html: blob 4a3abcb81295cce9766b35cacae744a30a800c8d.
- assets/css/style.css: blob feef9900d81f1121fb5040b0a6e05335b94966e8.
- assets/js/image-layout.js: blob 9311e0f5d4d6156f657e3ea37c4c2851633a1423.
- scripts/qa/visual-manual.cjs: blob 45f5ddf2a17146e09201e5cf772d89f61512d915.
Estos SHA son respaldos exactos previos a la implementación.

## Hallazgos
1. Las seis imágenes solicitadas están en M7, en tres parejas de elementos hermanos directos dentro del panel:
   - líneas 81–85: m2_configuracion_del_relee_1.png + m2_configuracion_del_relee_2.png.
   - líneas 161–165: m2_configuracion_del_relee_4.png + m2_configuracion_del_relee_5.png.
   - líneas 172–176: m2_empalmes_1.png + m2_empalmes_2.png.
2. assets/js/image-layout.js solo procesa hijos directos de .text-block; omite las parejas anteriores, que son hijos directos de .panel.
3. El script crea .image-sequence para imágenes contiguas dentro de .text-block, pero no agrega región enfocables ni indicación móvil.
4. assets/css/style.css permite flex-wrap y, en max-width 850px, asigna 100% a cada imagen; por tanto, apila verticalmente los grupos.
5. Se revisaron referencias img de M1–M10. Hay imágenes individuales en secciones separadas y secuencias de pasos que deben conservar su relación con el texto; no se agruparán por mera proximidad semántica. El cambio se limita a grupos de contenedores contiguos reconocidos por el organizador, ampliando detección al nivel .panel.
6. Excepciones verticales: infografías y documentos de orden de instalación/orden de trabajo en bloques independientes. Las infografías M3 tienen clases dedicadas y no se agrupan entre sí; formulario/orden de trabajo mantiene presentación independiente.
7. Las imágenes dentro de .procedure-step__media (M3) y .inspection-image-pair tienen layouts propios; no modificarlos.

## Dependencias y riesgos
- Ampliar selector de padres a .text-block, .panel descubre secuencias contiguas adicionales dentro de paneles; debe verificarse en Chromium.
- CSS global de .image-sequence afecta todos los grupos identificados; el scroll debe quedar contenido y no causar overflow del documento.
- No cambiar dimensiones nativas, texto alternativo, captions ni orden DOM.
- No agrupar imágenes separadas por párrafos/listas/títulos ni medios de pasos individuales.

## Cambio mínimo propuesto
1. Procesar .text-block y .panel en image-layout.js, manteniendo contigüidad.
2. Envolver cada grupo en región horizontal accesible (role=region, aria-label, tabindex=0) y aviso móvil.
3. En CSS, usar fila única, scroll interno y elementos sin reducción de tamaño en escritorio/móvil.
4. Añadir pruebas en visual-manual.cjs para todos los grupos M1–M10, alineación, accesibilidad, scroll interno y overflow; verificar explícitamente las tres parejas M7.
5. Conservar excepciones verticales sin alterar clases/estilos.

## Estado
Auditoría estática completada; sin cambios productivos. Próximo: implementación controlada y QA Chromium 390/1366, navegación, axe y Pages.


## Revisión de QA — 2026-12-03
- Hallazgo: el bloque productivo ya calculaba `.image-sequence`, pero omitía `imageSequences` al retornar `metrics`; las aserciones consumían una propiedad ausente y disparaban excepciones que se contabilizaban como fallos responsive.
- Corrección aplicada: incluir `imageSequences` en el objeto retornado por la medición productiva, sin modificar el cálculo ni relajar criterios.
- Estado: corrección de instrumentación preparada; pendiente ejecutar workflow Chromium, inspeccionar capturas y confirmar navegación, axe y Pages. No declarar PASS antes de resultados verificables.


## Hallazgo adicional de accesibilidad — 2026-12-03
- Run 47166943252: responsive 67/67 PASS y navegación/teclado 115/115 PASS; axe-core reporta 10 violaciones moderadas `landmark-unique`, correspondientes a regiones `.image-sequence` que repetían el mismo `aria-label` genérico en M2, M3, M4, M5 y M7 (móvil y escritorio).
- No se detectaron hallazgos críticos o serios. Axe marcó además algunos casos `color-contrast` como incomplete por superposición parcial; deben revisarse manualmente, sin asumir que son violaciones confirmadas.
- Corrección: construir etiquetas accesibles con el título contextual del acordeón/encabezado y un consecutivo único por página; ampliar QA para verificar unicidad. El cálculo de layout, orden DOM, CSS y dimensiones permanecen sin cambios.
- Estado: corrección implementada en código y pendiente de repetir axe/Chromium/Pages.

- Revisión de sintaxis: el normalizador del contexto de etiquetas se ajusta para reconocer espacios en blanco mediante `/\s+/g`; verificar en la nueva ejecución.
