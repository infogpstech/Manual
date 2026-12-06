# Auditoría de medios — Lote A1: Parte VII

Fecha: 2026-12-06  
Tarea matriz: `MAN-DOCX-MEDIA-CROSSCHECK-001`  
Fuente: `Manual Borrador_parte VII.docx`, 20 imágenes sin coincidencia perceptual cercana.  
Destino: M2, M4, M7 y M8.

## Decisiones por grupo

| Imágenes fuente | Contenido / sección | Decisión |
|---|---|---|
| 1–2 | Ubicación de micrófono | M2 §2.3.3 cubre ubicación y fijación. La instrucción fuente de mantenerlo oculto a simple vista queda **pendiente de validación de privacidad/aviso**; no se migra como requisito de ocultamiento. |
| 4, 5 y 7 | Servicio, conexión y fijación del parlante | M2 §2.3.4 cubre operación, compatibilidad, referencias específicas de pinout, fijación y seguridad. Texto representado; la figura no se integra todavía porque debe demostrarse valor visual adicional. |
| 8 | Buzzer | M2 §2.3.5 cubre función, compatibilidad y referencia de conexión condicionada al modelo. Figura no integrada; pinout no se generaliza. |
| 9 | Sensor de temperatura | M2 §2.3.6 cubre propósito, compatibilidad y documentación OEM. Figura no integrada; el procedimiento permanece específico del componente. |
| 10–11 | Sensor de nivel de combustible / ESCORT TD500 | M2 §2.3.6 indica que no existe procedimiento universal y exige documentación del sensor y vehículo exactos. No integrar la figura como referencia general sin validar modelo y revisión. |
| 12–13 | Pruebas manuales y probador | M4 cubre las pruebas y M5 las herramientas. Contenido representado en texto; figura pendiente solo si aporta una explicación visual distinta. |
| 14 | Secuencia de luces LED | No integrar como regla universal: la fuente no identifica modelo/revisión. M4 §4.4.2 remite a los indicadores definidos por el fabricante y el servicio. |
| 15–16 | Protección del arnés y ocultamiento de módulos/relés | M4 cubre protección, recorrido, fijación y presentación. Contenido representado; no se duplica la figura por ahora. |
| 18–19 | Flujo de diagnóstico y captura de plataforma | M8 contiene la guía de diagnóstico y la coordinación con Monitoreo. La captura puede depender de una versión antigua de plataforma; no se integra sin validar vigencia. |
| 20–21 | Comprobación visual e instrumental de fusibles | Contenido migrado a M7 mediante commits `f1374f98d475370a39e2f7f198b66e2e134fc611` y `bfa45b632714221fcd2bbb4db4f44107542c41bf`. |
| 22 | Tabla de colores/amperajes y cargas protegidas | **Excluida como regla general**: no se debe inferir el circuito por color/amperaje; requiere validación por estándar y OEM. |
| 23 | Formatos físicos de fusibles | Contenido migrado a M7 mediante commit `d3147433f112b90d6c2f90c0ddeaaa9f0a5d8220`. |

## Resultado

- 20 candidatos de Parte VII revisados en contexto.
- 3 imágenes (20, 21 y 23) tienen su información principal migrada en texto a M7.
- 1 imagen (22) excluida como tabla universal por falta de validación técnica.
- 1 secuencia LED (14) y 2 imágenes de sensor de combustible (10–11) quedan condicionadas a modelo/revisión.
- El requisito de ocultar el micrófono (imágenes 1–2 y bloque textual relacionado) queda pendiente de revisión de privacidad/aviso; no se incorpora como instrucción de ocultamiento.
- Las demás figuras tienen cobertura textual en M2/M4/M8; su posible integración visual queda pendiente si aportan valor independiente.

**No se declara completada la migración visual de Parte VII.** El lote se considera revisado y clasificado; los elementos condicionados permanecen abiertos.
