# Tareas activas — continuación 27

Repositorio: infogpstech/Manual  
Rama: redesign/manual-ux-2026-11-30  
Base protegida: main (NO MODIFICAR).  
Fecha: 2026-12-03.

## MAN-IMG-HORIZONTAL-GROUPS-002 — cierre QA global de grupos de imágenes
- **Estado:** IMPLEMENTACIÓN VISUAL PASS; corrección de accesibilidad en validación.
- Responsive run 47166943252: 67/67 PASS, 0 incidencias; navegación/teclado 115/115 PASS; GitHub Pages SUCCESS.
- Axe reportó 10 violaciones moderadas `landmark-unique` por etiquetas ARIA repetidas en grupos de M2, M3, M4, M5 y M7. Se modifica `assets/js/image-layout.js` para generar etiquetas contextuales únicas por página y se agrega aserción en `scripts/qa/visual-manual.cjs`.
- Pendiente: repetir axe, responsive y navegación; revisar manualmente los casos axe incomplete; inspeccionar capturas 390/1366; confirmar Pages; actualizar cierre solo con PASS.
- Respaldos previos: `image-layout.js` blob 9311e0f5d4d6156f657e3ea37c4c2851633a1423; QA previo blob 45f5ddf2a17146e09201e5cf772d89f61512d915.

## MAN-MODULE-ST907-BACKUP-001 — M11 instalación GPS de respaldo ST-907
- **Estado:** FUENTE AUDITADA; preparación de implementación.
- Fuente canónica: `documentos/fuentes/GPS Tracker ST.docx`; PDF homónimo para cotejo visual. Extracción validada en Actions run 47132772301.
- Contenido confirmado: uso solo en vehículos financiados por CrediQ como complemento GV58LAU/GV310LAU; instalación independiente, ubicación física distinta y oculta; +12 V constante pin 86/cable rojo; GND pin 85/cable negro; no usar pin 30/verde ni pin 87a/azul; +12 V y GND desde puntos distintos; orden de trabajo con prefijo R2 en IMEI y SIM, campos Serie 1/Serie 2; pruebas con monitoreo solo ubicación.
- Límites: no hay distancia mínima, amperaje/fusible, calibre, recorrido o secuencia de desmontaje en la fuente. No inventar esos detalles. No incluir comandos AT/APN/servidor/frecuencia ni consultas internas.
- Recursos: image2.jpeg (500×500, SHA-256 a90f2e57436920630ca3b0ddd428b21c1d7c8cd6ebc11bc5428485c14a2f7934) unidad/arnés; image3.png (1280×622, SHA-256 69a39a34853f1646026dcb09cb0dbbafc2b6a0b248ae3d3d6b1d2c69e8aae04a) orden de trabajo. Usar una vez cada uno; no duplicar recortes PDF.
- Requisito del responsable: fuente de alimentación constante, segura e independiente/alejada de GPS principal; indicar que no se instale cerca de la unidad principal sin inventar una distancia numérica.
- Siguiente: auditar navegación y paginación M1–M10, módulo 10 y recursos; crear M11 con referencias a procedimientos generales existentes, actualizar navegación/índice/búsqueda y pruebas M1–M11.

## MAN-MODULE-JC371-DASHCAM-001 — M12 JC371
- **Estado:** EN ESPERA de confirmación técnica sobre discrepancia de ubicación (parte inferior central vs parte superior central detrás del retrovisor).
- No fijar una ubicación única hasta confirmar. Excluir conexiones SOS y relé remoto, no presentar OBD2 como estándar.


## MAN-M2-INTRO-SECTION-001 — reescribir la introducción técnica de M2
- **Estado:** AUDITADA Y REGISTRADA; implementación pendiente.
- Hallazgo: `modulos/modulo2.html`, sección 2.1 «Introducción Técnica» (líneas 28–42 en el HEAD auditado), presenta nuevamente el propósito general del manual, el perfil del aspirante y el alcance global de la capacitación. No es una copia literal de M1, pero sí repite semánticamente la función de la introducción general.
- Referencia: M1, sección inicial «Propósito del manual».
- Acción: reescribir solo M2 §2.1 para introducir específicamente el tema «Sistemas GPS», anticipando brevemente los componentes y principios de funcionamiento que se desarrollarán y su relación con la instalación e integración vehicular. Debe servir de transición a los apartados técnicos siguientes, no de segunda introducción al manual.
- Restricciones: conservar título y ubicación; no repetir propósito ni público objetivo; no adelantar pinouts, procedimientos o especificaciones sin respaldo; no modificar apartados posteriores.
- Auditoría: `documentos/gestion/Auditoria_MAN-M2-INTRO-SECTION-001.md` (commit d18ac7527233540c4bc681b13df85518bbbde044).
- Antes de editar: respaldar exactamente `modulos/modulo2.html`; realizar cambio mínimo; comparar diff; ejecutar Code Review, QA responsive, navegación y axe aplicable. No modificar `main`.
