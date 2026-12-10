# Auditoría e implementación — MAN-M4-M5-REORG-001

- Fecha: 2026-12-10.
- Repositorio: infogpstech/Manual.
- Rama: redesign/manual-ux-2026-11-30. La rama main permanece protegida y sin cambios.
- Alcance: reorganización temática y jerárquica de los módulos 4 y 5.

## Estado inicial
- `modulos/modulo4.html` agrupaba ensamble, empalmes, terminales y calidad bajo «Arnés y conexiones», además de incluir voltaje/relé, identificación de cables e higiene.
- `modulos/modulo5.html` contenía medidas de seguridad personal y vehicular, prevención de accidentes, cortocircuitos, uso de herramientas e identificación de cables.
- Las cuatro imágenes `m4_higiene_orden1.png` a `m4_higiene_orden4.png` existen en `assets/images`.
- El directorio de gestión contiene `NORMAS_DESARROLLO.md` y `Norma_contextual_contenido.md`. No se encontró `documentos/gestion/Normas_repositorio.md`; tampoco se encontró `README.md`, el archivo disponible es `README.txt`.

## Respaldo
- Copias previas exactas disponibles en `documentos/gestion/respaldos/MAN-M4-M5-2026-12-10/`: `modulo4.html.bak`, `modulo5.html.bak` y `navigation.js.bak`.
- Los SHA de los respaldos de módulos coinciden con los blobs originales consultados: M4 `e78be8458b41546e161f0084e4161e48cfc994aa`; M5 `0e0eb5ecce0d9e8d88d4e6c0f21a0726e5192dc4`.

## Cambios aplicados
- Módulo 4: primera sección «4.1. Medidas de Orden, Seguridad y Precaución», integrando los tres apartados de seguridad del antiguo módulo 5 y la sección de higiene existente.
- Módulo 4: «4.2. Identificación de cables especiales y circuitos sensibles», usando el desarrollo ampliado de identificación de cables y sus advertencias.
- Módulo 4: el protocolo de calidad y entrega se renumera como 4.3.
- Módulo 5: recibe ensamble del arnés, empalmes/encintado y terminales remachables como 5.1, 5.2 y 5.3.
- Se retiran del contenido publicado las dos entradas «Identificación del voltaje y selección del relé» y su texto.
- Se actualizaron los títulos de ambos módulos. El panel lateral se alimenta de los botones de acordeón existentes mediante la navegación compartida.

## Pendientes de validación
- La correspondencia visual individual de las cuatro imágenes de higiene debe confirmarse inspeccionando sus contenidos gráficos; por ahora se incorporaron en secuencia alrededor de los bloques de higiene.
- Falta ejecutar validación local/render en navegador y Code Review completo.
- Debe verificarse el contenido de fuente documental en las secciones completas de orden, higiene y seguridad antes de dar la tarea por cerrada.


## Revisión de jerarquía
- Se asignó numeración secundaria a los subtítulos del primer segmento de M4 y al apartado 4.2; los acordeones principales permanecen únicamente en 4.1, 4.2 y 4.3.
- En M5 se numeraron los subtemas de ensamble, empalmes y terminales sin crear acordeones adicionales.
- La navegación lateral se construye a partir de los botones `.accordion`; por tanto, refleja los tres apartados principales de M4 y los tres de M5 sin requerir cambios en `navigation.js`.
- La inspección automática de balance de etiquetas confirma que M5 está balanceado. M4 presenta el mismo desbalance de dos cierres `div` que ya existía en el respaldo previo; no se introdujo por esta reorganización.


## Validación estática y cotejo de fuente
- La sección de higiene fue cotejada con la sección 4.4 «Higiene y Limpieza Durante y Después de la Instalación» de `documentos/fuentes/manual/manual.html`. Se conservaron las reglas de limpieza durante la instalación, protección de superficies, organización de herramientas, retiro de residuos, limpieza final y entrega del vehículo.
- M4 contiene tres acordeones principales (4.1, 4.2 y 4.3); M5 contiene tres (5.1, 5.2 y 5.3). Los subtemas se numeraron dentro de cada apartado sin crear acordeones independientes.
- Validación estática: no quedan referencias al apartado de identificación de voltaje/selección del relé; M5 ya no contiene el encabezado de seguridad personal; M4 incluye las cuatro imágenes nuevas.
- Integridad gráfica por referencias: se compararon los recursos de M4 y M5 antes y después. Las 43 referencias únicas anteriores siguen presentes; se agregaron las cuatro imágenes de higiene. No se detectaron referencias de imagen perdidas.
- Navegación: `navigation.js` construye el índice a partir de los botones `.accordion`; no requirió modificación y tomará los nuevos títulos de ambos módulos.
- Balance de etiquetas: M5 mantiene balance de contenedores `div`. M4 ya presentaba dos cierres `div` adicionales en el respaldo anterior; el mismo balance permanece después del cambio, por lo que no es una regresión de esta tarea.

## Pendientes de cierre
- Inspeccionar visualmente cada archivo `m4_higiene_orden1.png`–`m4_higiene_orden4.png` para confirmar que su ubicación coincide exactamente con el contenido representado. Los textos alternativos se dejaron neutrales para no atribuirles un contenido no verificado.
- Completar la búsqueda integral de todas las precauciones de la fuente original y cotejar las secciones de seguridad trasladadas, además de la sección 4.4 de higiene ya cotejada.
- Ejecutar pruebas en navegador (móvil y escritorio), comprobar apertura de acordeones y navegación lateral, revisar diff completo y completar Code Review. La implementación está aplicada, pero la tarea no debe marcarse como cerrada hasta resolver estos puntos.
