# Plan de implementación — MAN-CORR-C04

## Objetivo
Alinear el orden de imágenes y la jerarquía interna del apartado 2.2 M2 con DOCX Parte I, sin alterar contenido técnico ni recursos originales.

## Secuencia
1. Respaldar modulos/modulo2.html y assets/css/style.css.
2. Reemplazar el párrafo inicial del panel 2.2 por la introducción de clasificación y capacidades de la fuente. **Hecho.**
3. Mover las cuatro capacidades antes de «Unidades descontinuadas». **Hecho.**
4. Mantener definición de unidades descontinuadas; colocar la galería de modelos obsoletos después de la definición y antes del protocolo. **Hecho.**
5. Dividir visualmente el PNG compuesto original en dos recortes CSS: primeros 2/3 (GV55/GV100 y GV300) y último 1/3 (CalAmp). Insertar GMT100 entre ambos. **Hecho.**
6. Colocar «1.2. Protocolo ante unidades obsoletas» después de la galería.
7. Colocar «2. Unidades actualmente en uso» y, a continuación, las figuras de modelos actuales. **Hecho.**
8. Cambiar «Funcionalidades» a «2.1. Funcionalidades» y mantener el texto específico GV300. **Hecho.**
9. Mantener listas de pines y diagramas, pues están completos; no crear tablas redundantes. **Hecho.**
10. Code Review y mockup 390/768/1366; verificar proporciones, recortes, orden, scroll interno y ausencia de overflow. **PASS.**
11. Actualizar auditoría, tarea, changelog y checkpoint en commit.

## Resultado de implementación y mockup
- HTML M2 y CSS actualizados con respaldos/diffs revisados.
- Jerarquía interna y posición de galerías restauradas según DOCX Parte I.
- Dos recortes CSS proporcionales del PNG original: primeros 2/3 y último 1/3; GMT100 entre ambos.
- Playwright/Chromium 390/768/1366: sin overflow de página; galerías conservan scroll interno.
- Pinouts permanecen en listas y diagramas; 16 GV300, 6 GV58LAU y 4 GV75W.

## Criterios
- Secuencia GV55/GV100 → GV300 → GMT100 → CalAmp.
- Secuencia de contenido coincide con la fuente.
- Recurso PNG original intacto; recortes solo por CSS.
- Pinouts completos, sin cambios técnicos.
- Galerías utilizables en móvil y escritorio.

## Siguiente tarea
MAN-CORR-C05 — botón de pánico y figuras de periféricos M2.
