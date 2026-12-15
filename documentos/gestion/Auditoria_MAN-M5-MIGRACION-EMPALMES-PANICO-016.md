# Auditoría — MAN-M5-MIGRACION-EMPALMES-PANICO-016

- Fecha: 2026-12-15.
- Repositorio: `infogpstech/Manual`.
- Rama de trabajo: `redesign/manual-ux-2026-11-30`.
- Rama protegida: `main` (fuera del alcance; no modificar).
- Alcance: migración y reorganización en M5 del contenido fuente desde «3. Empalmes» (página 47) hasta el tema «5.5. Botón de Pánico» (inicia en página 55 y continúa hasta página 57), con recursos gráficos y acordeones.
- Fuente de texto principal: `documentos/fuentes/manual/manual.html` (HTML derivado del manual fuente).
- Referencias visuales: `documentos/fuentes/manual/manual047.png` a `manual057.png`; corresponden a las páginas del documento fuente. Los DOCX divididos en siete partes y el PDF permanecen intactos.

## Archivos y estado de rama

- `modulos/modulo5.html`: SHA auditado `775215fe6688d547a14c9353ab08815eab700f67`.
- `assets/css/style.css`: SHA auditado `9ee65febacec01a60cb7ee9a5b08e29c1b3da22c`.
- `documentos/fuentes/manual/manual.html`: SHA `c2727b9ef46d6fd9f78c4e6ebd6eac3185fbc035`.
- `documentos/gestion/NORMAS_DESARROLLO.md`: leído íntegramente. Se aplica la norma de conservar el contenido y los recursos originales; no publicar nombres de archivos fuente ni identificadores internos en el contenido didáctico.
- `documentos/gestion/Checkpoint.md`: revisado. M5 ya incluye 5.1 Ensamble, 5.2 Configuración del relé y 5.3 Terminales remachables. Los acordeones se generan con `.accordion` y panel hermano.
- No se encontraron `README.md`, `contexto_personal.md` ni `Tareas_Activas.md` en la raíz de esta rama; el checkpoint vigente sí está en `documentos/gestion/Checkpoint.md`.

## Secuencia fuente cotejada

El texto del HTML fuente confirma esta secuencia:

1. Página 47: «3. Empalmes» e inicio de «3.1 Empalme Wester Short».
2. Páginas 48–49: demostración del Wester Short y «3.2 Empalmes tipo T para derivaciones», con explicación de la derivación y el tratamiento de conductores de diferente o igual calibre.
3. Página 50: continuación de las derivaciones y comienzo de «4. Encintado».
4. Páginas 50–52: protección de empalmes y conexiones, encintado del arnés, fijación inicial, corte preciso y encintado de empalmes.
5. Páginas 52–55: «5. Uso de Terminales Remachables», terminales hembra, proceso de remachado, técnicas, compatibilidad de terminales y conexiones especiales a chasis y batería.
6. Páginas 55–57: «5.5. Botón de Pánico», características, señal temporal, longitud de conductores, polaridad, conexión al GPS y negativo constante, ocultamiento y ubicaciones recomendadas.

Las páginas 47–57 se inspeccionaron visualmente mediante las imágenes de página incluidas en la carpeta fuente. La migración debe seguir el orden de lectura del documento, no el orden de nombres de los archivos de imagen.

## Estado actual de M5 y hallazgos

- Solo existen los acordeones principales 5.1, 5.2 y 5.3.
- No hay un apartado autónomo de empalmes ni de encintado. Por ello faltan en M5 los temas 3 y 4 de la secuencia fuente.
- El bloque actual 5.3 contiene terminales, botón de pánico, evaluación del bloqueo remoto y selección de alimentación.
- Dentro del bloque de terminales hay dos párrafos que explican empalmes tipo T (cable derivado de menor calibre y expansión de terminal de unión). Por su materia y por el orden de la fuente, esos párrafos pertenecen al nuevo apartado «Empalmes» y no deben quedar duplicados dentro de «Terminales».
- El texto actual de terminales incluye adaptaciones y aclaraciones técnicas posteriores; deben conservarse. Hay contenido fuente adicional sobre terminales compatibles, cable blanco/café y conexión a pines 85/30 que debe cotejarse e integrarse sin borrar las aclaraciones actuales.
- El bloque actual de botón de pánico está resumido respecto a la fuente. Faltan detalles de funcionamiento, longitud de cables, recomendación de ubicación previa al corte/ajuste, conexión y secuencia de ubicaciones. Se debe completar, conservando las aclaraciones actuales compatibles.
- El apartado de botón de pánico actualmente contiene cinco referencias de imágenes; la fuente visual abarca páginas 55–57. Se debe cotejar la posición de cada figura con la secuencia fuente y evitar repetir recursos.
- Los scripts existentes `assets/js/main.js` y `assets/js/navigation.js` inicializan automáticamente los botones `.accordion` y construyen la navegación lateral a partir de ellos. No se prevé necesitar cambios JavaScript.

## Recursos gráficos localizados

### Empalmes y encintado

- Ya existen en `assets/images`: `m2_empalmes_1.png`, `m2_empalmes_2.png`, `m2_empalmes_3.png`, `m2_empalmes_4.png`, `m2_empalmes_6.png`, `m2_empalmes_7.png`, `m2_empalmes_8.png`, `m2_empalmes_9.png` y `m2_empalmes_10.png`.
- Las imágenes 1 y 2 están referenciadas en el apartado de motocicletas ya existente y corresponden a la configuración del relé; no deben duplicarse como ilustraciones de empalmes.
- Las imágenes 3, 7, 6, 8, 4 y 9 muestran secuencias/ejemplos de Wester Short, derivaciones tipo T, conexiones en el vehículo y encintado. Deben insertarse según su correspondencia visual y secuencia.
- `m2_empalmes_5.png` no existe en el árbol actual. `m2_empalmes_10.png` comparte el mismo SHA que `m2_boton_de_panico_3.png`; no se debe asumir que es una figura independiente.
- En la página 47 aparece una fotografía aislada del empalme Wester corto que no se identificó como archivo independiente en `assets/images`. La secuencia paso a paso está disponible en `m2_empalmes_3.png`; revisar si esa figura aislada está duplicada en la secuencia o si requiere extracción del DOCX/PDF antes de cerrar la migración.

### Terminales y botón de pánico

- Están presentes `m2_uso_de_terminales_remachables_1.png` y `m2_uso_de_terminales_remachables_3.png` a `m2_uso_de_terminales_remachables_7.png`; la referencia `m2_uso_de_terminales_remachables_2.png` existe pero actualmente no se utiliza en M5.
- Están presentes y referenciadas `m2_boton_de_panico_1.png` a `m2_boton_de_panico_5.png`.
- Las capturas fuente de páginas 56–57 muestran ejemplos adicionales de ubicación/instalación. Debe comprobarse si están representados por las cinco imágenes existentes; no inventar ni reconstruir figuras si no se localiza el recurso original.
- No se eliminarán archivos de imagen ni documentos fuente.

## Hallazgos registrados

| ID | Archivo / sección | Hallazgo | Acción |
|---|---|---|---|
| M5-MIG-01 | `modulos/modulo5.html` | Faltan los apartados de empalmes y encintado. | Añadir acordeones 5.3 y 5.4 con contenido fuente íntegro. |
| M5-MIG-02 | Bloque actual de terminales | El contenido de empalmes tipo T está ubicado dentro de terminales. | Trasladarlo a 5.3, sin duplicarlo ni perder sus explicaciones. |
| M5-MIG-03 | Sección de terminales | Numeración y contenido no reflejan el orden fuente completo. | Renumerar como 5.5 y completar cotejo de contenido/figuras. |
| M5-MIG-04 | Botón de pánico | La explicación actual está resumida y no reproduce todo el desarrollo fuente. | Separar en acordeón 5.6 y completar el contenido conservando adiciones actuales compatibles. |
| M5-MIG-05 | Acordeones y navegación | La sección actual mezcla terminales, botón de pánico y temas posteriores. | Crear acordeones adyacentes y actualizar los encabezados posteriores, respetando el comportamiento automático de JS. |
| M5-MIG-06 | Recursos de empalmes | Hay un hueco en la secuencia de nombres de imagen y una figura fuente no localizada como archivo independiente. | Usar los recursos existentes comprobados; registrar cualquier recurso fuente pendiente, sin sustituirlo por una recreación. |
| M5-MIG-07 | Recursos terminales/pánico | Una imagen de terminal existente no se utiliza; la secuencia fuente de páginas 56–57 debe cotejarse. | Incorporar las imágenes solo en su posición fuente comprobada y conservar proporciones. |

## Plan de implementación

1. Crear respaldos íntegros de `modulos/modulo5.html` y `assets/css/style.css`.
2. Añadir acordeón 5.3 «Empalmes» y trasladar allí los párrafos de derivaciones tipo T actualmente mal ubicados.
3. Integrar el texto completo de Wester Short y derivaciones tipo T en orden, con figuras existentes y composiciones que sigan la disposición de las páginas fuente.
4. Añadir acordeón 5.4 «Encintado» con sus recomendaciones y técnicas, preservando la secuencia de texto e imágenes.
5. Renumerar el acordeón de terminales como 5.5; completar el cotejo del contenido de terminales sin eliminar las mejoras ya existentes.
6. Separar el botón de pánico como acordeón 5.6 y completar sus características, polaridad, instalación y ubicaciones, conservando las figuras existentes en orden fuente.
7. Reubicar los apartados posteriores de evaluación de viabilidad y fuente de alimentación como 5.7 y 5.8, sin alterar su contenido.
8. Añadir únicamente CSS específico de M5 para reproducir las composiciones de las figuras. No añadir JS en línea ni alterar scripts globales.
9. Comparar con respaldos, validar jerarquía y orden de acordeones, integridad de etiquetas, IDs, referencias de imágenes y alcance del diff; ejecutar Code Review estático.
10. Actualizar `CHANGESLOGS.md` y `documentos/gestion/Checkpoint.md`; eliminar respaldos temporales después de la comparación.

## Restricciones

- No modificar `main`.
- No modificar el contenido de `documentos/gestion/NORMAS_DESARROLLO.md` ni los archivos fuente.
- No eliminar ni sustituir contenido técnico o imágenes fuente.
- No introducir imágenes recreadas o genéricas para cubrir recursos no localizados.
- No alterar los apartados 5.1 y 5.2 ni las secciones de otros módulos.
- Mantener las imágenes con proporción natural (`height:auto`, `object-fit:contain`) y usar dimensiones responsivas sin recortar el contenido.
- No añadir JavaScript en línea ni manejadores en HTML.
- La inspección visual en navegador se declarará pendiente si no se puede ejecutar.
 
## Estado de auditoría

Auditoría de contenido, estructura y recursos completada. No se han modificado archivos productivos en esta fase.

## Implementación

- Se añadieron los acordeones 5.3 «Empalmes» y 5.4 «Encintado».
- El contenido de empalmes tipo T que estaba dentro de terminales se trasladó a 5.3 y aparece una sola vez.
- Se reorganizó la secuencia existente: 5.5 «Uso de Terminales Remachables», 5.6 «Botón de pánico», 5.7 «Evaluación de viabilidad del bloqueo remoto» y 5.8 «Selección de la fuente de alimentación».
- En terminales se incorporó el apartado de terminales compatibles, las conexiones de cable blanco/café a los pines 85/30 y la imagen correspondiente que ya estaba disponible en los recursos.
- El botón de pánico se completó con funcionamiento temporal, longitud de conductores, polaridad, conexión, negativo constante y ubicaciones recomendadas. Se conservaron las aclaraciones y las figuras ya existentes.
- Las composiciones visuales de las páginas 49, 50, 51 y 57 se incorporaron como imágenes de página para conservar la distribución, alineación y escala relativas de las figuras originales. Se reutilizó la secuencia gráfica de Wester Short y se conservaron las imágenes individuales ya existentes de terminales y pulsadores.
- CSS agregado al final de `assets/css/style.css`, limitado a `.m5-module`. No se añadieron estilos en línea ni JavaScript. Los scripts `main.js` y `navigation.js` permanecen sin cambios.

## Verificación y Code Review

- Orden de acordeones: PASS — 5.1, 5.2, 5.3, 5.4, 5.5, 5.6, 5.7 y 5.8.
- Cada botón acordeón tiene su panel inmediatamente después: PASS.
- Balance de etiquetas `div`: PASS — 57 aperturas y 57 cierres; el respaldo tenía 49/49.
- Balance de figuras: PASS — 30 etiquetas de apertura y 30 de cierre.
- Listas ordenadas/no ordenadas: PASS — etiquetas balanceadas.
- Referencias de imágenes: PASS — todas las rutas utilizadas existen en la rama.
- Contenido de empalmes tipo T: PASS — trasladado y presente una sola vez.
- Contenido de terminales y botón de pánico: PASS — textos fuente clave, cableado blanco/café, terminales, polaridad, función temporal y ubicaciones presentes.
- IDs existentes de terminales, evaluación y alimentación: conservados.
- CSS: PASS — llaves balanceadas y selectores limitados al módulo 5.
- Scripts globales y demás módulos: sin cambios.
- Comparación contra respaldos: PASS — cambios limitados al alcance auditado.
- Code Review estático: PASS, sin errores bloqueantes detectados.

### Observación de recurso fuente

La fotografía aislada del empalme Wester Short que aparece al final de la página 47 no se localizó como archivo individual en `assets/images`. La secuencia completa y el resultado del empalme sí están representados en la imagen de pasos Wester Short incorporada. Se registra esta diferencia para cotejo visual final; no se inventó ni recreó la fotografía faltante. La carpeta fuente conserva las páginas originales.

### Pendiente

- QA visual real en navegador (escritorio y móvil): pendiente; no se declara ejecutado.
- Confirmación visual final de la fotografía aislada de página 47: pendiente de extracción/cotejo si se requiere como figura independiente.

Estado: implementación y validación estática completadas. Los respaldos se compararon con los archivos finales y se eliminaron después del Code Review, conforme a la norma de limpieza.

- Limpieza del repositorio: PASS — respaldos temporales retirados; no quedan archivos temporales de esta tarea.
