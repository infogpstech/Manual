# Auditoría estructural — MAN-UX-003

- Fecha: 2026-12-04.
- Rama: `redesign/manual-ux-2026-11-30`; HEAD: `d71fa0c684ed08ae26cd0af8fa1ad1be09ceff90`.
- Árbol Git: 558 archivos, sin truncamiento.

## Inventario actual

| Ubicación | Archivos | Función |
|---|---:|---|
| Raíz | 2 | `index.html` y `README.txt` |
| `.github/workflows` | 2 | extracción de fuentes y QA visual |
| `assets/css` | 1 | estilos globales |
| `assets/js` | 3 | navegación y scripts comunes |
| `assets/images` | 141 | medios compartidos, con prefijos de módulo |
| `documentos/fuentes` | 14 | documentos de origen |
| `documentos/gestion` | 361 | auditorías, tareas, planes, checkpoints y respaldos |
| `documentos` raíz | 1 PDF | copia del Manual Borrador |
| `modulos` | 12 | M1–M12, un HTML por módulo |
| `presentaciones` | 3 | material HTML/PDF independiente |
| `scripts` | 18 | extracción, auditoría, integración y QA |

## Dependencias y rutas

- `index.html` permanece en raíz y carga `assets/css/style.css` y scripts comunes; es el punto de entrada del sitio publicado.
- Los doce módulos están en `modulos/` y usan rutas relativas `../assets/...`; moverlos exigiría actualizar imágenes, anchors y enlaces profundos.
- `assets/css`, `assets/js` y `assets/images` ya separan estilos, lógica y medios. Los prefijos `m1_`, `m2_`, etc. identifican el módulo de destino. Subdividir imágenes obligaría a reescribir numerosas referencias sin beneficio funcional demostrado.
- `documentos/fuentes` y `documentos/gestion` separan correctamente los originales de la gestión documental.
- `scripts/` y `scripts/qa/` están fuera del código de navegador. Los workflows invocan sus rutas actuales.
- `presentaciones/` mantiene aislados materiales autónomos.
- GitHub Pages construyó/desplegó la estructura actual con SUCCESS; QA de rutas/navegación 129/129 y responsive 71/71 PASS.

## Duplicado exacto

- `documentos/Manual Borrador.pdf` y `documentos/fuentes/Manual Borrador.pdf` comparten Git blob SHA `2fb4f9e24421a53108803d5e1a4c140c560a8def`.
- Se conservan ambas rutas por trazabilidad y referencias históricas aún no auditadas.

## Decisión

La estructura ya separa portal, módulos, estilos/scripts, medios, fuentes, gestión y presentaciones. La raíz está limpia y el punto de entrada de Pages debe permanecer allí. No se justifica una migración de rutas ni reorganizar `assets/images`.

**Resultado:** MAN-UX-003 completada mediante auditoría; migración estructural no requerida. Sin cambios de código ni movimientos de archivos.
