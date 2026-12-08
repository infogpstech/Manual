# Auditoría visual M10 — MAN-M10-VISUAL-001

## Alcance
Comparación de `modulos/modulo10.html` con las páginas fuente 66–73 y 94–98 indicadas por `scripts/qa/visual-m10.cjs`, además de inspección de las secciones y recursos visuales.

## Estado del módulo web
- M10 contiene cuatro acordeones: VAG, Toyota/Lexus, BMW/Mini y glosario.
- El HTML no contiene elementos `img`; no hay fotografías ni diagramas embebidos en el módulo.
- El contenido visible es principalmente texto técnico, listas y tablas de referencia.

## Hallazgos de las fuentes
- Página 66: QR y testigos de tablero (candado, EPC y Check Engine).
- Páginas 67–68: esquema y fotografía de fusilera Ford Territory.
- Páginas 69–73: diagramas/fotografías de relés y ejemplos de instalación en vehículos.
- Páginas 94–98: fotografías de conectores, arneses y componentes de instalación.
- La relación exacta de esas figuras con las tres subsecciones actuales de M10 no está establecida. Algunas parecen corresponder a módulos M6/M7, por lo que no deben insertarse en M10 sin confirmar su contexto.

## Riesgo y decisión
- Existe una brecha entre las páginas fuente capturadas por la prueba M10 y el HTML actual sin imágenes.
- No se considera confirmado que todas las 13 páginas sean contenido visual propio de M10; la lista de páginas puede contener material de otros módulos.
- No se insertan sustitutos ni se reutilizan imágenes de M6/M7 hasta mapear cada figura con su encabezado, fabricante y texto fuente.

## QA
- Workflow: `qa-visual-m10.yml`; script: `scripts/qa/visual-m10.cjs`.
- La prueba renderiza 13 páginas fuente (66–73, 94–98) y M10 web en 360, 390, 768 y 1366 px; comprueba carga de fuentes, acordeones, errores JS, imágenes rotas, overflow y solapamiento de navegación.
- Resultado pendiente de ejecución.


## Resultado de renderizado M10 — PASS técnico / mapeo pendiente

- Run: `48134253218`; artifact `qa-visual-render-m10-2`, ID `16200753919`.
- Se renderizaron 13 páginas fuente (66–73, 94–98) y cuatro capturas web (360, 390, 768 y 1366 px).
- Resultado: cero imágenes rotas, cero overflow, cero errores JS/consola, cinco acordeones, sin solapamiento del encabezado con el control de navegación.
- Corrección del inventario: M10 tiene cinco acordeones, no cuatro, y cero imágenes en el HTML.
- La inspección de páginas 66–73 confirma que incluyen imágenes de fusilera, relés, motocicleta, empalmes y conexiones que coinciden con material ya presente en M7/M4/M6. Las páginas 94–98 también muestran conectores/arneses y equipo de instalación, con posible correspondencia a M6.
- Por tanto, la lista `SOURCE_PAGES` de `visual-m10.cjs` es contextual y no puede tratarse como fuente exclusiva de M10. No se insertan esas figuras en M10 ni se duplican en otros módulos.
- Pendiente: identificar en la fuente Word/PDF la ubicación exacta de los contenidos VAG, Toyota/Lexus y BMW/Mini, o corregir el mapeo de páginas del workflow. M10 queda abierto solo por esta correspondencia documental; la presentación responsive del HTML está aprobada.
