# Tareas activas — continuación 32

Repositorio: infogpstech/Manual  
Rama: redesign/manual-ux-2026-11-30  
Base protegida: main (NO MODIFICAR).  
Fecha: 2026-12-04.

## Cierres de implementación y QA

- **MAN-WORD-MIGRATION-002 partes II–IV:** paridad general cerrada; no se añaden instrucciones de corte/ignición específicas sin validación OEM.
- **MAN-A11Y-ARIA-GROUP-M3-001:** role=group aplicado al contenedor de comparación de testigos.
- **MAN-UX-003:** auditoría estructural completada; no requiere migración. Raíz limpia y rutas organizadas.
- **MAN-UX-004:** panel lateral validado en 12 módulos.
- **MAN-UX-005:** 79/79 figuras técnicas inspeccionadas; se elimina la duplicación contextual de una imagen L200 en M4, conservada en M7.
- **MAN-UX-TOOLS-DETAIL-007:** uso correcto/precauciones de herramientas M5 con QA global PASS.
- **MAN-UX-RECEPTION-008:** recepción, documentación, aseguramiento del área y encendido Smart Key/mecánico con QA global PASS.

## QA del HEAD funcional d71fa0c684ed08ae26cd0af8fa1ad1be09ceff90

- Chromium responsive: 71/71 PASS, 0 overflow, 0 imágenes rotas, 0 alt ausentes, 0 errores JS.
- Navegación/teclado: 129/129 PASS.
- axe-core: 0 violaciones y 0 hallazgos críticos; M3/M4 sin incomplete. M7 conserva un incomplete `frame-tested` por iframe externo.
- GitHub Pages: run 47327142626 SUCCESS.
- Corrección M4: bloque duplicado L200 retirado de §4.3; comparación inversa byte por byte PASS. M7 conserva la imagen en contexto L200 2025.
- Rama base `main` sin modificaciones.

## Pendientes con dependencias externas

- **MAN-UX-RECEPTION-IMG-009:** confirmar con responsable que los datos de ejemplo de image11 son ficticios; hdphoto1.wdp es un relé distinto y no se publica sin pertinencia/derechos.
- **MAN-UX-PARTV-IMG-006:** cuatro QR contienen enlaces YouTube; falta validar disponibilidad, contenido y autorización. Diagramas/fotografías de fusilera, relé, BCM y CDI dependen de aplicación/OEM. No insertar ni generalizar sin validación.
- **Beta manual:** prueba física y lector de pantalla requieren dispositivo real; se ejecutarán después de agotar implementación.

## Siguiente tarea

Continuar MAN-UX-PARTV-IMG-006 con el cotejo contextual de los cuatro QR y medios dependientes de OEM. Registrar títulos/destino/permiso cuando exista verificación externa; mientras tanto, mantener los QR fuera del manual y avanzar con auditorías editoriales que no requieran esa validación.


## MAN-UX-PARTV-IMG-006E — correlación QR/embeds
- **Estado:** correspondencia local 4/4 completada; validación externa pendiente.
- image10 → video de bomba tradicional; image11 → bomba tipo ignición; image12 → Sleep Mode; image29 → métodos de apagado en motocicletas.
- Los cuatro IDs coinciden con iframes ya existentes en M7. No insertar QR ni duplicar enlaces.
- No se afirma que los videos estén disponibles ni autorizados; verificar con responsable y navegador externo antes de liberar.


## Aclaración de seguridad — MAN-UX-CUT-METHODS-005
- M7 §7.1 contiene contenido fuente previo de Parte IV sobre relé de cinco pines y caso específico L200 2025, con advertencia visible de que no es universal y requiere diagrama OEM/validación técnica. No forma parte de los nuevos métodos Parte V 6.5.1–6.5.5.
- M7 §7.5 es el resumen seguro de Parte V y no incluye pines, colores, ubicaciones ni pasos de corte.
- Se conserva la distinción de alcance; no se cambia el pinout de Parte IV sin tarea separada y validación OEM.

## Cierres adicionales
- MAN-UX-PRESABERES-002: QA PASS; 0 axe violations/incomplete en M1 390/1366.
- MAN-UX-TOOLS-003A: QA global PASS; image13 original con marca de agua continúa excluida y 003B bloqueada.
- MAN-UX-CUT-METHODS-005: resumen seguro de Parte V PASS; procedimientos detallados OEM pendientes.


## MAN-UX-009/010/011 — ampliar evidencia de portada
- Capturas existentes: `index-360.png` y `index-1366.png`; el título se observa centrado y el panel TOC funciona en ambos.
- Se amplía la suite de navegación para incluir viewport tablet 768 px, generando `index-768.png` y repitiendo TOC, menú, búsqueda, enlaces profundos y teclado.
- Estado: ejecución pendiente en el commit que incorpora el viewport 768.


## MAN-UX-012 — cobertura tablet de módulos
- Se amplía el loop productivo M1–M12 en `visual-manual.cjs` a 390, 768 y 1366 px; se abren todos los acordeones y se revisan imágenes, alt, overflow y errores JS.
- Estado: cambio de QA aplicado; run de regresión pendiente.
