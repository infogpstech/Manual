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
