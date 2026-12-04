# Auditoría MAN-UX-M6-VISUAL-003B — medios Parte III

- Fecha: 2026-12-04.
- Rama: `redesign/manual-ux-2026-11-30`; HEAD auditado: `9eb10b9f6bf8f974edb5fbbec881be047f92a611`.
- Fuente recuperada: artifact Actions `15802034200` (`fuentes-extraidas.zip`) y artifact `15801679217` (`fuentes-texto-trazabilidad.zip`).
- Fuente editorial: `Manual Borrador_parte III.docx`; trazabilidad `docx_image_context.tsv` e inventario `inventario_medios_fuentes.tsv`.
- Archivo web: `modulos/modulo6.html`, SHA `6c9104e99cd06d92386bca2686b8bd5415f2d28c`.

## Estado del destino
- Línea 25: título «6. Desmontaje y desinstalación».
- Línea 41: una imagen informativa, `m2_prevencion_de_corto_circuito_11.png`, alt «Conjunto de herramientas plásticas para desmontar molduras y paneles interiores del vehículo».
- Línea 165: subsección «Preparación y localización».
- Línea 172: advertencia de detener la intervención ante conexiones no identificadas.
- Línea 173: subsección «Retiro, verificación y documentación».
- El segundo `img` (línea 172) es icono decorativo de advertencia, no contenido didáctico.

## Correspondencia visual de medios de Parte III
Se inspeccionaron visualmente los archivos image25–42 y se cotejaron sus párrafos de origen en el mapa DOCX.

| Medio | Contexto del DOCX | Observación visual | Decisión para M6 |
|---|---|---|---|
| image25.jpeg / image28.jpeg | Párrafo 135, advertencia de cables delicados/SRS | Conectores amarillos; duplicados exactos (SHA `75fe5856…`) | Excluir: no es contenido de desmontaje; advertencia SRS ya está fuera del alcance visual de M6 |
| image26.jpeg | Párrafo 144, higiene | Guantes comerciales con marca/etiqueta de producto | Excluir: higiene, no desmontaje; derechos de imagen comercial sin verificar |
| image27.jpeg / image31.jpeg | Párrafo 173, uso de herramientas plásticas | Juego de herramientas de extracción; duplicados exactos (SHA `17d6073e…`) | Candidato semántico, pero ya hay imagen equivalente en M6 línea 41; no duplicar |
| image29.jpeg / image33.jpeg | Párrafo 177, clips y tornillos ocultos | Primer plano de borde/panel interior; duplicados exactos (SHA `0b7073fc…`) | Candidato para ampliar identificación de clips, pero el contexto/modelo del vehículo no está identificado y derechos no acreditados |
| image30.png | Párrafo 188, retirar panel empezando por borde | Secuencia de tres fotografías de desmontaje de tablero | Candidato; modelo no identificado, no se acredita procedencia/licencia y no se confirma que el proceso corresponda al alcance de M6 |
| image32.jpeg / image36.jpeg | Párrafo 190, conexiones eléctricas de paneles | Caja de fusibles/conectores con cableado; duplicados exactos (SHA `41e22572…`) | No incorporar: corresponde a conexiones eléctricas, no a desinstalación genérica; requiere contexto/modelo |
| image33.png | Párrafo 194, almacenar piezas retiradas | Collage de interiores/tableros | No incorporar: alt de extracción señala posible contenido generado por IA; la imagen no documenta de forma clara el almacenamiento |
| image34.png | Párrafo 197, aviso de daños accidentales | Icono de advertencia triangular | No incorporar: iconografía ya existente en M6; redundante |
| image35.jpeg | Párrafo 199, ensamble del arnés GPS | Conductores/arnés con alt de extracción incoherente («guitarra», «persona») | Excluir: fuera del alcance de M6 y la extracción detecta posible imagen generada/alt no fiable |
| image36.png | Párrafo 199, ensamble de arnés | Arnés de cables y conectores | Excluir: instalación/ensamble, no retiro; compatibilidad y procedencia no acreditadas |
| image37.png | Párrafo 206, conexiones principales | Diagrama de cableado con etiquetas de señales | Excluir: diagrama específico de dispositivo/arnés, no trasladar a desinstalación |
| image38.png | Párrafo 216, advertencia de distribución de componentes | Icono de advertencia | Excluir: redundante; misma huella SHA que icono warning repetido entre fuentes |
| image39.png | Párrafo 221, puntos del vehículo para recorrido de arnés | Fotografía interior con ubicaciones de conexiones marcadas | Excluir: intervención de cableado/ubicación, no retiro; requiere modelo y revisión OEM |
| image40.png | Párrafo 233, tendido correcto del arnés | Secuencia de paso de cable por pilar/puerta | Excluir: procedimiento de instalación y ubicación específica; no convertirlo en guía de desinstalación |
| image41.png | Párrafo 243, elección de cables | Cables calibre 16/22 etiquetados | Excluir: instalación eléctrica, no desmontaje |
| image42.png | Párrafo 247, empalmes escalonados | Comparación visual de empalmes/cables | Excluir: empalmes de instalación, no desmontaje |

## Duplicados exactos confirmados
- image25/image28: SHA-256 `75fe5856c4ffa72861753b65730569038089121a6c98df0706806fcc06652ac8`.
- image27/image31: SHA-256 `17d6073eae71798e92dc8b64ca2050ed23ef816bad8b4e7edb0adbbb50dfcaf1`.
- image29/image33.jpeg: SHA-256 `0b7073fcb53fc654dd235567bd3801dd6f0b88eeafdd9e9c59812116ed05b6b7`.
- image32/image36.jpeg: SHA-256 `41e22572c1a51182b0268e39246724b33f65cc831ccba5aa2d0ba87d36a0db3f`.

## Hallazgos, dependencias e impacto
1. **Cobertura de M6:** ya existe una imagen de herramientas plásticas en línea 41. El candidato image27 es duplicado conceptual, no una brecha demostrada.
2. **Clips y desmontaje:** image29 y image30 podrían aportar contexto, pero no se identifican marca/modelo/año ni derechos de uso. Insertarlas ahora podría presentar un procedimiento específico como universal.
3. **Conexiones y cableado:** image32, image35–42 se relacionan con arneses y circuitos de instalación; su uso en M6 podría confundir el proceso de desinstalación y contradecir la advertencia de detenerse ante conexiones no identificadas.
4. **Contenido posiblemente generado:** metadatos de extracción de image25/28, image33.png y image35 incluyen avisos de contenido generado por IA o alt incoherente. No deben tratarse como prueba técnica.
5. **Investigación externa:** en esta sesión no se obtuvo evidencia independiente de autoría/licencia ni documentación OEM asociada a los vehículos representados. La inspección visual y el mapa de párrafos son evidencia de contexto, no autorización de publicación.

## Conclusión
La inspección individual corrige la hipótesis preliminar: no se justifica añadir imágenes de Parte III a M6 por ahora. La imagen de herramientas ya cubre el único candidato claro (image27/31); las imágenes de clips/paneles carecen de identificación y derechos, y el resto pertenece a otros procesos o tiene riesgo técnico/editorial. Se recomienda cerrar la búsqueda de medios de Parte III para M6 como «sin inserción aprobada», manteniendo pendiente solo una eventual autorización documental de image29/image30 si el responsable desea incorporarlas.
