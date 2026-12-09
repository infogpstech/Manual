# Checkpoint — 2026-12-09

- **Repositorio:** `infogpstech/Manual`
- **Rama de trabajo:** `redesign/manual-ux-2026-11-30`
- **Rama base protegida:** `main` — NO MODIFICAR.
- **HEAD de partida de implementación:** `34010c8e2f696082a31b2d2ce4aae5a006b92d73`.
- **Norma permanente:** CONTEXT-001 en `documentos/gestion/Norma_contextual_contenido.md`. Cuando se detecte contenido fuera de su tema contextual, debe reubicarse e integrarse en la explicación correspondiente, corregir jerarquía/numeración y registrarse; no modificar `NORMAS_DESARROLLO.md`.
- **Tarea:** MAN-M2-CONTEXT-001 — completar contenido de modelos GPS y corregir presentación de imágenes de generaciones anteriores.
- **Fuentes cotejadas:** `documentos/fuentes/manual/manual.html`, páginas 9–10; contenido actual de `modulos/modulo2.html`; imagen compuesta y recurso GMT100.
- **Cambio textual:** se integró la introducción «II - Modelos de GPS y sus funciones», selección por arquitectura eléctrica y requerimientos del servicio, síntesis de capacidades y sus detalles con el contenido existente. Se conserva la explicación de localización, telemetría, sensores, control, seguridad y audio.
- **Jerarquía:** 1. Clasificación y capacidades; 1.1. Unidades descontinuadas y reemplazo técnico; 1.2. Protocolo ante unidades obsoletas; 2. Unidades actualmente en uso.
- **Cambio gráfico:** imagen 1 se presenta completa y adaptable al ancho disponible, sin recorte ni desbordamiento horizontal. Se retira imagen 2 porque duplica el GMT100 ya incluido en la imagen compuesta 1.
- **Respaldo previo:** `modulos/modulo2.html` blob `f116cd096ed3a88038644889e9a2a0575f162099`; `assets/css/style.css` blob `7bb0e5e433bfb3fc6867d4282649c020e577577d`.
- **Validación:** se verificaron encabezados, capacidades solicitadas, secuencia, unicidad de la imagen 1, ausencia de referencia a imagen 2 y reglas CSS responsive. Diff limitado a módulo 2, CSS de la galería inicial, recurso duplicado y registros. Revisión visual en navegador pendiente.
- **Estado:** implementación aplicada; validación estática aprobada; sin aprobación visual.

- **Commits de la tarea:** auditoría y CONTEXT-001 `34010c8e2f696082a31b2d2ce4aae5a006b92d73`; implementación `567205a320cd2d324a3b9f9960eb4a0daa869a3f`; corrección de checkpoint `b149b97d47b69cf2ed38a37687cdac3e3f59bce3`; ajuste de jerarquía/ancho `27a30451f2a2c87be153c241dcfbb22cfd8d62fe`.
- **HEAD de cierre consultado:** `c52b882b8a272d3d788f6045c99609b8ba6e2fff`.
- **Revisión final:** referencias de imágenes comparadas antes/después; solo se retiró la referencia duplicada solicitada. La imagen 2 ya no existe en el árbol. CSS con llaves balanceadas; jerarquía y presencia de capacidades verificadas. No se ejecutaron pruebas locales ni revisión visual de navegador.

