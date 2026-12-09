# MAN-M3-SOURCE-SEQ-004 — cotejo y corrección integral del Módulo 3

- Fecha: 2026-12-09.
- Rama: `redesign/manual-ux-2026-11-30`.
- Fase: implementación y verificación estática.

## Requisitos
1. Comparar `modulos/modulo3.html` con la fuente HTML `documentos/fuentes/manual/manual.html`, secciones V (páginas 23–32) y VI (páginas 32–37).
2. Corregir las omisiones confirmadas, el orden de los temas y la numeración; no limitarse a registrar hallazgos.
3. Comprobar que las imágenes se mantengan en la secuencia temática de la fuente y que no existan rutas rotas.
4. Comprobar si el contenido fuente que no aparece en M3 fue migrado al módulo que le corresponde antes de considerarlo omitido.
5. No modificar `main`; trabajar únicamente en `redesign/manual-ux-2026-11-30`.

## Implementación realizada
- Añadida la solicitud de documentos del vehículo en la aproximación inicial, junto a la solicitud de llaves/control.
- Reubicado «Registro de la Orden de Trabajo» después del inicio del procedimiento de instalación; conservado su contenido y numerado como 3.1.15.
- Añadidos encabezados para verificación de testigos (3.1.8), verificación de funciones eléctricas (3.1.9) y aspectos/funcionalidades (3.1.10).
- Restaurados los detalles fuente faltantes de inspección física interior: plásticos/paneles, parabrisas/polarizado, tapizados/alfombras y ajustes de asientos.
- Alineada la numeración de inspección interior, exterior, comunicación de resultados e inicio de instalación; corregida la numeración de sus subsecciones.
- Numerada la jerarquía de baterías, conexiones, verificación de voltaje en cabina y selección de relé.
- Confirmado que tipos de cables (páginas 35–36) están en M5 y limpieza/higiene (página 37) está en M6; no duplicar esos bloques en M3.

## Verificación
- 40 referencias de imagen; 39 recursos únicos; cero rutas inexistentes.
- Cero IDs HTML duplicados.
- La imagen de comunicación al cliente aparece una sola vez dentro de la sección correspondiente.
- Comparación de diff/HTML estática completada.
- No se ejecutó navegador ni QA visual responsive; no declarar PASS visual.
- Fuente página 27: discrepancia Smart Key entre texto (una pulsación) y secuencia ilustrada (dos); pendiente confirmación.
- Páginas 24–26: extracción textual insuficiente por contenido rasterizado; pendiente cotejo visual directo.

## Estado
Implementación textual y estructural aplicada. Pendiente QA visual fuente/web y resolución de la discrepancia Smart Key.
