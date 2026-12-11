# Auditoría — MAN-M4-CABLE-COMPARISON-001

- Fecha: 2026-12-11.
- Repositorio: infogpstech/Manual.
- Rama: redesign/manual-ux-2026-11-30; la rama base `main` permanece protegida y no se modifica.
- Archivo en alcance: `modulos/modulo4.html`.
- Blob previo: 9f12f5bdb909c12d610947647da6cf42d5484f58.
- Respaldo exacto: documentos/gestion/respaldos/MAN-M4-CABLE-COMPARISON-001/modulo4.html.bak; commit de respaldo 1c3dd218dc2d327df4508aceb8bb180425b4bc2a.
- Normas revisadas: `documentos/gestion/NORMAS_DESARROLLO.md`.
- README: `README.md` no existe en la rama; se consultó `README.txt` como documentación de arquitectura.
- Fuente cotejada: `documentos/fuentes/manual/manual.html`, especialmente el contenido fuente de la comparación de cables coaxiales/fibra óptica y las precauciones sobre CAN, cables coaxiales, fibra óptica y airbags.

## Hallazgos

1. En §4.1.5, el contenedor `.m4-image-row` muestra las imágenes `m2_prevencion_de_corto_circuito_4.png` y `m2_prevencion_de_corto_circuito_6.png` en columnas iguales, pero las imágenes conservan altura automática, por lo que sus alturas visuales no están normalizadas.
2. §4.1.6 contiene explicaciones separadas y listas para coaxial, fibra óptica y cables eléctricos comunes, sin una comparación consolidada. No hay una fila específica para el par trenzado de comunicación CAN.
3. §4.1.6 incluye imágenes de arnés (`m2_prevencion_de_corto_circuito_7.png`), comparación coaxial/fibra (`m5_cable_coaxial_fibra_optica.webp`), conector amarillo (`m2_prevencion_de_corto_circuito_9.png`) y par trenzado (`m2_prevencion_de_corto_circuito_10.png`). Deben conservarse todas, sin modificar sus rutas, atributos ni cantidad.
4. La nota `PRECAUCIÓN — CRITERIOS PARA SUSPENDER LA INTERVENCIÓN` está antes de la nota IMPORTANTE sobre conectores amarillos y airbags. Debe trasladarse al final de §4.1.6, después de la nota IMPORTANTE y del contenido relacionado.

## Cambios delimitados

- Establecer una altura uniforme para las dos imágenes de `.m4-image-row`, conservando su proporción con `object-fit:contain`.
- Sustituir el contenido explicativo comparativo de §4.1.6 por una tabla semántica que contraste: cables eléctricos comunes, par trenzado CAN, cable coaxial y fibra óptica. Incluir estructura/identificación, uso típico y precaución de intervención; indicar que color y apariencia no bastan para confirmar función.
- Mantener todas las imágenes existentes de §4.1.6, en el mismo orden y con las mismas rutas y atributos.
- Conservar la nota IMPORTANTE de conectores amarillos y airbags; trasladar la nota PRECAUCIÓN de suspensión al final de la sección.
- No modificar otras secciones ni módulos.

## Validación posterior

- Comparar referencias de imágenes de §4.1.6 antes/después: rutas, orden y cantidad idénticas.
- Verificar cuatro filas de cable en la tabla (además del encabezado), los cuatro tipos y el contenido de las celdas.
- Verificar que las imágenes de §4.1.6 permanezcan sin alteración y que PRECAUCIÓN sea el último bloque de contenido de la sección, después de IMPORTANTE y la imagen/contenido de conectores amarillos.
- Verificar etiquetas HTML balanceadas, altura común declarada para las dos imágenes y ausencia de cambios fuera del alcance.
- Code Review estático. No declarar render visual en navegador si no se ejecuta.


## Implementación y revisión estática — 2026-12-11

- `modulos/modulo4.html`: las imágenes `m2_prevencion_de_corto_circuito_4.png` y `m2_prevencion_de_corto_circuito_6.png` comparten ahora una altura de visualización de 220 px mediante una regla exclusiva de `.m4-image-row`; se mantiene `object-fit:contain` para evitar deformación.
- §4.1.6: el contenido explicativo comparativo fue sustituido por una tabla semántica de tres columnas y cuatro filas de datos: cables eléctricos comunes, par trenzado CAN Bus, cable coaxial y fibra óptica. La tabla diferencia estructura/identificación, uso y precauciones. El contenedor permite desplazamiento horizontal en pantallas estrechas.
- Se conservaron las cuatro imágenes ilustrativas de §4.1.6: `m2_prevencion_de_corto_circuito_7.png`, `m5_cable_coaxial_fibra_optica.webp`, `m2_prevencion_de_corto_circuito_9.png` y `m2_prevencion_de_corto_circuito_10.png`. Rutas, atributos, cantidades y orden de estas cuatro imágenes son idénticos al respaldo.
- También se conservaron los dos iconos de advertencia. El icono `warning_icon1.png` acompaña a su bloque PRECAUCIÓN trasladado al final de §4.1.6; por ello cambia el orden DOM de los iconos, no se sustituye ni elimina recurso.
- La nota IMPORTANTE sobre los conectores amarillos de los sistemas SRS/airbags permanece antes del contenido gráfico de conectores; la nota PRECAUCIÓN — CRITERIOS PARA SUSPENDER LA INTERVENCIÓN quedó como último bloque de la sección.
- §4.1.5: comparación de referencias contra el respaldo confirma que todas las imágenes conservan exactamente su orden y cantidad.
- Validación estática: PASS — tabla con cuatro filas de datos y cinco filas HTML contando encabezado; cuatro tipos de cable presentes; referencias de imagen de §4.1.6 conservadas por cantidad; las cuatro imágenes ilustrativas mantienen orden; las dos imágenes de §4.1.5 conservan orden y reciben altura CSS común; etiquetas `div`, `table`, `tbody` y `tr` balanceadas.
- Code Review estático: PASS — alcance limitado a la altura de las dos imágenes indicadas y el contenido/advertencias de §4.1.6.
- Validación visual real en navegador: pendiente; no se declara aprobación visual.
- Respaldo exacto previo: `documentos/gestion/respaldos/MAN-M4-CABLE-COMPARISON-001/modulo4.html.bak` (blob `9f12f5bdb909c12d610947647da6cf42d5484f58`).
- Commits de implementación: `640f58a5ea1d88319c243dd4f5bdcd3ef379bcd4` (contenido de §4.1.6 y altura de imágenes) y `a952f7936c3db0e22d627a0bb4e486693b0d5af3` (estilos de tabla).
- `main` permanece sin modificaciones.
