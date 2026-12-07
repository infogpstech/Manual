# Auditoría MAN-PARIDAD-PARTE-V-001 — triage de posibles omisiones

- Fecha: 2026-12-07.
- Fuente: `Manual Borrador_parte V.docx`, blob Git a verificar antes de cualquier modificación de contenido.
- Evidencia inicial: `word_html_parity.tsv`, artefacto `fuentes-texto-trazabilidad`, run `47815186048`.
- Destinos candidatos: M1, M2, M3, M4 y M7.
- Inventario: 124 bloques; 24 clasificados `POSIBLE_OMISION`, 70 `REVISAR_PARAFRASIS`, 28 `PROBABLEMENTE_PRESENTE` y 2 `EXACTO`.

## Alcance de esta fase
Revisar primero los 24 candidatos `POSIBLE_OMISION`, comparar con el HTML actual y registrar si están cubiertos, omitidos, duplicados, obsoletos o deben bloquearse por riesgo o falta de contexto. No migrar instrucciones de prueba que puedan detener el motor durante la marcha ni conexiones genéricas sin diagrama específico.

## Candidatos POSIBLE_OMISION

| Bloque | Módulo | Tema fuente resumido | Estado inicial |
|---:|---|---|---|
| 6 | M7 | Efecto de mantener activa la señal negativa de apagado | Pendiente de contraste puntual |
| 16 | M4 | Push Start no aplicable a todos los vehículos; alternativas | Contraste con variabilidad y alternativas ya documentadas |
| 18 | M4 | Corte de alimentación de bomba y límites de aplicación | M7 contiene restricciones para turbodiésel/LPG; confirmar alcance |
| 24 | M7 | Tiempo de apagado al interrumpir bomba (30 s–3 min) | Cubierto en M7 con intervalo orientativo y advertencia de no activar en marcha |
| 26 | M3 | Localización de líneas del relé de bomba | Contrastar con M7 y documentación OEM |
| 27 | M4 | Acceso posterior a la fusilera | Contrastar con ubicaciones y acceso descritos en M4 |
| 28 | M7 | Continuidad con fusible/relé retirado | Pendiente; no migrar sin condición de circuito desenergizado y procedimiento OEM |
| 30 | M7 | Seguimiento del conductor por estribos | Contrastar con ubicación de cableado en estribos documentada en M4 |
| 52–53 | M2/M3 | Verificación de conductores durante cierre/desbloqueo | Pendiente de contraste con el método vigente de señales de seguros |
| 54 | M4 | Testigo EPC tras corte de bomba | Cubierto en M7; confirmar enlace a solución de problemas |
| 58 | M7 | Restricciones de bomba en turbodiésel y LPG | Cubierto en M7 |
| 62 | M7 | Nomenclatura de fusibles/relés de ignición | Cubierto en M7 con variantes de nomenclatura |
| 68–69 | M7 | Ubicación del conductor y elección entre fusible/relé | Contrastar con procedimiento actual; evitar elección genérica |
| 77 | M3 | Acceso a conductores detrás de la fusilera | Pendiente de contraste M3/M4 |
| 81–82 | M4 | Consulta de fuentes técnicas y advertencia de testigos/códigos BCM | Pendiente de contraste y de mantener límites de diagnóstico |
| 88 | M1 | Cualquiera de las líneas puede impedir el arranque | No generalizar; requiere identificación de circuito y arquitectura exacta |
| 97 | M3 | Corte después de verificar comportamiento | Contrastar con restricciones vigentes de seguridad |
| 104 | M4 | Verificación final antes de intervenir | Contrastar con procedimiento vigente |
| 105 | M7 | Fotografía de seguimiento del conductor Kill Switch hacia ECU | Revisar paridad visual del medio fuente |
| 108 | M7 | Acceso a cableado en motocicletas de alta cilindrada | Cubierto en M7 con accesos y desmontaje condicionados |
| 112 | M4 | Alternativas para motocicletas de sistemas básicos | Contrastar con sección de motocicletas y señal Shock |

## Hallazgos preliminares de seguridad
- M7 ya contiene restricciones para el corte de bomba en turbodiésel/LPG, el intervalo orientativo de apagado y la advertencia de no activar el corte mientras el vehículo está en movimiento.
- M7 documenta nomenclaturas de fusibles/relés y la necesidad de confirmar circuitos con diagrama OEM; no se debe asumir que todo vehículo utiliza un relé independiente.
- La continuidad en fusibles/relés y cualquier prueba que implique aplicar señales al circuito requieren contraste con el procedimiento OEM y condición eléctrica segura. No se migrarán pruebas de corte con el motor en marcha.
- El bloque 88 no se debe publicar como regla general: la capacidad de impedir el arranque depende del circuito exacto y de la arquitectura del vehículo.

**Estado:** auditoría iniciada; revisión individual de candidatos y medios visuales pendiente.


## Hallazgo visual asociado al candidato 105 — 2026-12-07
- Contexto OOXML de Parte V, párrafo 246: `word/media/image28.png`.
- Contexto: fotografía relacionada con la localización de la salida del botón Kill Switch en el arnés principal de una Yamaha WR155.
- Tamaño: 2,529,195 bytes; SHA-256: `7b4845b4cb94de29db418f375cda3a29e48f4889fd1bbab9b62b76cb1d6b059f`.
- El texto de M7 ya describe localizar la salida y seguir su recorrido hacia CDI/ECU, pero la correspondencia visual de image28 y su posible equivalencia con los recursos actuales aún no se ha inspeccionado.
- Acción: extracción selectiva e inspección visual antes de decidir integración; no insertar hasta confirmar original, contexto y duplicados.


## Inspección visual de image28 — 2026-12-07
- Artefacto selectivo run `47829359578`, artifact ID `16064445803`; extracción de `word/media/image28.png` completada con tamaño 2,529,195 bytes y SHA-256 `7b4845b4cb94de29db418f375cda3a29e48f4889fd1bbab9b62b76cb1d6b059f`.
- La imagen muestra una Yamaha WR155 con la zona del arnés señalada y una ampliación de los conductores/conectores.
- Comparación visual con `assets/images/m7_moto_kill_switch_arnes.png`: coincide la misma composición, motocicleta, recuadro y ampliación del arnés. La imagen ya está integrada en M7 con alt y pie específico Yamaha WR155.
- **Decisión:** equivalente visual existente; no duplicar ni insertar un segundo archivo.
- El texto de M7 ya indica verificar el recorrido hacia CDI/ECU, calibre y función mediante diagrama, y no identificar por color.
