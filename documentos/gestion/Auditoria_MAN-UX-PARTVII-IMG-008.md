# Auditoría visual — MAN-UX-PARTVII-IMG-008

- Fecha: 2026-12-04.
- Repositorio: `infogpstech/Manual`.
- Rama: `redesign/manual-ux-2026-11-30`; HEAD auditado: `f439f24e8cbe2e8df37ce63de3ee30d04b805d60`.
- Fuente: `Manual Borrador_parte VII.docx`, artefactos de extracción del workflow `47254852055` (commit fuente `b92c3dd014d0548dd49a1d6fe65ff496ee0b7ebf`): `fuentes-extraidas` ID `15802034200` y `fuentes-texto-trazabilidad` ID `15801679217`.
- Alcance: inspección visual individual de las 23 imágenes únicas de Parte VII, cotejo con su contexto DOCX y revisión de cobertura en M2, M4 y M8.
- Resultado: **23/23 inspeccionadas; 0 aprobadas para nueva publicación en esta fase; no se modifica HTML ni assets.**

## Archivos y estado actual

| Archivo | Evidencia auditada | Resultado |
|---|---|---|
| `modulos/modulo2.html` | §2.3.3 micrófono; §2.3.4 parlante; §2.3.5 buzzer; §2.3.6 sensores | Ya contiene el contexto técnico y límites de compatibilidad. Ubicaciones del micrófono descritas como ejemplos sujetos al vehículo. No duplicar texto ni asumir pinouts. |
| `modulos/modulo4.html` | §4.5 «Periféricos adicionales» (aprox. líneas 424–465); cinco periféricos en texto | Resumen añadido recientemente; no contiene figuras de Parte VII. Mantener alcance actual sin incorporar medios no aprobados. |
| `modulos/modulo8.html` | §8.1–8.4; diagnóstico inicial y consumo parasitario | El triage evita intervención eléctrica genérica. No incluye procedimiento de sustitución/prueba de fusibles; no trasladar imágenes procedimentales de Parte VII a M8. |

## Inventario visual y decisión

Los SHA-256 se calculan sobre los bytes originales extraídos del DOCX, no sobre conversiones.

| Imagen | Tamaño | SHA-256 | Contexto y decisión |
|---|---:|---|---|
| image1.png | 1258×943 | `38064468050a02dbde60fa07a43b4de08eb0c67a737be510d31f5df708fd6ab7` | Ubicación de micrófono en esquina superior izquierda del parabrisas. Ya descrita en M2 §2.3.3; no duplicar. |
| image2.png | 1329×1030 | `a58ac6867cc06ed0c1d5b7c65c90e7dae5aee616dc80e36e600afc1da102e452` | Ubicación alternativa junto a luz de cabina. Ya descrita en M2; requiere evaluación por vehículo y derechos sin acreditar. |
| image3.png | 612×612 | `8686e3e432836d3320ff03d77097b2701098623462498aa72378a1f4d0bd853f` | Icono de advertencia repetido en múltiples relaciones DOCX. Decorativo y ya cubierto por icono web; no duplicar. |
| image4.jpg | 1540×688 | `57b69559b726c33a34d9a1860c5a965feb990641d65fe615694d0ed297743a52` | Fotografía de parlante con cableado. Producto sin identificación/procedencia/licencia confirmada; retener. |
| image5.png | 978×656 | `c916149b8cc29c3d73f0cf54b19a1a763ccc6020deddfbab60bad5f9e17f3f70` | Asignación de conductores y pines de parlante. Específica de una configuración; no publicar sin diagrama oficial y revisión exacta. |
| image6.png | 699×355 | `da9cf697858d9e49cd3a45451088c6a315c36007ad6b73df742555ab4b4d6489` | Vistas de conectores 1–8 y 9–16. No es una validación OEM ni acredita pines del periférico; retener. |
| image7.png | 1533×883 | `d07bc265fa296cf2e6649fcacbeb8eadced4a32ce49405f13624ba29c1c75578` | Dibujo de ubicación de parlante con líneas de referencia. No demuestra compatibilidad con modelos/vehículos concretos; derechos y origen sin confirmar. |
| image8.png | 597×597 | `24e504fdafbb5991c705139ad919e891d1fd690ddb67fb23f1e3e0a0c07e2d39` | Fotografía de buzzer sin modelo o especificación identificable; retener hasta confirmar procedencia y pertinencia. |
| image9.jpeg | 380×240 | `7b484179dd90e81bb5a76859cc7a7ca75b69e883cced7f604a6117cbbe5a266f` | Sensor de temperatura genérico; no acredita compatibilidad ni modelo; retener. |
| image10.jpeg | 200×165 | `4ef6d6c7868566985af80eb46393b30154f267b82abd9cc2194f0b80a1d43b6b` | Sensor de nivel de combustible ESCORT TD-500. No generalizar a otros sensores; derechos y compatibilidad sin acreditar. |
| image11.jpeg | 860×860 | `52777b7c5892f2b0cd9d4e677048ba0b315bcc2b09226dd375c3f900fc827631` | Fotografía de otro sensor de combustible, sin contexto de compatibilidad suficiente; retener. |
| image12.jpg | 880×1196 | `200822ffcaddd48d079c30b616ae5c4b64042fa6fbbef3de20b02c2e72afa356` | Lámina de pruebas manuales; alt del DOCX indica posible generación IA. No usar como prueba técnica ni duplicar procedimientos. |
| image13.png | 457×1024 | `eda1fea645c67f0a53a690042e1952d26105b037b5db5176c8109c8d870a72c2` | Fotografía de mano/probador sobre conductor; alt indica posible generación IA. No usar como instrucción de medición. |
| image14.png | 1540×654 | `ec435f15b443187d5e20880f44de0ce14bc6e42e08473265510891bbbe9d20d8` | Etiqueta de GV58LAU con identificador visible; M2 ya usa etiqueta con dato único difuminado. No redistribuir el original. |
| image15.jpg | 688×1540 | `c52f51c7b7ca4a74bcded6815ee69206c3d3810822940287c45ede965932073e` | Fotografía de unidad GPS envuelta/protegida. No acredita modelo, materiales ni procedimiento aprobado; retener. |
| image16.jpeg | 1280×572 | `e628a7027bfc63f89677995e06b03902d8e0bc7e17554a896e4a9b33c5d75a3d` | Fotografía de zona de conexiones bajo tablero; contexto de ocultamiento. No incorporar como ubicación universal ni guía de ocultamiento. |
| image17.png | 1080×626 | `6717e34677c2f112c8a136ca34c0dd33a53510a54594247075d2f702d76f1ae2` | Fotografía de ubicación interior de GPS; contexto de localización/desinstalación. No trasladar a periféricos ni presentar como ubicación general. |
| image18.png | 597×408 | `0fa6e77abb2e4de2af0e1ae5577e978a7485e3ec9179c1afcefe59446f822c0c` | Ilustración de diagnóstico con aviso de posible contenido IA. Excluir como evidencia técnica. |
| image19.png | 687×1024 | `d62712434d80f4268e9d37ee6c95e78020a4460af3bbcc1e099e5d30fdaa58ab` | Ilustración de revisión con aviso de posible contenido IA. Excluir como evidencia técnica. |
| image20.png | 1103×870 | `fa89db7db4952ec81b75eb6fa079edd9f8f2a90f259035f34d9700b5ea80381a` | Infografía de prueba y sustitución de fusible. No corresponde al triage seguro actual de M8; requiere revisión técnica y fuente OEM. |
| image21.jpeg | 681×402 | `a9bc9b9f4dffb2c073579ffaee4041c7c643a0930a75a1ecf507b141a37037bf` | Fotografía de fusible dañado/normal con anotaciones. No valida por sí sola criterios de diagnóstico ni derechos; retener. |
| image22.jpeg | 1540×800 | `f3d93e9e1c3822da0b8cff6bb5808399bad33d0433d23e833bfacb71d9b1ae10` | Tabla de colores/amperajes de fusibles; puede variar por fabricante y tipo. No publicar como universal. |
| image23.png | 860×379 | `bfa6c280c70eac327ddfc55302db17803ae60f808a7c49d8fe316223b45e9ef9` | Mosaico de tipos de fusibles. Recurso genérico sin derechos confirmados; no añadir sin revisión editorial. |

## Hallazgos y riesgos

1. **No hay una omisión visual inequívoca que justifique incorporar cualquiera de las 23 imágenes al estado actual del manual.** M2 ya describe micrófono, parlante, buzzer y sensores; M4 §4.5 ya recoge el alcance operativo de cinco periféricos.
2. Las imágenes 5–6 incluyen conexiones/pines; no se aceptan como documentación OEM de la variante exacta. Las asignaciones no deben extrapolarse.
3. La imagen 14 contiene un identificador visible. M2 conserva una versión con dato único difuminado; no sustituirla por el original.
4. Las imágenes 12, 13, 18 y 19 contienen aviso de posible generación IA en el texto alternativo extraído; no se consideran evidencia técnica.
5. Las imágenes 20–23 describen fusibles. M8 §8.1.2 deliberadamente limita el triage y prohíbe modificar fusibles durante esa primera revisión. No añadir un procedimiento de prueba o sustitución por inferencia.
6. No se dispone de acreditación de autoría/licencia de los medios. La extracción del DOCX demuestra su presencia en el archivo fuente, no el derecho de redistribución.
7. No se modifican módulos, assets, instrucciones eléctricas ni el alcance del servicio de micrófono.

## Decisión

- Mantener M2 §2.3.3–2.3.6 y M4 §4.5 como cobertura textual actual.
- No insertar las imágenes de Parte VII en M2/M4/M8 en esta fase.
- Mantener pendiente cualquier publicación visual hasta disponer de procedencia/derechos, contexto técnico y aprobación de compatibilidad.
- La auditoría de imágenes de Parte VII queda completada en el alcance de inspección individual; no equivale al cierre de la auditoría global de las siete partes.
