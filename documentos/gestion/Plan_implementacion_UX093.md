# Plan UX093 — auditoría visual y seguridad de medios Parte V

**Tarea:** MAN-SRC-011-P-MEDIA  
**Fase:** P0 — auditoría de procedimientos de apagado remoto y medios  
**Rama:** `redesign/manual-ux-2026-11-30`  
**Commit base:** `5792aaa6214a238a2cd687a38a5aa23c7a9f8627`

## Fuentes
- Artifact 15602995648; ZIP SHA-256 `a0a66e1644477cd272bea430ed4e591263d592e7c645402b8115e5c8051e34a4`.
- Texto extraído Parte V; SHA-256 `c57d5d12f2c518ebcd81b22a4cfdac38b5e0ce51f724d59e03cf46d2831aaabe`.
- 31 medios en `Manual Borrador_parte V.docx_media/`.
- M7 blob `622e043025055337ba38c38b72907c027f60ba12`, líneas 357–362.

## Alcance y método
Inspección visual individual en contacto de 31 medios; lectura de §§6.5.1–6.5.5; cotejo de las familias Push Start, relé, bomba, ignición, BCM, arranque y motocicletas contra las advertencias existentes en M7. No se implementan cambios.

## Hallazgos
- 31 medios distribuidos entre Push Start, diagramas de relé, fusibles/fusileras, arneses/interiores, QR, iconos/indicadores y motocicletas.
- Parte V incluye procedimientos de apagado remoto con corte o señal directa que pueden detener el motor o impedir el arranque; la aplicación depende de modelo/año/versión/mercado y arquitectura.
- M7 línea 361 instruye cortar un cable sospechoso e intentar arrancar. No es un método general seguro y no queda validado por la fuente o imágenes.
- Diagramas de relé y fusibles son específicos; no universalizar terminales, circuitos ni colores.
- QR decodificados previamente, pero contenido actual, título, disponibilidad y derechos no verificados.
- Procedencia/licencia de las demás imágenes no queda demostrada en la evidencia revisada.

## Decisión y restricciones
- No integrar recursos gráficos ni enlaces en la web hasta verificar correspondencia, derechos y autorización.
- No editar instrucciones de corte, relé, bomba, BCM, Push Start, CDI, fusibles o Kill Switch sin ficha OEM por vehículo y aprobación técnica.
- Mantener el hallazgo de M7 como P0 abierto. No sustituirlo con otra prueba invasiva.
- No tratar build Pages ni inspección estática como validación eléctrica o de navegador.

## Verificaciones
- Inspección visual: 31/31 medios.
- Texto fuente: §§6.5.1–6.5.5 cotejados.
- M7: línea 361 confirmada.
- Sin cambios HTML/CSS/JS/assets; Code Review funcional y pruebas eléctricas no aplican.

## Pendientes
Documentación OEM por modelo/año/versión/mercado; aprobación técnica; validación de contenido y derechos de QR; licencias de imágenes; revisión de correspondencia de cada imagen con su contexto antes de integración.

## Resultado
Auditoría visual y documental completada para los medios de Parte V. No se publica contenido ni se modifica código. El bloqueo P0 de seguridad y las dependencias OEM/derechos continúan abiertos.
