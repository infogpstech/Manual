# Auditoría de medios — MAN-DOCX-MEDIA-CROSSCHECK-001

Fecha: 2026-12-06  
Fuentes: siete documentos Word de las partes I–VII, `GPS Tracker ST.docx` y `Dashcam_JC371_Manual_v2.docx`.  
Destino: recursos gráficos de `assets/images/` y sus referencias en M1–M12.

## Inventario verificado

- Medios únicos extraídos de los Word: **221** (296 relaciones/contextos registrados).
- Recursos gráficos actuales en el artefacto de inventario: **170**.
- Coincidencias exactas por SHA-256: **18**.
- Coincidencias perceptuales preliminares (pHash con distancia Hamming ≤12): **133** en total, incluidas las 18 exactas.
- Recursos fuente sin coincidencia perceptual cercana: **88**.

Distribución de los 88 candidatos sin coincidencia cercana:
- Parte I: 4; Parte II: 4; Parte III: 13; Parte IV: 20; Parte VI: 21; Parte VII: 20.
- GPS Tracker ST: 2; Dashcam JC371: 2; relaciones sin contexto resoluble: 2.

## Interpretación

Las 88 imágenes **no se declaran automáticamente como faltantes**. El pHash es una herramienta de preselección y puede no reconocer imágenes recortadas, redibujadas, anotadas o sustituidas por una ilustración equivalente. Cada candidato requiere comparación visual y contextual con la sección destino y con los recursos realmente referenciados por M1–M12.

El artefacto de recursos se generó en un workflow anterior al HEAD actual. La comparación de commits identificó dos recursos gráficos añadidos después de ese punto; se deben comprobar antes de cerrar el cotejo global.

## Primer hallazgo concreto

La imagen 23 de Parte VII contiene una clasificación de siete formatos físicos de fusibles que no aparece en M7. Se abrió `MAN-PARTE-VII-FUSE-FORMATS-001` para migrar la clasificación en texto. La imagen 22 presenta asignaciones de colores/amperajes a cargas que no se deben tratar como universales; se excluye esa tabla hasta contar con validación por estándar y documentación OEM.

## Estado y siguiente paso

- Inventario y comparación SHA-256: completados.
- Preselección perceptual: completada.
- Revisión visual/contextual de los 88 candidatos: **pendiente por lotes**.
- Integración de medios confirmados: pendiente; no se deben duplicar imágenes que ya estén representadas por recursos equivalentes.
- Prioridad del siguiente lote: Parte VII y Parte VI, comenzando por imágenes asociadas a periféricos, fusibles, antenas/micrófonos y procedimientos de prueba.
- No eliminar ni sustituir recursos actuales durante esta fase.

**Estado:** auditoría inicial completada; cotejo visual y migración de medios en curso.


## Lote A1 — Parte VII (2026-12-06)

Se revisaron los 20 candidatos sin coincidencia perceptual cercana de Parte VII. La clasificación detallada está en `Auditoria_MAN-PARTE-VII-MEDIA-TRIAGE-001.md`.

- Información de imágenes 20–21 migrada en M7 (comprobación segura de fusibles).
- Información de imagen 23 migrada en M7 (formatos físicos).
- Imagen 22 excluida como tabla universal de colores/amperajes.
- Imágenes 10–11 sujetas a validación de sensor/modelo; imagen 14 sujeta a validación de LED/modelo.
- Instrucción de ocultamiento del micrófono pendiente de revisión de privacidad/aviso.
- Las restantes figuras tienen cobertura textual; la integración visual no se declara cerrada.

**Candidatos de otros documentos pendientes de cotejo contextual: 68.** Este número es el remanente del conjunto preseleccionado y no representa omisiones confirmadas.
