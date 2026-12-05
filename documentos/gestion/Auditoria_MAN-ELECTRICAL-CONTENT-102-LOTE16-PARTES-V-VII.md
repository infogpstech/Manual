# Auditoría MAN-ELECTRICAL-CONTENT-102 — Lote 16: cotejo final de Partes V–VII

- Fecha: 2026-12-05.
- Rama: `redesign/manual-ux-2026-11-30`.
- Fuente primaria: artefacto `fuentes-texto-trazabilidad`, workflow run `47132772301`, artifact ID `15739955147`; extracciones `Manual Borrador_parte V.docx.txt`, `Manual Borrador_parte VI.docx.txt`, `Manual Borrador_parte VII.docx.txt`, PDF consolidado y `word_html_parity.tsv`.
- Alcance: cotejo de cierre de secciones V–VII contra módulos M2–M9 y auditorías previas. No reabrir bloques ya cerrados sin nueva evidencia.

## Reconciliación de lotes previos (sin duplicar)

| Fuente | Auditoría/lote existente | Decisión |
|---|---|---|
| Parte V, §6.5.1–6.5.5, métodos de apagado | Lote 4; Auditoria_MAN-WORD-MIGRATION-002-PARTES-V-VI | No repetir ni migrar pinouts, cortes o procedimientos por modelo sin diagrama OEM, variante y validación técnica |
| Parte V, ubicaciones de circuitos, BCM, relés y fusileras | Lote 6 y auditoría de medios Parte V | Mantener exclusiones de figuras/pinouts sin procedencia o compatibilidad acreditada |
| Parte VI, apertura de seguros y referencias de ubicación | Lote 8, M2/M7 | Cobertura general existente; ubicaciones solo orientativas y sin convertirlas en puntos universales |
| Parte VI, cable de alimentación y señal IGN | Lote 9, M7 | Cobertura existente; conservar independencia de la entrada IGN respecto del circuito interrumpido por el bloqueo |
| Parte VI §6.5.6–6.10 | Auditoría MAN-UX-PERIPHERALS-PARTVII-001 | Vehículos no aptos cubiertos en M9; terminales y alimentación en M4/M5; apertura en M7; periféricos en M4 §4.5. No trasladar pinouts universales |
| Parte VII §7.1–7.2 | Auditoría de periféricos Parte VII | Criterios generales distribuidos en M3–M5, M6, M8 y M9; periféricos en M4 §4.5 |
| Parte VII §8.4 y 2.5.6–2.5.8 | Lote 2 y M8 §8.4 | Diagnóstico de batería, consumo parasitario y sistema de carga ya cubiertos |
| Parte VII §§8.5–8.9 | M4 §§4.1–4.4 | Ubicación/aseguramiento, protección de arnés, reinstalación, inspección, limpieza, pruebas y aceptación ya cubiertos |
| Parte VII, desinstalación y reactivación | M6 §§6.6–6.7 | Cobertura existente; no duplicar |
| Parte VII, fallas y reclamos | M8 §§8.1–8.4 | Diagnóstico y corrección cubiertos; mantener restricciones vigentes |

## Hallazgo nuevo — puesta en marcha e indicadores del GPS

- Parte VII §8.2 describe estados de luces verde, roja y azul, pero no identifica de forma suficiente todos los modelos, revisiones de hardware, firmware ni diferencias de servicio que permitan convertir esa secuencia en una regla universal.
- M4 §4.4.2 verificaba unidad, arnés, cableado, relés, interferencias y protección, pero no explicitaba la comprobación de indicadores de estado conforme a la documentación del modelo.
- Se incorpora un criterio general en M4 §4.4.2: verificar los indicadores según documentación del modelo y configuración del servicio, sin asumir una secuencia universal.
- No se migran colores, tiempos ni secuencias exactas de LED ni la instrucción de retrasar el encendido del vehículo: requieren confirmación documental por modelo/servicio.

## Hallazgo pendiente de confirmación operativa — evidencia fotográfica

- Parte VII §8.3 distingue listas de fotografías para Tracklink y ControlCar e incluye identificadores del equipo, formularios y zonas de instalación.
- M3 registra información del equipo y condición del vehículo; M4 §4.4.6 solicita evidencias y coordinación con monitoreo, y el bloque de evidencia fotográfica enumera toma de energía, corte de motor y tierra.
- No se generaliza ni se añade por ahora una lista única de fotografías: los requisitos varían por servicio y algunos elementos incluyen identificadores y ubicación del equipo. Se requiere cotejar los formularios/proceso operativo vigentes antes de convertir la lista de fuente en obligación común.
- La revisión de 23 imágenes de Parte VII permanece vigente: no se incorporan imágenes sin procedencia/licencia, contexto técnico o compatibilidad acreditada.

## Exclusiones conservadas

- No migrar procedimientos de corte, asignaciones de pines, colores o diagramas de relé como reglas universales.
- No trasladar procedimientos que recomiendan desconectar la batería por 24–48 horas; prevalece la norma vigente del manual de no desconectar la batería.
- No publicar pasos de ubicación encubierta, imágenes de ubicación o identificadores sensibles sin la revisión y el alcance correspondientes.
- No usar figuras de posible generación IA ni diagramas cuya autoría, licencia o correspondencia OEM no esté demostrada.

## Cambio implementado

- Archivo: `modulos/modulo4.html`.
- Respaldo exacto previo: `68902a5c7edb7bd25040e3f3c33f44959a7a7fac`.
- Inserción: un único elemento de lista en M4 §4.4.2 sobre comprobación de indicadores según modelo/servicio.
- No se eliminó ni sustituyó contenido existente; no se alteraron estilos ni recursos.
- Revisión estática: inserción dentro de la lista existente de dispositivo/componentes; redacción limita la comprobación a documentación específica y evita universalizar patrones LED.

## Estado del lote

- Cotejo de Partes V–VII completado en el alcance documental de este lote.
- Cambio puntual implementado; revisión estática del diff favorable.
- Requisitos fotográficos por servicio quedan como consulta operativa separada; no bloquean este cambio.
- No se repiten suites completas para una inserción textual aislada. Validación HTML local/automatizada selectiva pendiente si el entorno local está disponible; QA global, Beta y lector de pantalla no se declaran ejecutados.


## Adenda — requisitos fotográficos de Parte VII §8.3 (2026-12-05)

### Confirmación en fuente primaria
Se recuperó y examinó el texto extraído de `Manual Borrador_parte VII.docx.txt` del artefacto de trazabilidad del run `47132772301` (artifact `15739955147`). La sección 8.3 define listas diferenciadas:

- **Tracklink:** chasis, ambos lados del GPS para identificación IMEI/SIM, botón de pánico y formulario Tracklink completado.
- **ControlCar:** chasis, vista general del vehículo, odómetro, datos de la orden, formulario ControlCar, ambos lados del GPS para IMEI/SIM, conexiones eléctricas y registro de la ubicación de instalación.

### Decisión editorial y de seguridad
- Se incorpora en M4 §4.4.7 una lista resumida y diferenciada por servicio, vinculada al formulario vigente; no se recrea ni inventa el formulario ControlCar, que no está disponible como recurso verificable en el repositorio.
- La fuente menciona fotografías de ubicación del dispositivo y del botón de pánico. El repositorio del manual es **público**; por ello no se publican instrucciones, imágenes de ejemplo ni ubicaciones precisas. Se exige conservar esas evidencias únicamente en el sistema interno aprobado con acceso restringido.
- Se añaden controles de minimización de datos: fotografiar solo lo necesario, limitar destinatarios, no publicar IMEI/SIM, formularios ni ubicación sensible en repositorios o canales abiertos y comprobar correspondencia entre evidencia, vehículo y servicio.
- La referencia a la ubicación de instalación en ControlCar queda expresada como registro interno conforme al procedimiento autorizado, sin exponer dónde ocultar o cómo localizar el equipo.

### Implementación y revisión
- Archivo modificado: `modulos/modulo4.html`, sección 4.4.7, inmediatamente después de las pruebas con monitoreo.
- Cambio solo textual/estructural: un encabezado, dos listas cortas y un párrafo de protección de evidencias; no se modificaron CSS, imágenes ni scripts.
- Inspección directa del fragmento: inserción dentro del bloque de texto de M4 §4.4, listas HTML correctamente abiertas/cerradas, continuidad del párrafo de cierre preservada y sin duplicar el paso de envío de evidencias de §4.4.6.
- HTML5 workflow del commit anterior finalizó SUCCESS; no se repite suite responsive/axe completa por esta ampliación textual. Se aprovecha la validación HTML5 disparada por este commit y se revisará solo su resultado.

### Estado
- Requisito fotográfico cotejado con la fuente primaria y resumido en M4 con distinción por servicio.
- No se insertan formularios, identificadores, fotografías sensibles ni datos personales en el repositorio público.


## Cierre de adenda fotográfica — validación puntual (2026-12-05)
- Run HTML5 `47522222484`, commit `53c1195183bddbd61fa5a035e60410cc669365e4`: Nu HTML Checker exit 0; 154 mensajes informativos, 0 errores y 0 warnings. CSS tinycss2: 0 errores.
- El job `html5-conformance` terminó SUCCESS. El alcance del validador incluyó index, M1–M12 y el mockup editorial.
- No se ejecutó una suite responsive/axe adicional para esta modificación exclusivamente textual. El workflow visual iniciado por el push no se usa como criterio de aceptación de esta adenda.
- Lote 16 queda COMPLETADO en su alcance documental y de validación HTML5; quedan aparte las pruebas físicas/Beta y las validaciones OEM de medios excluidos.
- Integridad del árbol: el commit intermedio `429b5b6` se creó con una base de árbol incorrecta y generó una instantánea incompleta. Se restauró inmediatamente con `53c1195`, usando el árbol completo de su padre. La comparación entre `7dc4b80` y `53c1195` confirma únicamente seis archivos modificados; todos los demás archivos del repositorio están presentes. La rama `main` no fue modificada.


### QA final del cambio M4 §4.4.7 — run 47522222483
- Responsive Chromium: SUCCESS, `QA PASS: 136 ejecuciones; 0 incidencias`.
- Navegación/teclado: SUCCESS, `230/230`.
- axe-core: SUCCESS, 28 escaneos, 0 violaciones y 0 hallazgos críticos/serios. El informe mantiene estado REVIEW por comprobaciones incomplete; no se declara certificación WCAG global.
- HTML5 run 47522222484: SUCCESS, 154 informativos, 0 errores, 0 warnings; CSS tinycss2 0 errores.
- Pages build/deploy run 47522221647: SUCCESS.
- Artefacto visual de 244,980,691 bytes no descargado; se conservaron logs compactos y resultados resumidos.
