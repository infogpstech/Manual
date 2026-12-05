# Plan de implementación — MAN-UX114/117 inspección visual global M1–M10

Fecha: 2026-12-03  
Repositorio: `infogpstech/Manual`  
Rama: `redesign/manual-ux-2026-11-30`  
Base protegida: `main` (no modificar)

## Objetivo
Cerrar la inspección visual comparativa de los diez mockups editoriales y las diez páginas productivas en Chromium, sin convertir los resultados automáticos PASS en sustituto de la revisión de capturas.

## Alcance
- Viewports de revisión: móvil 390 px y escritorio 1366 px.
- Elementos: correspondencia imagen/texto, encabezados, párrafos, tarjetas, tablas, avisos, legibilidad, recortes, superposiciones y overflow.
- No alterar contenido técnico ni modificar HTML/CSS/JS si no existe un defecto confirmado.
- Mantener la prueba Beta de usuarios como seguimiento posterior al despliegue, no como bloqueo.

## Evidencia de partida
- HEAD: `98eba40cfd1dc2fcd06c37430ee015c5dee11f51`.
- Chromium run: 47111390734; artefacto: 15722008638.
- Navegación/teclado: 105/105 PASS.
- axe-core: SUCCESS, sin violaciones.
- GitHub Pages: run 47111388237 SUCCESS.

## Ejecución y resultados
1. Revisar capturas de mockups M1–M10 en 390/1366 px: completado.
2. Revisar capturas productivas M1–M10 en 390/1366 px: completado mediante hojas de contacto y capturas individuales.
3. Contrastar métricas de Chromium: 67/67 PASS; sin imágenes rotas, alt ausentes, overflow ni errores JS/locales en los escenarios productivos.
4. Verificar tablas M8/M10: scroll conservado; pista visible solo en móvil.
5. Investigar la aparente anchura reducida M2–M5: falso positivo del visor; las capturas son 1366 px y el CSS define contenedor de hasta 1120 px.
6. Registrar excepción de medios externos: cuatro iframes titulados de M7 aparecen negros en las capturas; playback pendiente de Beta, sin atribuir causa ni bloquear desarrollo.

## Resultado
MAN-UX114/117 global COMPLETADA. No se encontraron defectos de composición que justifiquen cambios de código. Se actualizan auditoría, tareas, checkpoint, changelog y lista Beta.

## Siguiente etapa
Ejecutar el cierre QA de MAN-UX-PRESABERES-002 en M1 usando la evidencia Chromium global y después continuar MAN-UX-INTRO-IMG-001. Las tareas P0 que requieren fuente OEM permanecen aisladas.
