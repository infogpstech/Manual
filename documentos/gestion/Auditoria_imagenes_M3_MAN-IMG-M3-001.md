# Verificación de imágenes — M3

- Fecha: 2026-12-08.
- Rama: `redesign/manual-ux-2026-11-30`.
- Módulo: M3.
- Fuentes visuales consultadas: `documentos/fuentes/manual/manual020.png` a `manual036.png`; presentaciones de Biblioteca `Modulo1_Presentacion_1_Protocolo_y_Orden.pptx` y `Modulo1_Presentacion_2_Recepcion_e_Inspeccion.pptx`.
- Estado: **REVISIÓN PARCIAL**, con hallazgos visuales registrados para seguimiento.

## Inventario y carga

- 38 elementos `img` y 37 rutas únicas en M3.
- Todas las rutas corresponden a archivos existentes en `assets/images/`.
- Los tres iconos de advertencia con `alt=""` son decorativos y están acompañados por texto; el test QA se corrigió para aceptar ese uso semántico sin relajar el requisito para imágenes informativas.
- No se identificaron códigos QR, enlaces YouTube, `iframe` ni reproductores de video en M3.

## Comparación con PDF y presentaciones

| Fuente | Contenido visual | Correspondencia web | Resultado |
|---|---|---|---|
| PDF pág. 20 | Consumibles, terminales y materiales; herramientas | M3 muestra consumibles/terminales; las herramientas se distribuyen en M5 | Correspondencia por módulo |
| PDF págs. 21–22 y presentación Protocolo y Orden, diap. 4 | Ejemplo de orden completada y formato en blanco | M3 presenta el formato en blanco | El ejemplo completado no está representado; registrar decisión sobre incorporación/redacción de datos de muestra |
| PDF pág. 23 y presentación Recepción e Inspección, diap. 3 | Dos fotografías: saludo/presentación y solicitud/entrega de llaves | M3 usa `m3_procedimiento_recepcion_vehiculo.webp`, una infografía compuesta de cuatro pasos | **Diferencia visual pendiente:** la infografía web no es la figura exacta de la fuente; sus pasos adicionales sí están respaldados por el texto/otras etapas, pero debe decidirse su sustitución por las dos fotografías fuente |
| PDF pág. 24 y presentación, diap. 4 | Identificación del vehículo | `m3_identificacion_vehiculo.webp` | Correspondencia visual |
| PDF pág. 25 y presentación, diap. 5 | Aseguramiento del área | `m3_aseguramiento_area_trabajo.webp` | Correspondencia visual |
| PDF pág. 26 y presentación, diap. 6–7 | Inspección visual interior y evidencia | `m3_protocolo_inspeccion_visual_interior.webp` | Correspondencia visual |
| PDF págs. 27–29 y presentación, diap. 8–10 | Encendido, testigos y funciones del vehículo | Secuencia de imágenes de M3, testigos y funciones | Correspondencia temática y de orden |
| PDF págs. 30–32 | Inspección interior/exterior y comunicación | Fotografías/figuras de M3 | Correspondencia visual |
| PDF págs. 33–35 | Baterías, comprobación de tensión y relés | Diagramas y fotografías de M3 | Correspondencia visual |
| PDF pág. 36 | Tipos de cable coaxial/fibra óptica | Pertenece al contenido de cableado de M4, no al alcance gráfico de M3 | Revisar en M4 |

## Baterías: orden, captions y responsive

El reporte del workflow `QA visual responsive del manual`, ejecución `48058798592`, artefacto `qa-m3-battery-sequence-335`, concluyó **PASS**:

- 390 px: serie primero, paralelo después, fotografías al final; una columna.
- 768 y 1366 px: orden conservado; dos columnas para el par de diagramas.
- Captions: «Conexión en serie: 24 V y 200 Ah» y «Conexión en paralelo: 12 V y 400 Ah».
- 38 imágenes cargadas, cero rutas rotas, cero overflow, cero errores de página/consola.
- El fallo anterior era un falso positivo del test: trataba `alt=""` en iconos decorativos como ausencia de texto alternativo. Se corrigió el test para permitirlo solo en `.warning-icon`.

## Hallazgos pendientes

1. **Infografía de recepción:** confirmar sustitución de la composición web de cuatro pasos por las dos fotografías originales de la presentación (saludo y entrega de llaves), o documentar formalmente la composición como síntesis aprobada.
2. **Orden de trabajo:** decidir si se incorpora una muestra completada con datos de ejemplo debidamente revisados; el formato en blanco sí está presente y corresponde a la fuente de la página 22.
3. **Página 37:** el PNG de referencia es un marcador sin contenido visual útil; no se usa como evidencia de figura.
4. No alterar imágenes de batería: el orden, captions y comportamiento responsive pasan QA.

## Resultado

M3 queda revisado parcialmente. No se detectaron recursos ausentes ni problemas de carga; las discrepancias de recepción y ejemplo de orden quedan registradas para resolver sin inventar material. La regla QR no aplica a M3. Continuar el trabajo independiente en M4 y volver a cerrar estos hallazgos antes de declarar la auditoría global terminada.
