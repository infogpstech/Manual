# Inventario preliminar de imágenes y diagramas faltantes

**Proyecto:** Manual de Capacitación Técnica GPS  
**Rama:** `redesign/manual-ux-2026-11-30`  
**Fecha de auditoría:** 2026-12-02  
**Tarea:** MAN-UX-IMG-GAPS-001  
**Estado:** preliminar; requiere cotejo visual, fuentes y aprobación técnica antes de producir/publicar recursos.

## Criterio
Se incluyen módulos sin imágenes descriptivas/contextuales (o con solo iconos de advertencia). Las propuestas son recursos didácticos, no diagramas de instalación. No se deben inventar pines, colores, tensiones, rutas de cableado ni ubicaciones de módulos.

| Prioridad | Módulo / apartado | Recurso visual propuesto | Propósito didáctico | Fuente / condición |
|---|---|---|---|---|
| P1 | M1 — Presaberes y fundamentos GPS | Esquema conceptual de GNSS: satélites, receptor GPS, cálculo de posición y envío de datos por red móvil a plataforma | Diferenciar posicionamiento satelital de transmisión de datos | Ilustración conceptual original; validar terminología con documentación oficial GNSS |
| P1 | M1 — redes del vehículo | Diagrama conceptual de red CAN: dos líneas CAN-H/CAN-L, nodos electrónicos y mensajes; sin pines ni valores eléctricos | Explicar comunicación entre módulos y diferencia entre BUS del vehículo y señal discreta | Fuente técnica oficial de fabricante/estándar; no asumir que «CAM» significa CAN |
| P1 | M6 — Herramientas de desmontaje | Fotografía/ilustración de palancas de nylon, ganchos de precisión y extractor de grapas | Identificar herramientas y evitar uso de desarmadores metálicos en paneles | Recurso original o con licencia; mostrar herramientas genéricas sin marcas |
| P1 | M6 — Procedimiento general de desmonte | Secuencia visual de inspección de fijaciones, liberación gradual de clips y desconexión del cuerpo del conector | Reforzar el orden y evitar tirar de cables o forzar paneles | Ilustración conceptual; no representar desmontaje de un modelo específico sin manual OEM |
| P2 | M6 — Prevención de daños estéticos | Detalle de protección de bordes con cinta de enmascarar y herramienta plástica | Mostrar protección de superficies antes de hacer palanca | Fotografía autorizada o ilustración original |
| P2 | M6 — Retiro y almacenamiento | Bandeja organizadora con tornillos, clips y piezas etiquetadas por zona/orden | Evitar pérdida y mezcla de fijaciones | Ilustración original, sin marcas |
| P2 | M6 — Higiene y limpieza | Checklist visual de protectores, herramientas organizadas, retiro de residuos y revisión final | Facilitar inspección de entrega | Infografía original basada únicamente en el texto del módulo |
| P1 | M8 — Diagnóstico técnico | Diagrama de flujo no invasivo: confirmar síntoma → inspección visual → indicadores → consulta con monitoreo → comparar evidencia → escalar a procedimiento autorizado | Hacer visible la secuencia segura de diagnóstico existente | Derivar exactamente del texto actual; no añadir pruebas eléctricas |
| P2 | M8 — Tabla de fallas comunes | Iconografía neutral para GNSS, red celular, accesorio, botón de pánico, batería y relé | Facilitar lectura de la tabla sin sugerir intervención | Iconos originales; sin marcas ni asignaciones de pines |
| P2 | M8 — Registro de diagnóstico | Plantilla visual conceptual de síntoma, condición, hora, indicador observado y resultado de monitoreo | Promover registro antes de intervenir | No incluir datos personales reales; revisar privacidad |
| P1 | M9 — Casos especiales | Infografía de evaluación de factibilidad: arquitectura, documentación OEM, ubicación GPS independiente del bloqueo, sistemas críticos y criterio de suspensión | Reforzar que ubicación y bloqueo son decisiones separadas | Ilustración conceptual; no representar cableado HV ni procedimientos de intervención |
| P2 | M9 — Tipos de vehículos | Iconos de híbrido/eléctrico, Push Start/Smart Key, camión/autobús/refrigerado y motocicleta | Identificar categorías que requieren evaluación adicional | Iconos originales, sin afirmar compatibilidad |
| P1 | M10 — Fabricantes | Matriz visual marca → sistema/arquitectura → fuente OEM → alcance validado | Evitar generalizaciones por marca | Solo completar filas con documentos oficiales identificables |
| P1 | M10 — Gestión de energía BMW/Mercedes-Benz | Diagrama conceptual de sensor/gestor de batería en el terminal negativo, comunicación con sistema de gestión de energía y alternador | Explicar la función de monitorización sin mostrar pines ni procedimientos | Bloqueado hasta verificar manual OEM por modelo/año/mercado; no asumir arquitectura idéntica |
| P1 | M10 — IPDM E/R Nissan y equivalentes | Ilustración conceptual de módulo integrado de distribución de potencia y relés/fusibles del vehículo | Explicar la función general del IPDM E/R y su diferencia respecto de una caja convencional | Bloqueado hasta confirmar documentación oficial para Frontier NP300 y variante/año; no publicar pinouts |
| P2 | M10 — Mitsubishi L200 / ZNA Rich 6 y 7 | Fichas comparativas de arquitectura electrónica y particularidades verificadas por generación | Mostrar diferencias de plataforma y curiosidades técnicas | No crear hasta disponer de fuente OEM específica; no extrapolar entre marcas/modelos |

## Módulos sin figuras confirmadas en el inventario estático
- **M6:** 0 etiquetas img.
- **M8:** 0 etiquetas img.
- **M10:** 0 etiquetas img.
- **M1 y M9:** solo iconos de advertencia; no tienen figuras contextuales en el HTML actual.

## Reglas de producción
1. Priorizar ilustraciones conceptuales originales para explicar procesos; reservar diagramas eléctricos para documentación OEM exacta.
2. Cada recurso tendrá nombre descriptivo, texto alternativo, fuente/licencia y ubicación contextual.
3. No utilizar capturas de manuales de terceros ni imágenes con marcas de agua sin permiso.
4. No representar pines, colores, tensiones, empalmes ni ubicaciones específicas sin ficha OEM.
5. Las imágenes horizontales deben ubicarse después del párrafo completo; las cuadradas/verticales pueden alinearse lateralmente cuando mejore la lectura.
6. Reutilizar assets existentes cuando la equivalencia visual sea real; no duplicar iconos de advertencia ni recursos ya publicados.

## Pendientes
- Cotejo visual de todos los apartados de M1/M6/M8/M9/M10.
- Investigación de fuentes oficiales para GNSS/CAN, arquitectura de gestión energética e IPDM E/R.
- Confirmación de variantes/años/mercados para BMW, Mercedes-Benz, Nissan, Mitsubishi y ZNA.
- Selección de recursos con derechos verificables y generación de alt text.
- QA de ubicación, tamaño y responsive tras integrar cada figura.
