# Auditoría MAN-UX-TEST-087 — validador formal HTML5

Fecha: 2026-12-04  
Rama: `redesign/manual-ux-2026-11-30`  
HEAD auditado: `4936665f4973bfb09b3a90b2bd98f9438f8f5816`

## Estado previo
- El análisis con `lxml/libxml2` (recover=False) reportó cero errores de parseo en index y M1–M10, pero no es un validador HTML5 de conformidad.
- El inventario estático actual index+M1–M12 está limpio: 219 referencias locales, 23 hashes válidos, cero IDs duplicados, cero imágenes sin alt y cero botones sin type.
- No hay `package.json` ni validador HTML5 configurado en el repositorio.
- GitHub Actions Chromium está disponible como entorno remoto autorizado; no se debe intentar eludir la restricción del navegador local.

## Hallazgo
La aceptación UX013-A sigue incompleta porque falta una comprobación formal HTML5 que identifique errores y advertencias por archivo/línea. Los parsers tolerantes no sustituyen conformidad.

## Alcance autorizado
- Añadir un workflow independiente que ejecute Nu HTML Checker (`vnu.jar`) sobre `index.html` y M1–M12.
- Descargar el validador de forma temporal en el runner; no añadir dependencias al sitio ni modificar HTML/CSS/JS productivo.
- Guardar el informe JSON como artifact aunque el validador detecte errores.
- Repetir `node --check` para los tres scripts productivos y parseo CSS `tinycss2` en el mismo runner, identificándolos como pruebas sintácticas.
- Registrar conteo, severidad, archivo/línea y estado del job.

## Riesgos
- La versión más reciente de Nu HTML Checker puede reportar errores heredados del HTML existente; no corregir automáticamente sin clasificación y tarea atómica.
- No confundir warnings del checker con errores bloqueantes ni parsers sintácticos con validación de conformidad.


## Integración CI del validador (2026-12-04)
- Se añade `.github/workflows/qa-html5-manual.yml`: Nu HTML Checker temporal, HTML index+M1–M12, CSS asociado, reporte JSON y artifact aunque existan hallazgos.
- El workflow repite `node --check` en los tres scripts y `tinycss2` sobre `style.css`; los resultados se distinguen de conformidad HTML5.
- Sin cambios de HTML/CSS/JS productivo ni dependencias persistentes. Ejecución CI pendiente.
