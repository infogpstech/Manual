# Auditoría — MAN-M5-REMACHADO-019

## Alcance
Completar la migración del tema «5.5. Uso de Terminales Remachables», específicamente «Técnicas para remachar» y sus recursos gráficos fuente.

- Rama de trabajo: `redesign/manual-ux-2026-11-30`.
- Rama protegida: `main` — NO MODIFICAR.
- Fuente cotejada: `documentos/fuentes/manual/manual.html`, páginas 52–53.
- Recursos visuales fuente: `documentos/fuentes/manual/manual052.png` y `manual053.png`.
- Archivo productivo afectado: `modulos/modulo5.html`.
- Norma de conservación y CONTEXT-001 revisadas.

## Hallazgos
1. El módulo ya contiene el subtítulo «Técnicas para remachar» y el criterio de colocar el diente de la tenaza en el lado opuesto a la fisura del terminal.
2. El párrafo de dos conductores está resumido: indica que los filamentos deben entrar juntos, pero omite la acción fuente de entrelazarlos y peinarlos uniformemente, y la explicación de que así se deslizan dentro del orificio del remache.
3. La página 53 contiene la composición visual principal del procedimiento: selección/uso de la tenaza remachadora, ubicación del diente y secuencias para remachar uno y dos conductores. Esa composición no está incorporada en el apartado actual.
4. Las imágenes individuales disponibles en `assets/images/m2_uso_de_terminales_remachables_1.png` y `_3.png` muestran terminales, mientras que `_2.png` corresponde a un conjunto de conexión de relé; no sustituyen la composición de técnicas de la página 53.
5. La página 52 ya está representada parcialmente por los recursos individuales de terminales; la imagen decisiva que falta para las técnicas es la página 53. No se añade una captura completa de la página 52 para evitar duplicar figuras ya integradas.

## Plan
1. Crear respaldo íntegro de `modulos/modulo5.html`.
2. Restaurar en el párrafo de dos conductores la secuencia fuente: entrelazar y peinar las hebras uniformemente, introducción en el orificio y ajuste firme.
3. Incorporar la composición visual original de la página 53, conservando proporción y sin recortar.
4. Reutilizar la clase CSS existente `.m5-source-page-figure`; no añadir CSS ni JavaScript.
5. Comparar estructura, imágenes y bloque afectado; ejecutar Code Review estático.
6. Actualizar changelog y checkpoint. Eliminar el respaldo temporal tras la comparación.

## Implementación y verificación
Pendiente de ejecución.
