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
