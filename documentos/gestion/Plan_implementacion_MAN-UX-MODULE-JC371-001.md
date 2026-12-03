# Plan de implementación — M12: instalación de Dashcam JC371
Fecha: 2026-12-03
Rama: redesign/manual-ux-2026-11-30

## Objetivo
Crear un módulo de instalación específico para JC371 4G AI Dashcam, reutilizando los procedimientos generales ya existentes y evitando duplicar texto o imágenes entre DOCX/PDF.

## Fuentes y método
- Fuente primaria: `documentos/fuentes/Dashcam_JC371_Manual_v2.docx`.
- Cotejo visual/paginación: `Dashcam_JC371_Manual_v2.pdf` (15 páginas).
- DOCX es la fuente canónica de medios. Se deduplican los dos pares exactos image26/image28 y image27/image29, y se evita reimportar recortes PDF visualmente equivalentes.
- Auditoría detallada: `documentos/gestion/Auditoria_MAN-UX-ST907-JC371-SOURCES-001.md`.

## Estructura propuesta
1. Identificación del equipo, componentes y advertencias de instalación.
2. Preparación y revisión del vehículo; enlazar a M1 para desmontaje genérico de molduras/protección.
3. Diagrama del arnés y conexiones utilizadas: B+, GND y ACC. Advertir que SOS/relés de apagado remoto no se instalan en este servicio.
4. Identificación de alimentación B+ constante y ACC con multímetro/diagrama de fusibles; usar valores y fusibles conforme al arnés, sin posiciones universales.
5. Recorrido seguro del cableado bajo molduras y pilar A, sin interferir con airbags ni visión.
6. Montaje de la base y unidad en parabrisas, limpieza, adhesivo 3M y ajuste de cámara.
7. Cámaras adicionales opcionales, escenarios de instalación y límites (no es cámara de reversa).
8. Pruebas de alimentación, GNSS, celular y video.
9. Registro de SIM/IMEI en orden de trabajo.

## Imágenes candidatas
image2, image6, image8, image10, image13, image14, image15, image16, image17/image18, image19, image20, image21, image22, image23, image24, image25, image31. Elegir solo las figuras necesarias y usar una sola versión canónica por contenido; no incluir imágenes genéricas de desmontaje ya cubiertas en M1. image9 solo si se documenta explícitamente OBD2 como opción de ciertos modelos.

## Bloqueos de publicación
- Resolver discrepancia de ubicación: sección 4.4 dice parte inferior central; paso 6/figura dicen parte superior central detrás del retrovisor.
- Mantener fuera del procedimiento SOS y relé de apagado remoto.
- Presentar OBD2 solo como alternativa cuando el modelo lo admita.
- No indicar modelo/capacidad de SIM o SD que la fuente no especifique.

## Pruebas de aceptación
- Cotejo de texto con DOCX y PDF.
- Validación de imágenes y deduplicación por SHA-256/perceptual hash.
- Revisión de conexiones, advertencias y pruebas.
- No duplicar procedimiento general M1.
- HTML/IDs, alt, enlaces, navegación, responsive 390 px/escritorio, teclado, axe y Pages.


## Dependencias obligatorias de publicación M12 — 2026-12-03
- Auditoría: documentos/gestion/Auditoria_MAN-MODULE-JC371-NAV-001.md.
- La navegación tiene dos límites fijos en assets/js/navigation.js: paginación currentModule < 11 y carga de TOC length 11. Ambos deben pasar a 12 cuando se publique M12.
- QA visual: ampliar bucle M1–M11 y reemplazar la aserción de iframes M11 por verificación de dos imágenes estáticas y cero visor/enlace PDF.
- QA navegación: 11 grupos, 11 rutas y condición M11 terminal; ampliar a 12, probar M11→M12 y M12 terminal.
- QA accesibilidad: ampliar objetivos de 11 a 12 módulos.
- Actualizar README.txt y Pruebas_Beta_Manual.md a doce módulos.
- No crear M12 aislado del TOC/búsqueda/paginación/QA; publicar módulo, assets y dependencias en lote coherente.
- Mantener bloqueada solo la afirmación de ubicación final JC371 hasta validación técnica; continuar el resto del contenido.
