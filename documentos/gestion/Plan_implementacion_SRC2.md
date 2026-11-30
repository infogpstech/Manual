# Plan de implementación — MAN-SRC-002

## Objetivo
Habilitar lectura verificable de documentos DOCX y PDF almacenados en `documentos/fuentes/` mediante extracción automatizada, para cotejar la fuente editorial y continuar la auditoría UX/contenido.

## Fase 1 — Diagnóstico y acceso
- Confirmar presencia y rutas de DOCX/PDF.
- Diagnosticar los límites del conector de GitHub frente a binarios.
- Crear un flujo de Actions restringido a la rama de trabajo.

## Fase 2 — Extracción
- DOCX: texto de párrafos y tablas mediante python-docx.
- DOCX: extraer medios embebidos sin transformar ni reemplazar los originales.
- PDF: texto por página con PyMuPDF y render de páginas (hasta 40 páginas por documento) para cotejo visual.
- Publicar temporalmente como artefacto de Actions con retención de cinco días.

## Fase 3 — Verificación
- Comprobar que la ejecución de Actions finaliza correctamente.
- Confirmar archivos de texto y recursos de salida.
- Identificar documentos escaneados o páginas sin extracción de texto y señalarlos para OCR/inspección visual.
- Revisar artefactos recuperados, sin alterar las fuentes.

## Fase 4 — Cotejo editorial
- Cotejar texto, tablas, imágenes y secuencia de fuente contra los módulos web.
- Registrar diferencias por módulo y prioridad.
- No mover ni modificar imágenes sin evidencia contextual.

## Seguridad y reversibilidad
- No escribir sobre DOCX/PDF originales.
- No ejecutar en rama protegida.
- Artefacto con retención breve; retirar flujo/artefactos tras la extracción y registrar la limpieza.
- No introducir secretos ni credenciales en scripts.

## Criterios de aceptación
- Actions run confirmado, resultado descargable y extracción de DOCX/PDF verificada.
- Evidencia de extracción organizada y diferencias documentadas.
- CodeReview del flujo y registro de pruebas/limitaciones.


## Actualización — resultado de extracción y continuación
### Fase 3 — Verificación (resultado)
- Run 46527226555 y artifact 15430556642 verificados. ZIP recuperado (271 archivos; 8 TXT, PDF y partes I–VII).
- Extracción textual de las siete partes DOCX y PDF de 115 páginas confirmada. La extracción no certifica integridad visual de todos los medios ni lectura de tablas complejas.

### Fase 4 — Auditoría y cotejo (iniciada)
1. Elaborar mapa de estructura y solapamiento de las partes con el manual web.
2. Cotejar HTML por capítulos y registrar discrepancias, omisiones, duplicados, errores lingüísticos, inconsistencias de términos y elementos visuales.
3. Revisar datos técnicos, tablas y figuras con evidencia documental y fuentes de fabricante/validación interna; no inferir valores de texto extraído ambiguo.
4. Revisar especialmente contenido que afecta sistemas de seguridad/circuitos críticos: autorización, compatibilidad, salvaguardas, pruebas, restauración y escenarios donde no debe aplicarse.
5. Definir edición por lotes con respaldo/checkpoint y pruebas; preservar fuente original.

**Hallazgos iniciales confirmados:** estructura de capítulos y numeración fragmentadas; mezcla de terminología; solapamiento entre partes; material técnico/figuras requiere cotejo. Auditoría aún no concluida.


## MAN-SRC-002 — contraste de estructura documental y módulos web — 2026-11-30
- **Inspección estructural:** los diez HTML del sitio fueron consultados. Los módulos 1–5 y 7 contienen cuerpo de contenido considerable; módulos 6, 8, 9 y 10 tienen archivos muy reducidos (aprox. 3.3 KB, 2.1 KB, 2.3 KB y 2.4 KB, respectivamente, con shell/navegación incluido), por lo que se deben verificar contra los capítulos de fuente que deberían representar, sin asumir que la brevedad es una omisión definitiva.
- **Contraste de cobertura:** la fuente extraída presenta capítulos extensos de recepción/preinstalación/instalación, pruebas y cierre, desinstalación, reactivación y diagnóstico. La correspondencia exacta de estos últimos capítulos con el sitio actual debe determinarse en el siguiente cotejo; la presencia en la fuente no prueba su publicación web.
- **Hallazgo de prioridad alta para auditoría:** documentar una matriz de correspondencia DOCX/PDF ↔ módulos HTML, identificando capítulo/subcapítulo, texto, figuras/tablas, estado (completo/parcial/no localizado) y observaciones, antes de efectuar migraciones o reescrituras.
- **No se editaron** los HTML ni las fuentes durante este cotejo estructural.


## Matriz de contraste inicial — MAN-SRC-002 (cobertura preliminar, 2026-11-30)
| Fuente/tema | Evidencia en fuente recuperada | Web a cotejar | Estado / prioridad |
|---|---|---|---|
| Introducción, presaberes, fundamentos y modelos | Parte I incluye introducción, presaberes, GPS, conceptos, modelos y funciones | Módulo 1 y secciones iniciales del módulo 2 | Cotejo pendiente |
| Herramientas y protocolo | Partes I–II incluyen herramientas, uso/precauciones y proceso general | Módulo 5; procedimientos de módulos 2–3 | Cotejo pendiente |
| Recepción e inspección | Parte III incluye inspección interior/exterior, observaciones y comunicación | Módulo 3 | Cotejo pendiente |
| Arnés, relés y conexiones | Parte IV incluye selección/configuración de componentes y prácticas de conexión | Módulos 4 y 7 | Cotejo de contenido y figuras pendiente |
| Sistemas de encendido/vehículos Smart Key | Parte V aborda escenarios de arquitectura de encendido y variantes | Módulo 7 y módulo 9 | Revisión técnica y seguridad; no aprobar como instrucciones de bloqueo |
| Compatibilidad y casos no aptos | Parte VI explicita límites de compatibilidad y riesgos de intervención | Módulo 9 | Prioridad alta: reforzar advertencias y criterios de exclusión |
| Pruebas, diagnóstico, cierre, accesorios y mantenimiento | Parte VII contiene material extenso de comprobación y resolución de fallas | Módulos 6, 8, 9, 10 o secciones existentes; asignación exacta por validar | Prioridad alta: revisar posible cobertura parcial |
| Desinstalación/reactivación y casos especiales | Se observan temas en la fuente; extensión/ubicación precisa pendiente de cotejo completo | Módulos 8–10 | Cotejo pendiente |

**Reglas para el siguiente cotejo:** usar concordancia de título/fragmento y evidencia de contenido, no solo tamaño de HTML; revisar tablas e imágenes por separado; documentar brechas antes de mover contenido. Para contenido de inmovilización, circuitos de encendido, audio/micrófono o mecanismos de acceso, la auditoría priorizará consentimiento/autorización, compatibilidad y seguridad, sin convertir los hallazgos en instrucciones de intervención encubierta o de desactivación vehicular.
