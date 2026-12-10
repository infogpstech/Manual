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
