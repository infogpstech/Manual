# Auditoría — MAN-M5-REMACHES-LAYOUT-026

Fecha: 2026-12-16
Rama: `redesign/manual-ux-2026-11-30`
Base protegida: `main` (fuera del alcance).

## Alcance
Ajustes de presentación de las imágenes del apartado 5.5 «Uso de Terminales Remachables», subtemas «Terminales hembra» y «Técnicas para remachar». Retirar la referencia de `manual053.png` del manual web, sin borrar el recurso fuente del repositorio.

## Hallazgos previos
- `modulos/modulo5.html:402-423`: «Terminales hembra» utiliza una figura en una columna del 34 % junto a una lista; no incorpora `m5_remaches_config1.png`. El CSS de `.m5-terminal-female-figure img` limita altura, pero no define una reducción adicional del ancho visual.
- `modulos/modulo5.html:413-423`: «Técnicas para remachar» conserva dos párrafos, una imagen compuesta `manual053.png`, el párrafo «Utilizar terminales compatibles», el párrafo de conexión de cables blanco/café y la figura `m2_uso_de_terminales_remachables_2.png`. La composición impide distribuir las imágenes individuales solicitadas.
- `assets/css/style.css:1832-1879`: reglas actuales de terminales hembra; deben ampliarse mediante clases específicas, sin alterar selectores compartidos.
- `assets/css/style.css:1918-1937`: reglas actuales de figura de terminales para relé; no se reutilizarán para las nuevas imágenes de técnicas.
- Los cinco recursos nuevos existen en `assets/images/`: `m5_remaches_config1.png`, `m5_remaches_crimpadora_diente1.png`, `m5_remaches_terminales.png`, `m5_remaches_tecnica_remachado1.png` y `m5_remaches_tecnica_remachado2.png`.
- `manual053.png` se referencia en el manual web únicamente en la figura localizada en §5.5. Se conservará el archivo fuente y se retirará solo su referencia de publicación.
- El contenido textual existente se mantiene literalmente; las figuras nuevas reemplazan/acompañan únicamente los elementos visuales solicitados.

## Plan de ejecución
1. Crear respaldos íntegros de `modulos/modulo5.html` y `assets/css/style.css`.
2. Ajustar el HTML de §5.5 y añadir clases CSS aisladas para las composiciones responsivas.
3. Retirar la figura compuesta `manual053.png` del HTML web, conservando el archivo fuente.
4. Validar presencia y orden de imágenes, conservación literal de párrafos, referencias, estructura HTML y CSS.
5. Registrar resultado en `CHANGESLOGS.md` y `Checkpoint.md`.

## Riesgos y controles
- Riesgo de alterar el flujo de lectura o asociar una figura al párrafo equivocado: control mediante secuencia explícita de bloques y validación de orden.
- Riesgo de desbordamiento en móvil: composiciones con columnas controladas y reglas específicas en breakpoint de 700 px.
- No se modifican otros apartados, estilos globales, JavaScript ni el documento fuente de imagen.
