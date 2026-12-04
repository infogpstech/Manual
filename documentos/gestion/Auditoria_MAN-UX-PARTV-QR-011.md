# Auditoría — MAN-UX-PARTV-QR-011, validación runtime de embeds

- Fecha: 2026-12-04.
- Rama: `redesign/manual-ux-2026-11-30`; HEAD auditado: `3e2e1e9d97b29d738ff25ca66e5bb380b8f3f3e6`.
- Alcance: verificar la disponibilidad de los cuatro reproductores YouTube Privacy Enhanced Mode integrados en M7 a partir de los QR de Parte V. No se cambia contenido técnico ni destino de video.
- Fuentes de contexto: `documentos/gestion/Matriz_imagenes_Parte_V.md`, `documentos/gestion/Tareas_activas.md`, `modulos/modulo7.html`, `scripts/qa/visual-manual.cjs` y `.github/workflows/qa-visual-manual.yml`.

## Hallazgos

| Archivo | Líneas | Hallazgo | Impacto |
|---|---:|---|---|
| `modulos/modulo7.html` | 230 | iframe `qtF-RcteLsk`, identificación de líneas/Sleep Mode | Destino y título están definidos; carga real no comprobada por suite. |
| `modulos/modulo7.html` | 419 | iframe `gukqmK_ywoU`, bomba método tradicional | Igual. |
| `modulos/modulo7.html` | 425 | iframe `Cn7qpCiL9WU`, bomba método tipo ignición | Igual. |
| `modulos/modulo7.html` | 441 | iframe `IfSSr1jprfs`, métodos de apagado en motocicletas | Igual. |
| `scripts/qa/visual-manual.cjs` | 80–159 | Prueba M1–M12 a 390/768/1366; abre acordeones y registra fallos de recursos locales, pero no inspecciona frames externos ni HTTP de YouTube. | No permite diferenciar URL incorrecta, embed no disponible o bloqueo de red externo. |
| `.github/workflows/qa-visual-manual.yml` | job `chromium-responsive` | Ejecuta Playwright/Chromium en GitHub Actions con timeout 25 min y artefactos visuales. | Entorno disponible para prueba controlada sin añadir dependencias. |
| `modulos/modulo7.html` | 230, 419, 425, 441 | Los cuatro embeds usan `youtube-nocookie.com`, títulos accesibles, `loading=lazy`, referrerpolicy y permisos de reproducción. | Configuración estática consistente; no equivale a reproducción verificada. |

## Respaldo previo
- Respaldo exacto del test `scripts/qa/visual-manual.cjs` como blob Git no referenciado: `fe4bfd7cab6bc59c742cbb497139302d498be0c6`.
- SHA del archivo: `fe4bfd7cab6bc59c742cbb497139302d498be0c6`.
- No se modifican M7 ni los cuatro URLs.

## Requisitos verificables
1. Detectar exactamente los cuatro iframes esperados en M7.
2. Verificar URL, título accesible, host permitido y ausencia de duplicados.
3. Forzar carga diferida en entorno de prueba y esperar el frame externo.
4. Registrar estado HTTP y resultado de carga del frame sin asumir que HTTP 200 demuestra que el video puede reproducirse.
5. Si la plataforma bloquea el acceso automatizado, registrar limitación externa en vez de relajar la prueba o afirmar PASS.


## Resultado de implementación y QA — 2026-12-04
- Commit de prueba: `fffecf537518a768e290d0c2ff55398adf4e80e3`; único archivo modificado: `scripts/qa/visual-manual.cjs` (+48/-2 líneas respecto al baseline auditado).
- La primera ejecución `47347186145` registró 8 fallos de instrumentación: los cuatro iframes aún no habían navegado cuando se buscó su frame; no hubo respuesta HTTP registrada, por lo que ese resultado no demostraba que los videos estuvieran fuera de línea.
- Se corrigió el orden de espera: los listeners `framenavigated` se registran antes de expandir acordeones y forzar carga `eager`. La prueba posterior `47347303505` terminó SUCCESS.
- QA visual: 84 ejecuciones, 0 incidencias.
- Los cuatro embeds tienen HTTP 200, frame cargado, un elemento `video` y estado de reproductor listo; IDs únicos y títulos/host coincidentes.
- **Límite:** `playbackVerified=false` en los cuatro casos. No se simuló pulsar Play ni se confirmó reproducción audiovisual continua; se requiere comprobación manual en navegador.
- Navegación/teclado: SUCCESS. axe-core: SUCCESS; no se declara cerrada accesibilidad global por incomplete en páginas/iframes externos.
- Pages build/deployment del commit `fffecf5`: run `47347302631` SUCCESS.
- Revisión del diff: 0 cambios en M7, HTML, URLs o producción; no se agregaron dependencias. Cambio limitado al harness Playwright. Sin hallazgos bloqueantes en la revisión estática.
