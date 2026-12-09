# MAN-M3-IGNITION-FLOW-001 — rediseño visual del procedimiento de encendido

- Fecha de inicio: 2026-12-09.
- Rama: `redesign/manual-ux-2026-11-30`; base protegida: `main` (NO MODIFICAR).
- Alcance: Módulo 3, sección 3.1.7 «Procedimiento de encendido y verificación inicial», en `modulos/modulo3.html` y `assets/css/style.css`.
- Requisito principal: representar el procedimiento como un flujo visual secuencial, comprensible de arriba hacia abajo, con etapas numeradas, conectores y asociación inmediata entre cada instrucción y sus imágenes.
- Requisito de medios: mantener proporciones originales; imágenes compuestas deben disponer de ancho suficiente y no compartir una celda reducida con fotografías individuales. La composición de giro de llave/testigos debe ocupar una fila amplia; Smart Key debe mostrarse como referencia independiente y legible.
- Responsive: flujo vertical en móvil y escritorio; imágenes dobles con separación y tamaño legible; sin desbordamiento horizontal.
- Conservación: no modificar botones, acordeones, panel lateral, texto técnico aprobado de Smart Key ni recursos originales.
- Verificación: revisar HTML/CSS, orden de pasos, referencias de imágenes, accesibilidad básica, reglas responsive y diff contra respaldos. La comparación visual renderizada debe declararse solo si existe captura/evidencia real.
- Implementación: flujo vertical numerado con conectores, medios asociados a cada etapa, comparativa automática/manual en dos columnas y composición llave/testigos en una fila amplia; Smart Key en figura independiente.
- QA estático PASS: cuatro pasos presentes y ordenados; 7 referencias gráficas originales conservadas una vez cada una; lista y figuras balanceadas; CSS con llaves balanceadas; reglas de medios acotadas al flujo; en móvil, las alternativas de transmisión se apilan para mantener legibilidad.
- Integridad PASS: tres acordeones y panel lateral preservados; el texto Smart Key y el diagrama de posiciones permanecen.
- QA de navegador/captura no ejecutado: no se dispone en esta sesión de una herramienta de renderizado verificable. No se declara PASS visual.
- Estado: IMPLEMENTACIÓN Y QA ESTÁTICO COMPLETADOS; pendiente únicamente inspección renderizada si se habilita un entorno de navegador.


## MAN-M3-IGNITION-FLOW-002 — altura uniforme de imágenes (2026-12-09)
- Solicitud: la imagen compuesta `m3_giro_llave_y_testigos.webp` debe tener la misma altura visible que las demás imágenes del diagrama de flujo.
- Ajuste: todas las imágenes dentro de `.m3-ignition-flow .procedure-step__media` reciben altura fija de 180 px, ancho automático, límite de ancho del contenedor y `object-fit:contain`. Así la imagen compuesta conserva su proporción y comparte altura con las demás, sin recortarse ni deformarse.
- El marco de la composición mantiene el ancho ampliado; Smart Key conserva su figura independiente.
- Estado: ajuste CSS aplicado; QA estático pendiente.
