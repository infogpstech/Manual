# Plan UX101 — auditoría editorial y mockup por módulo

**Fecha:** 2026-12-02  
**ID:** MAN-UX-EDITORIAL-001  
**Rama:** redesign/manual-ux-2026-11-30

## Objetivo
Elevar la presentación editorial del manual mediante auditoría sistemática de redundancias, títulos, relación texto-imagen, formularios e infografías, con un mockup verificable por módulo en escritorio y móvil.

## Requisitos de aceptación
- Registrar cada hallazgo con módulo, sección, ID HTML, elemento y evidencia.
- Detectar títulos duplicados, títulos repetidos en el cuerpo, dobles encabezados, redundancia textual y recursos iguales o visualmente equivalentes.
- Los títulos serán concisos y específicos; eliminar encabezados genéricos y títulos que solo anuncien «referencias visuales».
- Cada imagen estará junto al paso que explica. No se mantendrán galerías separadas si los recursos corresponden a pasos individuales.
- Los formularios tendrán una excepción de tamaño respecto a la altura normalizada de 260px; deben ser legibles y responsive, sin distorsión ni overflow.
- Las infografías conservarán tamaño y resolución suficientes para leer su contenido.
- Los atributos alt describirán el contenido real, sin frases genéricas como «imagen para referencia visual».
- Un mockup por módulo debe comprobar jerarquía, alineación, espacios, tamaño y secuencia visual en desktop/móvil.
- No retirar ni reemplazar imágenes sin inspección visual y verificación de referencias.

## Fase A — inventario y auditoría
1. M3 piloto: títulos, texto, imágenes, formularios, IDs, alt y CSS aplicable.
2. Extender el inventario a M1–M10.
3. Marcar duplicados exactos por hash y candidatos visuales por contenido/función.
4. Registrar cada hallazgo en Auditoría.md.

## Fase B — diseño visual
1. Crear mapa de contenido por módulo/sección.
2. Diseñar mockup editorial para cada módulo, con variantes desktop y móvil.
3. Revisar ubicación contextual de cada imagen y tamaño de formularios/infografías.
4. Obtener una decisión verificable antes de retirar cualquier duplicado visual.

## Fase C — implementación por módulo
1. Crear respaldo exacto de cada HTML/CSS/asset a modificar.
2. Reubicar imágenes junto al paso correspondiente y simplificar títulos.
3. Aplicar excepción CSS específica para formularios, manteniendo proporción y responsive.
4. Corregir alt text descriptivo.
5. Ejecutar pruebas de estructura HTML, IDs, rutas, CSS y comparación inversa.

## Fase D — revisión y continuidad
- Code Review sin bloqueantes.
- Mockup desktop/móvil por módulo.
- QA navegador real cuando esté disponible; distinguirlo del mockup estático.
- Registrar resultados, checkpoint y commit por etapa.
- Continuar M1–M10 en orden de prioridad y dependencias.

## Auditoría piloto M3
- Tres recursos de orden/formulario en 3.1.2–3.1.3 necesitan comparación visual.
- En 3.1.6 existen encabezados «Referencias visuales para el procedimiento de encendido» y «Referencias visuales adicionales», con dos galerías que deben integrarse junto a los pasos.
- .img-container img fija 260px de altura; .img-formato-orden-trabajo limita ancho pero no elimina el límite de altura.
- No se modifica el HTML hasta poder inspeccionar los binarios y confirmar ubicaciones y duplicidades.



## Avance de implementación — 2026-12-02
### M3 §3.1.2 y §3.1.6
- Se implementó la asociación contextual de imágenes en el procedimiento de inspección y encendido; se retiraron los encabezados genéricos de galería.
- Se aplicaron excepciones CSS semánticas a los formularios de orden y a la infografía de recepción, con proporción natural y ajuste móvil.
- Se creó el mockup responsive `documentos/gestion/mockups/mockup_editorial_m3.html`.
- QA estática: div balanceados (60/60), IDs duplicados 0, alt ausentes 0, seis imágenes de preparación/encendido conservadas y referencias de formularios presentes. La rama se verificó en HEAD; `main` no recibió cambios.
- Revisión estática: no se identifican bloqueantes en los cambios delimitados. La revisión no sustituye un parser HTML5 ni la comprobación visual en navegador.
- Sin inspección de los binarios, se conservan todos los formularios y no se decide sobre brillo o duplicidad visual.

### Siguiente iteración
1. Completar mapa imagen→paso y auditoría de redundancias de M3 §3.1.2–§3.1.6.
2. Continuar con M1–M10 por módulo, registrando cada hallazgo con sección/ID y mockup desktop/móvil.
3. Verificar en navegador real la legibilidad de formularios e infografías cuando el entorno de prueba esté disponible; no marcar QA visual como PASS antes de ello.



## Actualización — M8 y revisión final de mockups (2026-12-02)
- M4/M5/M7: cobertura estática de imágenes completa (15/15, 27/27 y 11/11), sin faltantes/extras/duplicados ni alt ausentes; todas las rutas existen en el árbol Git.
- M8: el supuesto rótulo 8.3 duplicado no existe en el HTML actual; corregir el hallazgo como falso positivo/desactualizado. Mockup ampliado para representar 8.1–8.3.
- Próxima fase: revisar M1–M10 contra su contenido fuente y comprobar títulos, orden, jerarquía, enlaces/recursos, responsive declarado y accesibilidad estática. QA de navegador real queda separado y requiere entorno autorizado.



## Actualización — cobertura M2 (2026-12-02)
- M2: mockup previo cubría 5/15 imágenes informativas; ampliado a 15/15 con agrupación por modelos, etiquetas, conectores/funciones y botón de pánico.
- Pruebas estáticas: rutas/alt completos, IDs y títulos únicos, layout móvil declarado. Sin cambios de producción ni contenido técnico.



## Actualización — M1 (2026-12-02)
- M1: corregida la redundancia del H3 de Presaberes y la tilde de «vía SMS», con dos sustituciones exactas.
- Mockup ampliado para representar propósito y secciones 1.1–1.3.
- Pendiente validación técnica de «triangulación» y «Use siempre Add-a-Fuse»; no se modifican por falta de evidencia aprobada.



## Actualización — M5 revisión estática (2026-12-02)
- Mockup M5 reorganizado y verificado: 27/27 imágenes informativas, alt completos, IDs únicos, rutas presentes y responsive declarado.
- Las etiquetas «Uso correcto» y «Precauciones» son patrones repetidos intencionales por herramienta. Code Review estático PASS; QA navegador pendiente.



## Actualización — verificación M6/M7 (2026-12-02)
- M6: 1/1 imagen informativa cubierta por el mockup.
- M7: 11/11 imágenes informativas cubiertas.
- Ambos mockups: rutas válidas, alt completos, IDs/títulos únicos y responsive declarado. Code Review estático PASS; QA navegador pendiente y procedimientos P0 de M7 sin cambios.


## Verificación estática consolidada M1–M10 (2026-12-02)
- Cobertura visual: 99/99 imágenes informativas representadas una vez en mockups M2–M7; M1 y M8–M10 sin imágenes informativas.
- IDs duplicados 0, alt ausentes 0, rutas cotejadas para módulos con imágenes, responsive móvil declarado en los diez mockups.
- No es QA de navegador. Viewports y validaciones reales continúan pendientes de entorno autorizado.


## Actualización — fidelidad editorial de mockups M3/M9/M10 (2026-12-02)
- M3: mockup incluye 3.1.10 y el párrafo fuente de inicio de instalación.
- M9: mockup refleja las cinco categorías y criterios del módulo; incorpora caso 1 sin inventar contenido técnico. El desarrollo del caso sigue pendiente en la fuente.
- M10: mockup cubre los 18 términos del glosario y las cuatro filas de control documental; se alinea el texto de fabricantes con la fuente.
- Validación estática PASS en balance de etiquetas, IDs, alt, rutas y responsive. Code Review sin bloqueantes. No se modifica código productivo ni contenido OEM.
- QA de navegador/teclado/lector de pantalla y cotejo binario pendiente.


## Fase C2 — cobertura de mockups M2/M4 (2026-12-02)
- Ampliar el mockup M2 con 2.3.2 Antena GPS externa y 2.3.3 Servicio de micrófono a partir del contenido fuente.
- Ampliar mockup M4 con distribución/tendido/protección, ubicación/fijación, referencia al protocolo GV300 sin pinouts, evidencia fotográfica y 4.4.1–4.4.5.
- Respaldar archivos antes de editar, comparar inversamente y ejecutar pruebas estáticas/Code Review. No modificar instrucciones técnicas, pines, tensiones, señales ni cableado.
- QA navegador/teclado/lector de pantalla sigue pendiente por política del entorno.


## Actualización — cotejo visual de medios (2026-12-02)
- M3 formularios image4/image5: distintos, conservar ambos.
- M7 iconos PNG de cierre/apertura y secuencia WebP: funciones distintas, conservar todos.
- Imagen Trim Tools compartida entre M5/M6: reutilización intencional con alt coherente.
- No se eliminan activos sin evidencia visual/binaria.


## C2 — cobertura estructural M2/M4 completada (2026-12-02)
- M2 mockup: 2.3.2 antena externa y 2.3.3 micrófono añadidos; jerarquía alineada con 2.3 Instalación de periféricos.
- M4 mockup: distribución/tendido/protección, ubicación/fijación, referencia GV300 sin pinouts, evidencia fotográfica y cinco bloques 4.4.1–4.4.5.
- QA estática PASS: M2/M4 15/15 imágenes; alt, rutas, IDs, etiquetas y responsive sin defectos detectados. No se modifican módulos fuente ni procedimientos técnicos.
- QA navegador, teclado y lector de pantalla continúa pendiente por entorno autorizado.


## Actualización — validación post-implementación M2/M4 (2026-12-02)
- M2: 15/15 medios, jerarquía 2.3.1–2.3.3 presente.
- M4: 15/15 medios, checklist 4.4.1–4.4.5 presente.
- Ambos: sin faltantes/extras/duplicadas/alt ausentes/IDs o títulos duplicados; responsive declarado. QA navegador pendiente.


## Resolución M8 y cierre MAN-UX-RECEPTION-012 (2026-12-02)
- M8 8.3: revisión de líneas 136–138 confirma que el texto aparece solo en el botón acordeón y no se repite dentro del panel; hallazgo anterior clasificado como falso positivo. Sin cambio de código.
- MAN-UX-RECEPTION-012: M3 incluye año/VIN, detener/reportar discrepancias y posición neutral/P según transmisión. Code Review independiente PASS; Pages run 46899989411 build/deploy SUCCESS.
- QA navegador/teclado continúa pendiente; no declarar UX101 cerrada.


## Revisión estática independiente C2 — 2026-12-02
- Se recuperaron los mockups M2 y M4 desde la rama y se verificó su árbol Git completo.
- M2: 15 imágenes; 15 rutas resueltas en `assets/images/`; 15 alt no vacíos; 0 IDs duplicados; balance 0 en section/div/article/figure/p/ul/ol/li/main/body/html; media query móvil presente; apartados 2.3.2 y 2.3.3 presentes.
- M4: 17 imágenes; 17 rutas resueltas; 17 alt no vacíos; 0 IDs duplicados; balance 0 en section/div/article/figure/p/ul/ol/li/main/body/html; media query móvil presente; secciones de tendido, ubicación/fijación, protocolo GV300, evidencia y 4.4.1–4.4.5 presentes.
- Code Review estático: no se detectan defectos de estructura en las comprobaciones realizadas ni cambios a pinouts/procedimientos productivos. La revisión es estática basada en conteos y referencias, no sustituye parser HTML5 ni navegador.
- **Resultado:** C2 aprobado estáticamente. QA visual real, teclado y lector de pantalla continúan pendientes; UX101 no se declara cerrada.
