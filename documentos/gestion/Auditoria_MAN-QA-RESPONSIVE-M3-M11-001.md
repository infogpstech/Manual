# Auditoría — MAN-QA-RESPONSIVE-M3-M11-001

- Fecha: 2026-12-03. Rama: `redesign/manual-ux-2026-11-30`. HEAD auditado: `94cd3fcb812b63c585cbfd2988e447c6f4670883`.
- Archivo afectado: `scripts/qa/visual-manual.cjs`.
- Respaldo exacto previo (blob no versionado): `eb8b1741da6dc3842b2fd0d350262ef88714c7b9`.

## Hallazgos confirmados
Fuente: Actions run `47194816151`, artefacto `qa-visual-manual-97` ID `15767869034`.

1. M3: `.img-container.img-testigos-compactos` es una composición 560×248. Chromium mide 228×101 px a 390 px y 564×250 px a 1366 px; mantiene proporción responsive y no corresponde a la regla genérica de altura 260 px.
2. M3: el DOM contiene seis elementos `.procedure-steps > li`, incluidos dos pasos textuales sin imagen. La aserción esperaba cinco. El inventario esperado de siete imágenes se mantiene correcto.
3. M11: el visor PDF embebido genera `net::ERR_ABORTED` al cancelar su petición durante la navegación. El filtro de fallo no normalizaba URL con espacios codificados; el listener de respuestas HTTP >=400 es independiente y debe conservarse.

El informe confirma que las otras 63 ejecuciones no reportan overflow horizontal, imágenes rotas, alt ausentes ni errores JS.

## Impacto y alcance
Son dos expectativas de prueba M3 desactualizadas y un filtro de telemetría incompleto para el visor PDF. No se ha identificado defecto productivo en estos hallazgos. No modificar HTML, CSS, imágenes ni contenido técnico. No ocultar errores HTTP ni fallos reales de red.


## Addendum — filtro en listeners por página
- Revisión del run `47196707030`, artefacto `qa-visual-manual-99` ID `15770507675`: la altura de la composición M3 y el conteo de seis pasos quedaron corregidos; persistieron solo dos incidencias, M11/390 y M11/1366, ambas `GPS%20Tracker%20ST.pdf: net::ERR_ABORTED`.
- Causa raíz: el primer ajuste modificó el listener inicial, pero el QA de módulos M1–M11 crea un listener independiente en la línea 86 y otro en la revisión de presentaciones (línea 172). Esos listeners aún registraban todos los `requestfailed` sin aplicar el filtro de PDF.
- Respaldo exacto del script antes de este segundo ajuste: blob no versionado `85c81927a0aa2598aca749bedaa725e123aee81c`.
- Corrección delimitada: aplicar el mismo filtro de URL decodificada y `ERR_ABORTED` a los dos listeners por página. El listener `response` continúa bloqueando respuestas PDF HTTP >=400.
