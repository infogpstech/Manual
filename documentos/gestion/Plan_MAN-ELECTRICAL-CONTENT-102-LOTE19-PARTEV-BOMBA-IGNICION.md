# Plan — MAN-ELECTRICAL-CONTENT-102, lote 19 / Parte V: bomba e ignición

- Rama: `redesign/manual-ux-2026-11-30`; base protegida `main` (NO MODIFICAR).
- Fuente: `Manual Borrador_parte V.docx`, §§6.5.2–6.5.3; artifact de extracción 15596249451.
- Destino: `modulos/modulo7.html`, panel 7.5.

## Auditoría y alcance
1. Cotejar el texto fuente sobre comportamiento de alimentación de bomba y localización de fusibles/relés de ignición.
2. Añadir únicamente criterios de lectura y reconocimiento que no contradigan las normas de seguridad del repositorio.
3. Delimitar el ejemplo Ford Territory 2025 a su modelo/año documentado: RY02 relé de encendido n.º 1 y F29 10 A fusible principal de encendido bajo el capó.
4. Inspeccionar los medios originales, excluir los que tienen marcas de agua y no generalizar ejemplos sin identificación de vehículo.
5. Respaldar M7, implementar, comparar y registrar checkpoint/changelog en el mismo commit.

## Resultado de esta fase
- Incorporadas tres categorías de comportamiento de alimentación de bomba: tradicional, tipo ignición y temporizada, expresadas como referencias no universales.
- Ampliada la lectura de referencias IGN/IG1/IG2 y el ejemplo Ford Territory 2025.
- Se excluyen image5 e image6 por marcas de agua; image7 queda sin modelo/año confirmado; image15–17 quedan identificadas para uso únicamente contextual, pendiente procedencia/variante e integración binaria.
- No se agregaron procedimientos de corte, puentes, pinouts ni asignaciones de color.

## Pendientes
- Validar procedencia y correspondencia de los medios antes de publicación.
- Integrar los binarios originales y generar previsualización responsive con estilos reales.
- Continuar el cotejo de la siguiente sección fuente no cubierta.


## Reconciliación de medios — 2026-12-05
- **Estado:** integración binaria completada en el HEAD de trabajo.
- image15/image16/image31 están publicadas como WebP en `assets/images/` y referenciadas en M7 §7.5 con alt y pie. La auditoría estática confirma carga diferida y CSS responsive con proporción conservada.
- image17 sigue retenida hasta confirmar correspondencia exacta; image5/image6 se excluyen por marcas de agua.
- **Criterio pendiente:** inspección visual real en móvil y escritorio y aceptación Beta. La inspección estática no sustituye esa prueba.
- No se requieren cambios de producción adicionales para la integración de estos tres medios.


## Seguimiento image17 — cotejo visual selectivo (2026-12-05)

1. Extraer únicamente `word/media/image17.png` desde Parte V DOCX mediante CI, validando SHA-256 `f1c89c5d4dc981ccd2d375139a0dacc01bce748d80de321da736fad4d3ecd131` y 1,105,773 bytes.
2. Descargar solo el artifact `parte-v-image17-selectiva` y revisar visualmente la fotografía, etiquetas, caja y elementos identificables.
3. Contrastar con el ejemplo de tabla/diagrama Ford Territory 2025 image15/image16 y con el texto fuente inmediato; no inferir modelo/variante si la fotografía no lo demuestra.
4. Si no puede acreditarse la correspondencia exacta, mantener image17 excluida y registrar el motivo. Si se confirma, abrir una tarea de integración separada con backup, diff, Code Review y previsualización responsive.
5. No publicar procedimientos, ubicaciones de pines, puentes ni instrucciones de corte derivados de la imagen.


## Resultado del cotejo selectivo image17 (2026-12-05)

- Run `47562251079` SUCCESS; artifact selectivo `15951310143`; SHA-256/tamaño verificados.
- Inspección visual: fotografía de caja de fusibles/relés con flecha naranja; no hay identificación legible de vehículo, referencia de caja o variante.
- El encabezado contextual Ford Territory 2025 no basta para probar que la fotografía y las tablas/esquemas correspondan a la misma variante exacta.
- Decisión: conservar image17 sin publicar. No se abre tarea de integración ni se modifica producción. Solo reconsiderar con evidencia OEM/identificación verificable de la variante.
