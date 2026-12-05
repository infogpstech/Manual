# Auditoría MAN-UX-IMG-072 — figuras faltantes de preinstalación

Fecha: 2026-12-04  
Rama: `redesign/manual-ux-2026-11-30`

## Cotejo de fuentes y destino

| Fuente | Recurso/tema | Estado en el manual | Decisión |
|---|---|---|---|
| PDF p.35 | Comparación coaxial/fibra óptica | Figura `m5_cable_coaxial_fibra_optica.webp` integrada en M5, con alt y pie; incorporada en commit `708a80b1c80b12c096aa446690338fdb9e354862`. | Cubierto; no duplicar. |
| DOCX Parte III image22 | Diagrama coaxial/fibra con marca de agua Teachoo | No se reutiliza. | Excluido; usar figura extraída de PDF p.35. |
| PDF p.34 | Tablero con voltímetro | M3 ya describe la lectura del indicador del tablero y su confirmación con multímetro. La imagen fuente corresponde a un tablero específico. | No añadir imagen genérica que pueda inducir a una lectura universal. |
| PDF p.34 | Toma de encendedor/12 V | M3 ya describe la medición de tensión disponible y advierte que el circuito puede estar conmutado. La imagen fuente es un ejemplo de vehículo específico. | Mantener texto; no duplicar imagen contextual. |
| PDF p.34 | Brillo de probador incandescente | La fuente presenta el brillo como aproximación de voltaje; no hay validación por circuito/modelo y puede inducir a error. | No publicar esta técnica como método de medición. M3 exige multímetro y prohíbe inferir voltaje por brillo. |
| PDF p.37 / DOCX Parte III §4.4 | Higiene y limpieza final | Contenido ya integrado en M6 §6.4.5. | Cubierto; no duplicar. |

## QA y cierre

- QA run `47391789303`: 84/84 responsive PASS, 0 incidencias; M3/M5/M6 390/768/1366 sin overflow, imágenes rotas, alt ausentes ni errores JS.
- Navegación/teclado 156/156 PASS.
- Axe-core: 0 violaciones y 0 hallazgos críticos/serios; M3/M5/M6 0 incomplete.
- Pages run `47391786791` SUCCESS.
- Resultado: no se requieren nuevos recursos ni cambios adicionales de HTML. MAN-UX-IMG-072 COMPLETADA.
