# Plan de implementación — MAN-CORR-A05

- **Fase:** 1 — UX y diseño responsive.
- **Fecha:** 2026-12-07.
- **Rama:** redesign/manual-ux-2026-11-30.
- **Checkpoint de inicio:** MAN-CP-MAN-CORR-A05-INICIO-123.

## Objetivo
Distinguir visualmente las notas y advertencias según la consecuencia técnica, y recuperar la escala proporcional de los triángulos de M2 sin alterar otros módulos.

## Secuencia
1. Crear respaldos exactos de modulos/modulo1.html, modulos/modulo2.html y assets/css/style.css; no versionarlos.
2. Cambiar solo el src del aviso M1 «Importante: la ubicación no es universal» a warning_icon1.png.
3. Mantener sin cambios el aviso Add-a-Fuse por falta de validación técnica.
4. Añadir warning-icon--m2 a los tres iconos rojos de M2. **Hecho.**
5. Añadir CSS exclusivo M2: width/flex-basis clamp(34px,8vw,80px), height:auto, object-fit:contain. **Hecho.**
6. Comparar con respaldos y revisar que no cambie ningún otro icono ni texto. **PASS.**
7. Previsualizar 390, 768 y 1366 px; comprobar tamaño calculado, alineación, ancho del texto y ausencia de overflow. **Mockup PASS.**
8. Actualizar auditoría, tarea, changelog y checkpoint en commit; limpiar respaldos.

## Resultado de previsualización
- Mockup con cinco avisos, layout de warning-box y modifier M2. Playwright 1.57.0 / Chromium 144.0.7559.96.
- 390×844: iconos M2 34 px; 768×1024: 61.44 px; 1366×900: 80 px. Sin overflow de documento y sin compresión del texto.
- Capturas 390 y 1366 px inspeccionadas. El mockup no sustituye el render integrado del sitio.

## Aceptación
- M1 ubicación rojo; Add-a-Fuse sin cambios ni clasificación asumida.
- M2 tres avisos rojos con escala proporcional.
- El estilo global y otros módulos no cambian.
- Ningún texto técnico ni marco de aviso se altera.

## Siguiente tarea
MAN-CORR-A06 — revisión de galerías y video M7.
