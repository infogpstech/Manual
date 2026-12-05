# Plan — MAN-BETA-TESTS-M11-001

- Rama: `redesign/manual-ux-2026-11-30`.
- Base protegida: `main` (NO MODIFICAR).
- Objetivo: asegurar que la lista Beta cubra el contenido vigente de M11 (ST-907), sin exigir pruebas de medios retirados.

## Fase 1 — auditoría del estado vigente
- Historial de `modulos/modulo11.html`: commit `4063dceb7fcea7e2af7fe5077b604acb8c37a153` retiró el visor PDF.
- El HTML vigente no contiene `iframe`, referencias `.pdf` ni enlaces de visor.
- El módulo presenta una única figura local `../assets/images/imagen%20st907_referencia_arnes2.png`, con texto alternativo y pie descriptivos, además de la tabla de pines.

## Fase 2 — reconciliación documental
- Actualizar la lista Beta para probar esa figura real, la tabla de pines, legibilidad y responsive.
- Retirar referencias obsoletas a dos imágenes estáticas y visores PDF embebidos.
- Mantener el resto de pruebas Beta sin cambios.
- **Resultado:** completado el 2026-12-05.

## Fase 3 — QA automatizada disponible
- Responsive: 149 ejecuciones, 0 incidencias, matriz de ocho anchos (run `47527518399`).
- QA visual posterior: run `47541808858` SUCCESS (axe, navegación/teclado y responsive).
- GitHub Pages: run `47542200843` SUCCESS.
- Estas pruebas no acreditan legibilidad física ni interacción real de ampliación en todos los dispositivos.

## Fase 4 — aceptación Beta manual
- [ ] Abrir M11 en navegador real móvil y escritorio.
- [ ] Confirmar carga de la figura del arnés y legibilidad de las referencias ampliadas.
- [ ] Revisar proporción, recorte, alineación, pie y texto alternativo percibido.
- [ ] Revisar tabla de pines y ausencia de overflow del documento.
- [ ] Registrar navegador, dispositivo, resolución, fecha y capturas.
- **Estado:** pendiente. No simular estas comprobaciones con CI.

## Criterio de cierre
La reconciliación documental queda completada. La aceptación Beta manual permanece abierta hasta obtener evidencia de navegador/dispositivo real. No modificar producción sin evidencia de un defecto.


## Reconciliación estática adicional — 2026-12-05
- Se volvió a comprobar el HTML vigente: no contiene referencias `.pdf` ni `iframe`; la figura del arnés `imagen st907_referencia_arnes2.png` mantiene alt y figcaption, y la tabla de pines está presente.
- El binario existe en `assets/images/` (blob `e8e377577aaefe415655c080b823f43d1dadead9`).
- La lista Beta distingue estas verificaciones estáticas de la aceptación en navegador real. No se marca como aprobada la carga visual, ampliación, legibilidad, proporción, tabla en móvil ni ausencia de overflow hasta obtener evidencia de dispositivo.
