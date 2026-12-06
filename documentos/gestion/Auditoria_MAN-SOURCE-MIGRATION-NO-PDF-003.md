# Auditoría — MAN-SOURCE-MIGRATION-NO-PDF-003

- Fecha: 2026-12-03.
- Repositorio: `infogpstech/Manual`.
- Rama auditada: `redesign/manual-ux-2026-11-30`.
- HEAD verificado: `9599e3f4c5d80e70298711f90e5ce85a422e6a25`.
- Base protegida: `main`; no modificar.
- Fuentes auditadas: `GPS Tracker ST.docx/.pdf`, `Dashcam_JC371_Manual_v2.docx/.pdf`, estructura M1–M11, normas, README, checkpoint, tareas y plan de migración.

## 1. Normativa y estado del proyecto

- Se leyó íntegramente `documentos/gestion/NORMAS_DESARROLLO.md` y `documentos/gestion/Normas_repositorio.md`.
- La arquitectura se describe en `README.txt`; no existe `README.md` en la raíz.
- El manual web contiene once módulos HTML. Las fuentes PDF y DOCX están bajo `documentos/fuentes/`.
- La última tarea registrada en `Tareas_activas_27.md` es MAN-WORD-MIGRATION-002 lote 2D (desarmadores), implementado con QA pendiente. La migración Word continúa abierta.
- El checkpoint previo documenta que M11 ST-907 contiene dos visores PDF embebidos y que M12 JC371/Dashcam espera resolución técnica sobre ubicación de montaje.

## 2. Inventario verificado de fuentes

| Fuente | Formato | SHA Git | Observación |
|---|---|---|---|
| GPS Tracker ST | DOCX | `1db856a44cfb8308bf1c2f7ccf5c939341dafcdf` | Fuente textual principal ST-907 |
| GPS Tracker ST | PDF | `a001354044c4ae7455106a6ca83dfd636952e9ef` | 2 páginas renderizadas |
| Dashcam JC371 v2 | DOCX | `f3af699eb8876715f2050c60f182b7ebf817ce67` | Fuente textual principal Dashcam |
| Dashcam JC371 v2 | PDF | `bb02346bc6031acc13570008828f895fd8aeb853` | 15 páginas renderizadas |
| Manual Borrador | PDF | `2fb4f9e24421a53108803d5e1a4c140c560a8def` | Documento consolidado |
| Manual Borrador partes I–VII | DOCX | inventario en `documentos/fuentes/` | Migración editorial aún abierta |

## 3. Hallazgos verificables

### H-01 — Visores PDF dentro de M11
- Archivo: `modulos/modulo11.html`, sección 11.4.
- Se detectan exactamente dos elementos `iframe.source-document-preview`, ambos cargan `GPS Tracker ST.pdf` (páginas 1 y 2).
- La sección también contiene enlaces directos al PDF.
- Esto contradice el requisito actual del responsable: el contenido y las imágenes deben formar parte del HTML, sin visor ni dependencia del PDF para leer el manual.
- Acción: sustituir ambos visores por imágenes extraídas de las páginas fuente y texto HTML estructurado; retirar los enlaces de apertura del PDF de la interfaz del manual. Mantener el PDF en fuentes como referencia documental, no como contenido incrustado.

### H-02 — Medios originales ST-907 disponibles
- La extracción del DOCX registra cuatro medios: `image1.png`, `image2.jpeg`, `image3.png` y `hdphoto1.wdp`.
- El PDF ST-907 produce dos páginas renderizadas (`001.png`, `002.png`).
- El checkpoint anterior decidió no duplicar medios DOCX y mostrar el PDF; esa decisión debe reemplazarse por la incorporación de imágenes estáticas extraídas de las páginas del PDF y/o medios originales DOCX, tras comparar nitidez, fidelidad y contenido.
- Debe seleccionarse la fuente visual que reproduzca mejor cada página/figura sin insertar una captura redundante de baja resolución.

### H-03 — Manual Dashcam completo no integrado como módulo
- Existen DOCX y PDF de `Dashcam_JC371_Manual_v2`.
- La extracción recuperada contiene texto DOCX de aproximadamente 14 KB, 34 medios asociados al DOCX y 15 imágenes de página del PDF.
- El contenido incluye descripción funcional, LED, componentes, avisos, preparación, diagrama de arneses, instalación, cámaras adicionales, pruebas, operación y registro de SIM/IMEI.
- La tarea previa MAN-MODULE-JC371-DASHCAM-001 quedó en espera por discrepancia entre ubicación inferior central del parabrisas y ubicación superior central detrás del retrovisor. No se debe convertir ninguna de las dos en instrucción definitiva sin validación técnica. Se puede avanzar en el resto del contenido no afectado, dejando la ubicación expresamente condicionada.

### H-04 — La migración Word general sigue incompleta
- MAN-WORD-MIGRATION-002 permanece EN EJECUCIÓN.
- Se han integrado lotes concretos en M1, M2, M3, M4, M5 y M8; no existe evidencia de cierre de la paridad de los siete DOCX.
- El informe de paridad automático contiene candidatos y no autoriza inserción automática. Cada omisión debe verificarse por contexto y módulo.
- La auditoría visual manual M1–M11 también permanece pendiente.

### H-05 — Contenido e imágenes deben conservar contexto
- Las 34 imágenes de Dashcam tienen referencias de contexto de párrafo en `docx_image_context.tsv`; deben insertarse en su posición temática, no como galería aislada.
- Las 15 páginas PDF Dashcam y 2 páginas PDF ST permiten cotejar diagramas, composición y paginación.
- No se debe reemplazar una figura por una captura de página completa si eso vuelve ilegible el contenido; usar recorte de figura fiel cuando corresponda y conservar el orden de lectura.

### H-06 — Restricciones técnicas/editoriales
- No publicar como universal instrucciones dependientes de modelo, arnés, año o variante.
- No incluir comandos internos, configuración de servidor, APN o comandos AT.
- La documentación Dashcam excluye instalación de SOS y relé de apagado remoto para este servicio.
- La ubicación definitiva JC371 sigue pendiente de validación; tampoco se deben convertir referencias contradictorias de la fuente en una secuencia única.
- Las pruebas de operación deben conservar su alcance exacto; no inventar funciones ni especificaciones.

## 4. Riesgos y dependencias
1. El PDF Dashcam y el DOCX tienen 15 páginas renderizadas y 34 medios: el volumen exige lotes de integración y revisión de cada figura.
2. Algunos medios pueden ser capturas duplicadas, versiones de una misma figura o recursos de resolución diferente; deduplicar por SHA-256 y cotejo visual, no por nombre.
3. La exportación actual corresponde al artefacto de extracción disponible; antes de dar por finalizada la fase de inventario se deben cotejar hashes de fuentes con HEAD y volver a ejecutar el workflow si difieren.
4. La migración no puede considerarse terminada hasta que no queden visores PDF en los módulos y cada contenido visual/textual aplicable esté integrado y validado.

## 5. Decisión de auditoría
Auditoría completada sin modificar archivos productivos. Se autoriza iniciar el plan por fases. Primera implementación productiva: M11, sustitución de los dos visores PDF por recursos estáticos extraídos y accesibles. Después, integración modular de Dashcam como M12, sin fijar la ubicación controvertida, y continuación de la matriz Word→HTML de los siete documentos.


## Rectificación de trazabilidad PDF Dashcam (2026-12-06)
- El integrador `scripts/integrar_dashcam_jc371.py` genera M12 a partir del DOCX y agrega un bloque genérico `Consideraciones finales`; no extrae ni procesa el PDF.
- La página 15 del PDF Dashcam contiene un medio incrustado único `p015_img002_xref146.png` (7,885 bytes; SHA-256 `544394cb2c45fbfdb46d2379b43570b352d65b6c41d0b1f277bd7ed0e2bb14aa`). Su contenido aún no ha sido inspeccionado.
- Por tanto, la afirmación previa de que el contenido de página 15 estaba recuperado no está demostrada. El bloque genérico se conserva provisionalmente, pero no se presenta como contenido extraído de PDF hasta cotejar la imagen.
- Se añadió un artefacto selectivo para inspeccionar imágenes PDF únicas de ST/Dashcam. Pendiente validar y migrar el recurso si aporta contenido técnico.


## Rectificación de inventario de imágenes y uso de medios PDF incrustados (2026-12-06)
- El inventario correcto de medios PDF únicos de GPS Tracker ST y Dashcam es 43 (38 Dashcam + 5 ST), no 14.
- Se autoriza integrar medios PDF incrustados independientes cuando aporten contenido que no esté representado en Word; no se deben insertar capturas de página completa ni visores PDF.
- M11 incorpora la fotografía interna del ST-907 (PDF p.1 image1) con hash validado. El diagrama de arnés ya está representado y el formulario lleno no se duplica porque M11 conserva el formulario sin datos manuscritos.
- M12 tiene 38 medios PDF únicos pendientes de comparación contra los medios DOCX; varios contienen diagramas y fotos técnicas que pueden no estar representados.


## Medio PDF independiente ST-907 incorporado (2026-12-06)
- Se incorpora únicamente la imagen incrustada individual del equipo, no una captura de página PDF.
- Recurso fuente: `p001_img001_xref35.jpeg`, 8,924 bytes, SHA-256 `a8101bdd233c87bfbb40dcd78e097a94d3822a21c8c8bc729d40f56fd1af7b61`.
- La imagen del arnés ya está representada en M11; el logotipo es decorativo; la imagen negra de página 2 no aporta contenido; el formulario lleno se considera representado por el formulario de trabajo sin datos manuscritos.
- La inspección visual final se mantiene pendiente.


## Verificación final de la migración ST-907 (2026-12-06)
- Se integró la fotografía interna del dispositivo desde el recurso incrustado PDF p.1 image1 con hash SHA-256 verificado.
- El diagrama de arnés y el formulario de orden de trabajo ya están presentes; el formulario manuscrito del PDF se representa mediante el formulario de trabajo sin datos de ejemplo.
- Se cotejaron las cinco imágenes PDF únicas: imagen interna y arnés migrados; logo, imagen negra y duplicado del formulario se excluyen justificadamente.
- Integrador ST-907 SUCCESS y commit publicado `0472e663a16711a89f550e21023afbfdd470a45d`.
