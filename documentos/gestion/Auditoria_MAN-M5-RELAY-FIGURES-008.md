# Auditoría — MAN-M5-RELAY-FIGURES-008

## Alcance
Revisión de las composiciones de imágenes y jerarquía de «Configuración especial» en `modulos/modulo5.html`, además de la referencia a `m7_probador_linea_brillo_alto.png`. Rama de trabajo `redesign/manual-ux-2026-11-30`; rama protegida `main` sin modificaciones.

## Hallazgos
1. En M5, las imágenes `m2_configuracion_del_relee_5.png` y `m2_configuracion_del_relee_4.png` se encuentran dentro de una secuencia independiente, posterior a los dos párrafos del tema especial. No están agrupadas en un contenedor común a la izquierda del texto.
2. El encabezado actual es «Configuración especial: Mitsubishi L200 GL 2025 con encendido de llave». La jerarquía no separa el tema general del subtítulo del vehículo.
3. El conjunto de imágenes GV58LAU aparece como tres figuras dentro de una sola secuencia. El párrafo introductorio está separado y no comparte una fila horizontal con la figura general. Las dos figuras de detalle no forman una pareja específica debajo de ese bloque.
4. La referencia a `m7_probador_linea_brillo_alto.png` se encuentra en M5, después del contenido de configuración especial. No aparece en el HTML actual de M3. M3 ya contiene dos fotografías del probador con nombres distintos: `m3_probador_luz_tenue_fuente.png` y `m3_probador_luz_intensa_fuente.png`. La referencia M7 está fuera de su contexto en M5; se debe retirar de M5 sin borrar el recurso del repositorio y sin duplicarlo en M3.
5. Los estilos globales de `.image-sequence--m7` cambian a disposición vertical en pantallas de hasta 850 px. Para las dos nuevas composiciones solicitadas se necesitan clases específicas de M5, sin alterar otras galerías.

## Dependencias y riesgos
- `assets/css/style.css` contiene reglas globales para secuencias M7 y estilos previos exclusivos de M5.
- Cambiar reglas globales de galerías podría afectar otras secciones. Los nuevos estilos deben quedar limitados a `.m5-module`.
- La imagen general GV58LAU debe conservar sus dimensiones visuales actuales y su descripción bajo la figura.
- Las dos imágenes de la Mitsubishi deben conservar proporción y mantenerse apiladas en una columna común.
- La pareja de detalles GV58LAU debe conservar captions individuales y permanecer debajo de la composición principal.

## Tareas ejecutables
1. Agrupar las dos imágenes Mitsubishi en una columna vertical a la izquierda del texto.
2. Renombrar el encabezado a «Configuración especial» y colocar «Mitsubishi L200 GL» como subtítulo; conservar ambos párrafos y la advertencia/contexto de seguridad.
3. Colocar el párrafo «Conjunto de relé y arnés GV58LAU» y la figura general en una composición horizontal; conservar tamaño visual actual y caption.
4. Colocar las vistas lateral e inferior en una composición horizontal independiente, debajo del bloque anterior y con captions.
5. Retirar de M5 la referencia a `m7_probador_linea_brillo_alto.png`; conservar el archivo de imagen en el repositorio. No modificar M3 porque la referencia exacta no está allí y M3 ya utiliza sus dos fotografías originales del probador.
6. Añadir estilos responsive específicos de M5, sin cambiar reglas globales.

## Fuentes y límites de cotejo
Se consultaron `NORMAS_DESARROLLO.md`, `README.txt` y CONTEXT-001. Se buscó documentación fuente relacionada con GV58LAU y Mitsubishi L200 GL en la biblioteca accesible; no se localizó un documento fuente pertinente. La tarea solicitada es de estructura y presentación, por lo que se preservará el texto y los recursos actuales sin reinterpretar el procedimiento.

## Estado de auditoría
## Implementación y verificación
- Se creó un respaldo íntegro de M5 y CSS antes de editar. Ambos respaldos se cotejaron con las versiones finales.
- M5: las imágenes `m2_configuracion_del_relee_5.png` y `m2_configuracion_del_relee_4.png` ahora están en una sola columna vertical a la izquierda del texto, dentro de `.m5-special-layout`.
- Jerarquía: el tema se titula «Configuración especial» y utiliza «Mitsubishi L200 GL» como subtítulo. Se conservaron los dos párrafos técnicos, la nota «Importante» y el párrafo de seguridad.
- GV58LAU: el párrafo y la imagen general comparten una fila horizontal. La figura conserva su caption; se usa `width:auto`, `height:auto`, `max-height:40vh` y `object-fit:contain` para conservar el tamaño natural disponible y la proporción. Las vistas lateral e inferior están en una cuadrícula de dos columnas debajo, cada una con su caption.
- Se retiró de M5 la referencia a `m7_probador_linea_brillo_alto.png`, sin borrar el recurso. En el HTML de M3 no estaba esa referencia exacta; M3 ya usa `m3_probador_luz_tenue_fuente.png` y `m3_probador_luz_intensa_fuente.png`. M3 se dejó sin cambios para evitar retirar las imágenes que sí corresponden a su tema.
- Las seis imágenes implicadas existen en `assets/images/` en la rama de trabajo.
- CSS nuevo limitado a `.m5-module`; no se modificaron reglas globales de secuencias ni el HTML de M3.

## Verificación estática y Code Review
- M5 y M3: análisis de etiquetas sin cierres huérfanos, sin anidamiento incorrecto y sin etiquetas abiertas.
- CSS: llaves balanceadas.
- Los dos recursos Mitsubishi aparecen una vez cada uno y dentro del contenedor de imágenes vertical.
- Las tres imágenes GV58LAU aparecen una vez cada una; la imagen general precede a las dos vistas de detalle.
- Encabezado y subtítulo aparecen una sola vez; se conserva el texto técnico y de seguridad.
- La referencia del probador M7 ya no aparece en M5 ni en M3; el archivo fuente permanece en el repositorio.
- Code Review estático: PASS, sin bloqueos estructurales detectados.
- QA visual en navegador: pendiente; no se declara inspección visual real en móvil/escritorio.

## Estado
Implementación, comparación con respaldos, validación estática, Code Review y registro completados. Los respaldos temporales se compararon con los archivos finales y se eliminaron después del Code Review, conforme a la norma de limpieza.
