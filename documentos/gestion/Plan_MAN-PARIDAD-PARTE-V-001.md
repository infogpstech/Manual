# Plan MAN-PARIDAD-PARTE-V-001 — triage de Parte V

1. Verificar el SHA Git de `Manual Borrador_parte V.docx` y el artefacto de paridad que sirve como índice.
2. Revisar los 24 bloques `POSIBLE_OMISION` uno por uno frente a M1/M2/M3/M4/M7.
3. Contrastar los bloques de prueba eléctrica, bomba de combustible, Push Start, BCM y motocicletas con los procedimientos y restricciones vigentes.
4. Revisar las imágenes fuente asociadas a candidatos sin equivalencia visual y confirmar contexto/duplicados antes de integrarlas.
5. Convertir solo omisiones confirmadas en tareas atómicas; bloquear cualquier asignación de relé o prueba sin contexto OEM suficiente.
6. Actualizar auditoría, tarea, Beta, changelog y checkpoint; ejecutar revisión focalizada y continuar con la siguiente brecha.

**Estado:** triage iniciado; sin cambios de contenido en módulos.


## Medio visual image28
- Extraer `word/media/image28.png` del DOCX Parte V, verificando SHA-256, tamaño y contexto OOXML del párrafo 246.
- Inspeccionar la fotografía y comparar con los assets actuales de M7; integrar solo si no existe equivalencia y su contexto está confirmado.


## Resultado de image28
- [x] Extraer el PNG original y verificar tamaño/SHA-256.
- [x] Inspeccionar la fotografía y comparar con los recursos de M7.
- [x] Confirmar equivalencia visual con `m7_moto_kill_switch_arnes.png`; no duplicar.


## Revisión del HTML y decisión sobre image28 — 2026-12-07

- Se confirmó cobertura existente en M7 para el pulso negativo de motocicleta, con alcance limitado al esquema ilustrado.
- Se contrastaron los apartados Push Start, bomba, fusilera, continuidad, recorrido por estribo, Sleep Mode, nomenclatura de ignición y verificación final.
- image28 fue inspeccionada: coincide visualmente con la imagen Yamaha WR155 ya publicada en M7; se mantiene una sola copia.
- No se confirmó una omisión textual nueva en esta pasada; no se modifica HTML ni assets.
- Próximo: cotejar texto fuente exacto de los bloques abiertos y completar la clasificación de los 24 candidatos.



## Cierre del lote POSIBLE_OMISION
- [x] Cotejar los 24 textos candidatos contra los módulos destino.
- [x] Clasificar bloques 52–54, 81–82, 88, 97, 104, 105, 108 y 112.
- [x] Confirmar equivalencia visual image28 con el recurso Yamaha WR155 existente; no duplicar.
- [x] Retener instrucciones genéricas de corte/selección de circuito y fuentes informales que no sustituyen documentación OEM.
- **Resultado:** no se confirma omisión textual que requiera modificar HTML en este lote.
- **Siguiente:** revisar los 70 candidatos REVISAR_PARAFRASIS por lotes, priorizando posibles pérdidas de matiz, condición o secuencia operativa.


## Primer lote REVISAR_PARAFRASIS (bloques 2–64)
- [x] Contrastar bloques 2–15 de Push Start con M7 §7.5 y sus figuras.
- [x] Contrastar bloques 19, 21–23 y 29 sobre bomba con la localización documental y criterios de selección de M7.
- [x] Contrastar bloques 31, 33, 35–48 y 50 con los tres patrones de alimentación descritos en M7.
- [x] Resolver bloque 56: M7 distingue intervalo general 30 s–4 min y caso de relé 30 s–3 min.
- [x] Revisar bloques 60–61 y 64; se conserva el criterio OEM y no se generalizan cortes ni fuentes externas.
- [ ] Continuar con el siguiente lote de candidatos REVISAR_PARAFRASIS.



## Segundo lote REVISAR_PARAFRASIS
- [x] Contrastar bloques 65–76 sobre acceso a fusilera, elección fusible/relé y bobina.
- [x] Contrastar bloques 80–92 sobre BCM y bloqueo de arranque, incluyendo límites de los ejemplos y configuraciones de relé.
- [x] Contrastar bloques 95–110 sobre Kill Switch, acceso al arnés y motocicletas.
- [x] Contrastar bloques 114–124 sobre Shock, CDI, AC y EFI.
- **Resultado:** 70/70 candidatos REVISAR_PARAFRASIS revisados en dos lotes; no se identifica una omisión que requiera cambio HTML.
- **Siguiente:** cotejar los 28 candidatos PROBABLEMENTE_PRESENTE.



## Cierre de triage textual
- [x] Revisar 24/24 POSIBLE_OMISION.
- [x] Revisar 70/70 REVISAR_PARAFRASIS en dos lotes.
- [x] Revisar 28/28 PROBABLEMENTE_PRESENTE y confirmar su correspondencia con títulos, secciones y contenido de M1/M2/M3/M4/M7.
- [x] Confirmar 2 bloques EXACTO como coincidencias directas en el inventario de paridad.
- **Resultado:** 124/124 bloques clasificados; no se identifica una omisión textual adicional que requiera modificación HTML en Parte V.
- **Siguiente:** revisar la matriz visual de Parte V y los medios aún retenidos por procedencia, identificación de modelo o correspondencia contextual; no integrar figuras excluidas o sin respaldo OEM.


## Revisión visual Parte V — resultado de reconciliación
- [x] Inspeccionar 31 medios originales del artefacto selectivo.
- [x] Cruzar SHA-256 y tamaños con el inventario y manifiesto de assets.
- [x] Verificar referencias HTML M7 y límites por modelo en pies/textos.
- [x] Decodificar image29 y confirmar que apunta al video de motocicletas ya enlazado.
- [x] Revisar CSS `.m7-source-figure` para proporción, ancho y altura.
- [ ] Resolver image5: marca de agua ManualsLib y referencia activa en M7; obtener procedencia/derechos o determinar la acción documentada.
- [ ] Confirmar identidad binaria por SHA de image20/21/30 contra los assets actuales (la coincidencia disponible es por tamaño/contexto).
- [ ] Beta visual de M7 en móvil/escritorio y escaneo del QR desde dispositivo real.


## Corrección de estado — image6
- [x] Verificar referencia HTML existente: M7 línea 550 usa `m7_bomba_fusible_referencia_caja.png`.
- [x] Confirmar tamaño y SHA-256 de fuente contra el inventario.
- [x] Confirmar posición entre image5 e image7.
- No se requiere implementación adicional; no duplicar la figura.


## Cierre de reconciliación visual Parte V
- [x] Verificar los 31 medios fuente con el contexto OOXML.
- [x] Confirmar assets exactos y equivalencias visuales, incluyendo image20/21/30 por SHA-256.
- [x] Confirmar image5/6/7 y image17 referenciadas correctamente en M7 con las limitaciones de modelo que corresponden.
- [x] Confirmar image13 en ambos contextos fuente y M7.
- [x] Decodificar image29 y confirmar el video de motocicletas ya enlazado.
- [x] Revisar CSS estático `.m7-source-figure` para proporción y adaptación.
- **Resultado:** 31/31 medios reconciliados; no se requieren cambios productivos en este lote.
- [ ] Beta visual móvil/escritorio y escaneo físico del QR.
