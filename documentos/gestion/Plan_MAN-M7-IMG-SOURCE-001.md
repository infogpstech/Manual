# Plan MAN-M7-IMG-SOURCE-001 — migración de figuras fuente Parte V

## Alcance

Completar en M7 la presentación visual de los procedimientos de Parte V, manteniendo todas las instrucciones e imágenes de las fuentes Word/PDF. No retirar material fuente; las advertencias técnicas se agregan como contexto.

## Secuencia de trabajo

1. Recuperar cada figura desde el DOCX Parte V y conservar una copia binaria original.
2. Verificar visualmente el contenido, orientación, legibilidad, dimensiones y correspondencia con el párrafo fuente.
3. Comprobar si el archivo equivalente ya existe en assets/images. Si existe, verificar que sea la misma figura; no inferir equivalencia por nombre.
4. Incorporar las figuras faltantes sin marcas de agua recortadas ni alteraciones que cambien su significado. Mantener la procedencia y el contexto de las figuras con marcas de agua.
5. Integrar en M7 en el apartado correspondiente: Push Start; fusible/relé de bomba; comportamiento de alimentación; relé/fusible de ignición; BCM; bloqueo de arranque; Kill Switch; señal de ahogador/CDI; bomba EFI en motocicletas.
6. Añadir texto alternativo y pies que identifiquen la función y, cuando proceda, marca/modelo/año/variante. No convertir ejemplos específicos en instrucciones universales.
7. Verificar que cada imagen exista, esté referenciada y aparezca junto al procedimiento correcto. Revisar anclas, etiquetas HTML, móvil y escritorio.
8. Actualizar auditoría, registro de tareas, Beta, changelog y checkpoint.

## Restricciones

- No modificar la rama main.
- No eliminar instrucciones ni imágenes presentes en los DOCX/PDF fuente.
- No sustituir fotografías o diagramas originales por recreaciones.
- No inventar asignaciones de cables, colores, terminales o valores.
- No declarar validación OEM, prueba física o Beta visual sin ejecutarlas.

## Estado

EN CURSO. La restitución de las figuras 3–5 de relé de Parte III ya se completó en commit df51741ed3e58fa823e98a2fdeb65ea97b28ed9c. Las figuras restantes de Parte V están inventariadas; migración e integración pendientes.


## Avance parcial de implementación (2026-12-06)

- Commit productivo M7: 916892c62770479f918baf87bd16e2e9b753b0fc.
- Integradas tres imágenes existentes y verificadas visualmente: botón Start/Stop, mando Kill Switch y diagrama de relé para pulso negativo en motocicleta.
- Cada imagen incluye texto alternativo y pie de contexto; no se ha afirmado que los ejemplos sean universales.
- Verificación estática: 17 referencias únicas, 0 assets faltantes, div 35/35, p 65/65, figure 6/6.
- La tarea permanece ABIERTA por las figuras fuente no integradas de bomba, ignición, BCM, bloqueo de arranque y CDI/ahogador.


## Norma de conservación y corrección Ford Territory (2026-12-06)

- La migración debe conservar cada figura original, salvo duplicación u obsolescencia comprobada y documentada. La duda o falta de validación no autoriza a omitirla.
- El contenido público de M7 no debe mencionar archivos Word/PDF ni identificadores de figuras o párrafos. Mantener esa trazabilidad solo en auditoría, tareas, plan y checkpoint.
- image17.png está identificada visualmente como fotografía física de la fusilera Ford Territory 2025. Pendiente incorporar el binario original en assets/images y ubicarlo junto a las referencias RY02/F29.
- No usar una ruta de imagen hasta confirmar que el asset existe en el repositorio. No sustituir por recreación.
- M7 limpiado de referencias editoriales internas en commit e9edc15d97308e242cffb33de306f075a2f076f7. Norma añadida en commit 175728d231be61fa900d491cf4e79ac91baf8a20.


## Ford Territory — corrección parcial de imágenes (2026-12-06)

1. [x] Inspeccionar la imagen publicada RY02 y localizar el bloque negro del margen.
2. [x] Ajustar el recorte visual de la tabla RY02 sin sobrescribir ni eliminar el archivo original (commit 81bd001f78ca0f5f385e222f65ade622dadff149).
3. [x] Inspeccionar la fotografía original de la fusilera física: imagen legible, 755 × 947 px, sin bloque negro.
4. [ ] Incorporar el archivo binario original de la fotografía física en assets/images.
5. [ ] Añadir la figura de fusilera física junto a las tablas RY02/F29, con texto alternativo y pie descriptivo.
6. [ ] Verificar en navegador móvil y escritorio que no existan zonas negras, deformación ni pérdida de legibilidad.

La imagen física no se marca como integrada hasta que el binario exista en la rama y la ruta esté verificada.


## Avance de migración textual (2026-12-06)

- [x] Restituir la comparación entre relé y fusible y ampliar las consideraciones de la bobina de ignición, con medición de terminales 85/86 y comprobación de alimentación positiva constante.
- [x] Restituir las variantes Push Start: señal única, señal doble y señal positiva; incluir el caso ZNA Rich 6/Rich 7 como ejemplo específico.
- [x] Añadir los ejemplos de identificación de salida GPS: cable azul GV310LAU y verde GV58LAU, condicionados al diagrama del modelo exacto.
- [x] Eliminar una nota editorial interna incompleta del HTML.
- [ ] Migrar las imágenes originales que acompañan esos procedimientos. Las imágenes existentes de botón y relé son referencias complementarias, no sustituyen todas las figuras originales.
- [ ] Mantener image5/image6 con marcas de agua dentro del inventario de migración; no excluirlas por esa condición. Revisar atribución/licencia y publicarlas sin alterar si corresponde.
- [ ] Incorporar la fotografía física Ford Territory y las figuras restantes de bomba, ignición, BCM, START y motocicletas.


## Migración textual BCM y bloqueo de arranque
- [x] Diferenciar señal de ignición controlada por BCM de la alimentación positiva del módulo.
- [x] Restituir configuraciones descritas para START y alimentación positiva del switch, con advertencias de aplicación exclusiva al diagrama exacto.
- [ ] Migrar las figuras originales asociadas a BCM y bloqueo de arranque; no sustituirlas por esquemas genéricos.

- Recorte RY02 ajustado en commit a2cd12dbb0779a6e2259970d4d791fcf08766284; la vista previa estática muestra la tabla sin el bloque negro. Falta comprobar el resultado en navegador real y tamaños móviles.


## Migración textual motocicletas
- [x] Ampliar identificación de entrada/salida del Kill Switch y seguimiento de salida hacia CDI/ECU.
- [x] Incorporar comprobación de calibre y recorrido y condiciones para detener pruebas inseguras.
- [x] Ampliar señal de ahogador/CDI y función del relé de interfaz.
- [x] Reforzar acceso en motocicletas de alta cilindrada y prioridad del fusible/relé de ignición.
- [ ] Integrar las fotografías y diagramas originales faltantes de Kill Switch, CDI/ahogador y recorrido del arnés.


## Continuidad — ejemplos BCM e ignición (2026-12-06)
- [x] Registrar en el módulo los ejemplos Toyota Tacoma y Buick Envision (BCM) y Ford Territory híbrido (terminal negativo de bobina del relé de ignición), sin convertirlos en procedimientos universales.
- [ ] Recuperar e integrar las figuras originales correspondientes; cotejar por contenido, dimensiones y contexto, no solo por nombre.
- [ ] Continuar con las figuras pendientes de bomba, ignición, Push Start, fusilera Ford Territory, START y motocicletas.
- [ ] Auditar la disposición visual conforme a MAN-M7-IMG-LAYOUT-002 y comprobar móvil/escritorio sin scroll horizontal.


## MAN-M7-IMG-LAYOUT-002 — corrección RY02 (2026-12-06)
- [x] Auditar el recorte aplicado a la tabla RY02.
- [x] Respaldar el HTML previo (blob `e93a153508d801d67eafd0d5a0418a404bf59aef`).
- [x] Retirar ampliación 132%, desplazamiento negativo y contenedor con recorte; presentar la tabla completa y conservar su proporción.
- [ ] Comparar visualmente con la fuente en escritorio y móvil; confirmar tamaño relativo, alineación y ubicación.
- [ ] Integrar la fotografía física original image17 cuando se disponga del binario verificable.
- [ ] Continuar con las demás figuras fuente de M7 y revisar que cada una permanezca independiente y en el orden original.


## Ford Territory — integración de image17 (2026-12-06)
- [x] Confirmar procedencia y contexto de image17: Parte V, párrafo 151, después del texto de interpretación de la caja y antes de «II. Relay vs Fusible».
- [x] Auditar el integrador: solo procesaba image15/image16/image31 y la inserción HTML dependía de que image15 no existiera.
- [x] Ampliar el integrador para validar/publicar image17 e insertarla de forma independiente e idempotente después de F29.
- [x] Preparar la figura en HTML con alt y pie contextual.
- [ ] Confirmar ejecución del workflow, asset publicado y referencia en rama.
- [ ] Continuar con las figuras restantes de Parte V; esta integración no cierra la migración de imágenes de la parte.


## Ford Territory — corrección del paso de publicación (2026-12-06)
- [x] Identificar que el workflow no añadía el nuevo WebP al commit, aunque el integrador lo generaba.
- [x] Añadir `assets/images/ford-territory-2025-fusilera-fisica.webp` al `git add` explícito del paso M7.
- [ ] Confirmar en la siguiente ejecución que el archivo aparece en el árbol Git y que la ruta HTML se resuelve.


## Parte V — extracción selectiva de medios restantes
- [x] Añadir un paso de workflow que copie los medios originales de Parte V a un artefacto selectivo independiente.
- [x] Publicar el artefacto con retención de cinco días, sin alterar los binarios originales.
- [ ] Descargar e inspeccionar los recursos de Parte V pendientes y cotejarlos con el inventario de contexto.
- [ ] Integrar únicamente tras identificar su función y ubicación en el módulo.


## Parte V — lote integral de figuras (2026-12-06)
- [x] Mapear los 31 medios de Parte V por párrafo, contexto, tamaño y SHA-256.
- [x] Identificar las figuras ya migradas: image14, image15, image16, image17 e image31.
- [x] Preparar 26 recursos originales restantes (image1–13, image18–30), con verificación de hash y copia binaria sin conversión ni recorte.
- [x] Insertar figuras en los apartados Push Start, bomba, ignición, Ford Territory híbrido, BCM, bloqueo de arranque y motocicletas.
- [x] Preservar repeticiones de image4, image13 e image24 en sus posiciones de origen; conservar el composite image13 además de los iconos individuales existentes.
- [x] Mantener QR originales y asociar enlaces decodificados a sus videos.
- [ ] Confirmar que los 26 assets se publicaron en Git y que cada referencia HTML resuelve.
- [ ] Revisar integridad de contenido textual Parte V frente al DOCX/PDF (la auditoría editorial global sigue pospuesta hasta cerrar todas las fuentes).


## Cierre de medios originales Parte V — 2026-12-06
- [x] Integrar y publicar los 31 medios originales de Parte V en sus contextos M7; 26 nuevos binarios copiados sin transformación y cinco recursos previamente migrados.
- [x] Verificar SHA-256 de los 26 medios copiados y los cinco medios ya existentes según auditorías previas.
- [x] Confirmar 31/31 nombres requeridos presentes en HTML, 0 referencias faltantes; 48 referencias/44 nombres únicos.
- [x] Conservar las apariciones repetidas image4, image13 e image24, además de los cuatro QR y sus destinos decodificados.
- [x] Añadir el texto contextual del caso Ford Territory híbrido y la figura de bobina IG1.
- [ ] Paridad textual completa Parte V frente a DOCX y PDF; se verificará dentro de la matriz global antes de modo auditor/editor.
- [ ] Auditoría visual comparativa manual móvil/escritorio, pospuesta hasta completar las 14 fuentes.
