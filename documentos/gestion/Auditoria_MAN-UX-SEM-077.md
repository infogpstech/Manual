# Auditoría MAN-UX-SEM-077 — jerarquía semántica de encabezados

Fecha: 2026-12-04  
Rama: `redesign/manual-ux-2026-11-30`

## Conteo en el contenido de M2/M3/M4/M5/M7/M8

| Módulo | Total | h1 | h2 | h3 | h4 | h5 | Vacíos | IDs duplicados | Saltos |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| M2 | 18 | 1 | 2 | 10 | 5 | 0 | 0 | 0 | 0 |
| M3 | 31 | 1 | 11 | 19 | 0 | 0 | 0 | 0 | 0 |
| M4 | 28 | 1 | 10 | 14 | 3 | 0 | 0 | 0 | 0 |
| M5 | 19 | 1 | 8 | 10 | 0 | 0 | 0 | 0 | 0 |
| M7 | 21 | 1 | 4 | 9 | 7 | 0 | 0 | 0 | 0 |
| M8 | 17 | 1 | 2 | 14 | 0 | 0 | 0 | 0 | 0 |

## Hallazgos
- Todos los módulos revisados tienen un h1, títulos no vacíos, IDs únicos y secuencia sin saltos de nivel.
- M3 mantiene «Formulario de Tracklink» como h3 subordinado y el sub-TOC contiene 12 enlaces con IDs únicos, orden y etiquetas fuente.
- M5 no contiene h4; M7 no contiene h5; M8 no contiene el heading «Tabla de Fallas Comunes» ni h4 pendiente de conversión. Esas descripciones históricas no corresponden al HTML actual.

## QA
- Run `47397117165`: navegación/teclado 161/161 PASS, responsive 84/84 PASS, axe 0 violaciones y 0 críticos/serios.
- Axe mantiene incomplete en M2/M7/M8/M10/M12; M3/M4/M5/M6 sin incomplete.
- La evaluación manual con lector de pantalla permanece pendiente en Beta.
