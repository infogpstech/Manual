# Plan UX037 — checklist único de verificación post instalación

**Tarea:** MAN-UX-EDT-142  
**Checkpoint:** MAN-CP-UX-AUD-149  
**Rama:** redesign/manual-ux-2026-11-30  
**Commit base:** c27be2dcf99386a7b709f9122b955d5e83c129ed

## Fuente y ubicación
Parte VII, sección 8.8 «Verificación Post Instalación». Ubicación propuesta: dentro de M4 sección 20 «Estándares de Calidad y Protocolo de Entrega», después del bloque «Fotos de Certificación».

## Respaldo
`modulos/modulo4.html` blob SHA `cb10dc735cd2bd3e010e082a5e8247b8af39cf01`.

## Alcance
Incorporar los cinco bloques fuente: (1) pruebas manuales; (2) dispositivo y componentes; (3) reinstalación de paneles; (4) inspección visual de paneles; (5) herramientas y limpieza. Mantener todos los puntos de verificación y su carácter condicional «cuando aplique».

## Exclusiones
No añadir métodos de prueba, valores eléctricos, pinouts, pasos de relés, procedimientos de diagnóstico ni requisitos nuevos. No repetir el checklist en M3, M6 o M8. M6 conserva la explicación completa de higiene/limpieza; M8 mantiene diagnóstico; M3 mantiene registro documental. No modificar CSS, JS, imágenes, IDs ni navegación.

## Verificación
Comparar con el respaldo; verificar cinco bloques y todos los puntos de origen; IDs únicos y balance de etiquetas; Code Review de duplicación y trazabilidad; GitHub Pages y navegador real cuando el entorno lo permita.


## Resultado de implementación — MAN-CP-UX-AUD-150
El checklist de Parte VII §8.8 quedó incorporado una sola vez en M4 sección 20, después de «Fotos de Certificación». Incluye cinco bloques y 27 puntos. No se replicó en M3, M6 ni M8. M6 mantiene su desarrollo de higiene/limpieza; M8 mantiene diagnóstico; M3 conserva registro documental.

**Respaldo:** blob original M4 cb10dc735cd2bd3e010e082a5e8247b8af39cf01. **Comparación inversa:** PASS al retirar el bloque agregado. **Revisión estática:** 8 IDs, 0 duplicados, 0 desbalances de etiquetas; 5 headings y 27 items. Sin cambios CSS/JS/medios/navegación.

**Estado:** implementación y revisión estática completadas; GitHub Pages y prueba real responsive/teclado pendientes.


## Verificación GitHub Pages — MAN-CP-UX-AUD-151
GitHub Actions run 46740883106 concluyó `success` para el commit de código 3a3ad3205a936cd668036052b94b1f65ab3fb787, que contiene el checklist 8.8 y las ampliaciones M3/M4. Prueba real responsive/teclado en navegador pendiente.
