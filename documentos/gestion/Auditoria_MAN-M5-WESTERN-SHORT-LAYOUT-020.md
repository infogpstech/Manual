# Auditoría — MAN-M5-WESTERN-SHORT-LAYOUT-020

- Fecha: 2026-12-16.
- Rama: `redesign/manual-ux-2026-11-30`; `main` permanece protegida y fuera del alcance.
- Archivo principal: `modulos/modulo5.html`, §5.3.1, líneas 315–321 en la revisión auditada.
- Archivo de estilos: `assets/css/style.css`, reglas generales de `.m5-splice-figure` alrededor de las líneas 1883–1934.
- Hallazgo HTML: el título, los dos párrafos y la figura están en flujo vertical; la figura aparece debajo del texto.
- Hallazgo CSS: `.m5-splice-figure` tiene ancho máximo general de 520 px y márgenes automáticos. Modificar esa regla global podría afectar otras figuras de empalmes.
- Impacto: la imagen Western Short no comparte el espacio horizontal con su explicación y queda visualmente reducida.
- Dependencias: estructura HTML de §5.3.1 y hoja compartida `assets/css/style.css`; no se requiere JavaScript ni cambiar recursos gráficos.
- Alcance autorizado: mantener el título alineado a la izquierda y encima; agrupar los dos párrafos en una columna izquierda y `m2_empalmes_3.png` en una columna derecha; ambas columnas con proporción 50/50 del espacio disponible; ampliar la figura sin deformarla. Conservar textos, ruta, alt, loading, decoding y caption.
- Riesgo controlado: no modificar la regla global de figuras; añadir clases específicas para §5.3.1 y sus estilos acotados.
- Verificación prevista: estructura HTML balanceada, dos párrafos conservados, una referencia a la imagen, columnas iguales, imagen al lado derecho, ausencia de cambios ajenos al alcance y Code Review estático.
- Inspección visual real en navegador: no disponible en esta fase; no se declarará aprobada.
- Respaldo previo requerido: copia íntegra de `modulos/modulo5.html` antes de su modificación.

- Respaldo exacto: `documentos/gestion/respaldos/MAN-M5-WESTERN-SHORT-LAYOUT-020/modulo5.html.bak` (SHA/blob `b98793e6feefbb4385eab17fcb826603a3bfef5f`), creado antes de la implementación.
- Implementación: `modulos/modulo5.html` y `assets/css/style.css`; título separado y alineado a la izquierda; dos párrafos agrupados a la izquierda y figura a la derecha en dos columnas iguales. La regla CSS se limita a las nuevas clases del apartado.
- Integridad: texto de ambos párrafos, ruta de imagen, alt, lazy loading, decoding y caption conservados.
- Comparación contra respaldo: PASS — el único bloque HTML sustituido es §5.3.1; no hay diferencias fuera del alcance. CSS: PASS — reglas añadidas al final, sin modificar reglas anteriores.
- Validación estática: PASS — HTML balanceado; dos párrafos; una referencia a `m2_empalmes_3.png`; encabezado antes de la composición; texto antes de figura; grid 50/50; imagen al 100% del ancho de su columna; llaves CSS balanceadas.
- Code Review estático: PASS — sin bloqueantes ni cambios globales en figuras de empalmes. La distribución se conserva en pantallas estrechas con dos columnas 50/50.
- QA visual real en navegador: pendiente; no se declara ejecutado.
- Commits: auditoría `738634369e138eae74fcad7a30e13bb9c58246a4`; respaldo `d67a1f917315204e3dfd406da29561ff4267f119`; HTML `c5978ac8a8bf9b619a0e33b313cf967e49701a27`; CSS `9292faf366a26bc2581ae12537c13f8e5e6a6cdc`.


## Ampliación complementaria — MAN-M5-WESTERN-SHORT-DETAIL-021 (2026-12-16)
- Requerimiento: agregar `assets/images/m5_empalme_wester_short1.jpg` debajo de los párrafos y dentro de la columna izquierda; conservar `m2_empalmes_3.png` en la columna derecha.
- Existencia del recurso verificada en el árbol Git de la rama: blob `a8aaeeb384b2d96d1a891f299319ee8390c45f46`, 9,952 bytes.
- Respaldo previo de `modulos/modulo5.html`: `documentos/gestion/respaldos/MAN-M5-WESTERN-SHORT-DETAIL-021/modulo5.html.bak`, blob `1707394caadd677e8d3dfd29f6aec1d96cabb357`.
- Implementación: nueva figura `.m5-western-short-detail-figure` agregada al final del contenedor de texto; CSS específico para mantenerla a la izquierda, debajo de ambos párrafos y al ancho de su columna. La figura principal `.m5-western-short-figure` no se modificó.
- Validación estática: PASS — solo cambió el contenedor de texto de §5.3.1 en HTML; las dos imágenes aparecen una vez; la imagen nueva queda dentro de la columna izquierda y la imagen principal continúa en la derecha; los dos párrafos permanecen; HTML balanceado; CSS agregado al final y llaves balanceadas.
- Code Review estático: PASS — clases específicas, sin cambios globales ni afectación de otros apartados.
- QA visual en navegador: pendiente.
- Commits: respaldo `345397088bd7be8802ee479f329bad7f094c517f`; HTML `2aaf2c3133a7d858d288e1a25bea89e588dbaf00`; CSS `e3a608c4f5dd699d4d4aad7edbaa044c6f281ac4`.
