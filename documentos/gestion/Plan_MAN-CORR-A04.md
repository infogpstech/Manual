# Plan de implementación — MAN-CORR-A04

- **Fase:** 1 — UX y diseño responsive.
- **Fecha:** 2026-12-07.
- **Rama:** redesign/manual-ux-2026-11-30.
- **Checkpoint de inicio:** MAN-CP-MAN-CORR-A04-INICIO-121.

## Objetivo
Aplicar la alineación justificada exigida por la norma y reducir metatexto editorial redundante en M1 sin alterar contenido técnico.

## Secuencia
1. Crear respaldo exacto de modulos/modulo1.html y assets/css/style.css; no versionarlos.
2. Cambiar #m1-introduccion de text-align:left a text-align:justify. **Hecho.**
3. Acortar el título 1.3 a «Conocimientos y habilidades básicas». **Hecho.**
4. En el párrafo final 1.3, conservar la referencia a los módulos concretos y retirar solo la segunda oración metatextual. **Hecho.**
5. Retirar el párrafo final genérico de 1.4; conservar el título y la explicación inicial. **Hecho.**
6. Comparar con respaldos y revisar que los cuatro párrafos del propósito y las siete competencias permanezcan idénticos.
7. Previsualizar 390 y 1440 px; revisar alineación, jerarquía, longitud de títulos y overflow.
8. Actualizar auditoría, tarea, changelog y checkpoint en commit; limpiar respaldos.

## Resultado de previsualización
- Mockup con contenido real del propósito y estructura de 1.3/1.4; Playwright 1.57.0 / Chromium 144.0.7559.96.
- Viewports 390×844 y 1440×1000: computed text-align=justify, cuatro párrafos del propósito, título 1.3 conciso, sin overflow horizontal. Capturas revisadas.
- El render completo del repositorio queda pendiente por restricción de red; el mockup no se presenta como captura del sitio integrado.

## Aceptación
- Propósito justificado según norma.
- Título 1.3 más conciso y fiel a fuente.
- Referencias internas útiles conservadas.
- Metatexto genérico eliminado sin pérdida de contenido técnico.

## Siguiente tarea
MAN-CORR-A05 — clasificación semántica de avisos amarillos/rojos.
