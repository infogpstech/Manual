# Auditoría MAN-UX-ACCORDION-AUTONEXT-001 — apertura progresiva de acordeones

- Fecha: 2026-12-05.
- Rama: `redesign/manual-ux-2026-11-30`; HEAD auditado: `e8c903023671374a07e01e852f340e03ebdd8839`.

## Archivos y estado actual

| Archivo | SHA | Hallazgo |
|---|---|---|
| `assets/js/main.js` | `86320c08cb439c053dff8c8008c7a2b435e1d559` | Solo alterna manualmente clase `.active`, atributo `aria-expanded` y visibilidad del panel. No hay avance automático. |
| `assets/js/navigation.js` | `fab8baeb9a876f85f33ad8676973b6a1bedcfcbf` | Gestiona TOC, hash, historial, foco, drawer y enlaces profundos. Debe conservarse su comportamiento. |
| `assets/css/style.css` | `92ea3ae1f91dc11f5332fb890a6c32c83a61618d` | Los paneles usan `overflow: visible`; el desplazamiento ocurre en la página, no en un contenedor interno. |
| `scripts/qa/navigation-manual.cjs` | `ef486ce9b2154f17c2c8f1bf0814e9a63753173f` | Ya prueba TOC, enlaces profundos, hash, historial, teclado, ARIA y viewport; falta prueba del avance automático. |

## Estructura de acordeones

Conteo directo en los doce módulos:

| Módulo | Acordeones | Paneles adyacentes | Anidados |
|---|---:|---:|---:|
| M1 | 4 | 4 | 0 |
| M2 | 4 | 4 | 0 |
| M3 | 1 | 1 | 0 |
| M4 | 5 | 5 | 0 |
| M5 | 4 | 4 | 0 |
| M6 | 7 | 7 | 0 |
| M7 | 5 | 5 | 0 |
| M8 | 4 | 4 | 0 |
| M9 | 3 | 3 | 0 |
| M10 | 5 | 5 | 0 |
| M11 | 3 | 3 | 0 |
| M12 | 19 | 19 | 0 |
| **Total** | **64** | **64** | **0** |

Todos los botones tienen un panel `.panel` adyacente y no hay acordeones anidados. El script principal ya inicializa `aria-expanded` y `aria-controls` en cada botón.

## Riesgos

- Abrir el siguiente panel al hacer clic en el actual sería prematuro y podría expandir contenido que el usuario aún no ha leído.
- El scroll programático de enlaces profundos/hash no debe activar la apertura automática.
- No debe avanzarse al desplazarse hacia arriba ni abrir varios paneles en cascada por un solo gesto.
- Los paneles previos deben permanecer abiertos; no mover el foco ni alterar hash/historial.
- Debe seguir funcionando la apertura/cierre manual, teclado, drawer y navegación lateral.

## Decisión técnica

Implementar el avance en `main.js`, sin reescribir `navigation.js` ni cambiar CSS salvo que las pruebas demuestren una necesidad real. Mantener una referencia al acordeón activo. Activar el siguiente solo cuando:

1. El panel actual esté abierto y el usuario haya realizado un desplazamiento descendente explícito (rueda, gesto táctil o tecla de desplazamiento).
2. El borde inferior del panel se encuentre próximo al final visible del viewport y todavía dentro de la zona visible.
3. No se trate de scroll ascendente ni de desplazamiento programático por hash.

Al avanzar, abrir el siguiente botón de la misma secuencia documental, actualizar `.active` y `aria-expanded`, conservar el panel anterior y no cambiar foco, URL, hash ni historial. Desarmar el avance si el usuario cierra manualmente el panel activo. Evitar cascada mediante un nuevo gesto requerido para cada panel.

## QA requerido

Ampliar `scripts/qa/navigation-manual.cjs` para comprobar en desktop y móvil:
- No apertura al hacer clic ni al cargar un hash.
- Apertura al llegar al final con scroll descendente.
- No apertura al desplazarse hacia arriba.
- Cierre manual y reactivación de un panel distinto.
- Conservación de panel previo, foco, hash, historial y ARIA.
- Teclas PageDown/Space y scroll de rueda; verificar que un solo gesto no abra varios temas.
- Sin excepciones JS en M1–M12.

Estado: auditoría completada; implementación pendiente.


## Implementación preparada — fase 5
- Backup exacto de assets/js/main.js: 86320c08cb439c053dff8c8008c7a2b435e1d559.
- Backup exacto de scripts/qa/navigation-manual.cjs: ef486ce9b2154f17c2c8f1bf0814e9a63753173f.
- Nueva implementación de main.js: blob 581d395838f54f126907b8beee23ee1f98d5afe1.
- QA ampliado: blob 16575dedbcba958de622195913b01f3a254f74bc.
- El avance automático se arma solo con intención de desplazamiento descendente; contempla rueda, touch y PageDown/End/ArrowDown/Space. Se ignora scroll ascendente y scroll programático de hash.
- Se mantiene un acordeón activo, el anterior permanece abierto y se requiere un nuevo gesto para avanzar otra vez. No se altera foco, hash ni historial.
- El click manual, openSection, enlaces locales con hash y navegación atrás/adelante actualizan el acordeón activo.
- QA añade casos para no apertura prematura, avance, no cascada, scroll ascendente, cierre manual, hash y teclado.
- Estado: implementación preparada; Code Review y QA pendientes.


## Corrección tras primera ejecución QA
- Run visual: 47485332914; job navegación 145565554624 falló en la prueba de autoavance tras hash directo (timeout al esperar apertura del segundo panel). Los casos de apertura manual previos alcanzaron el test; HTML5/JS/CSS finalizaron SUCCESS.
- Causa raíz: navigation.js genera los IDs sintéticos tema-mN-X durante su carga asíncrona. main.js ejecutaba activateFromHash antes de que existiera el ID en el DOM y dejaba activeAccordion sin referencia.
- Corrección: programar una segunda sincronización con requestAnimationFrame(activateFromHash), que se ejecuta tras los callbacks DOMContentLoaded y la asignación de IDs por navigation.js. navigation.js permanece intacto.
- Backup exacto de main.js previo a esta corrección: 581d395838f54f126907b8beee23ee1f98d5afe1. Nuevo blob main.js: e983d990f11afa7cbe75bfa4bbb6f64e5bc88c55.
- QA rerun pendiente; no cerrar hasta que navegación, responsive y axe terminen.


## Cierre Code Review y QA — fase 5
- Code Review favorable. El fix de sincronización es una sola línea adicional: segunda llamada requestAnimationFrame(activateFromHash) después de la sincronización inicial. navigation.js y CSS permanecen intactos.
- Backup original main.js: 86320c08cb439c053dff8c8008c7a2b435e1d559; backup previo al fix: 581d395838f54f126907b8beee23ee1f98d5afe1. Backup QA navigation-manual.cjs: ef486ce9b2154f17c2c8f1bf0814e9a63753173f.
- Primera QA run 47485332914 detectó un timeout en hash directo; causa raíz: IDs dinámicos generados por navigation.js después de DOMContentLoaded. Corregido sin modificar navigation.js.
- QA final run 47485788240: SUCCESS; HTML5 154 mensajes informativos, 0 errores; node --check main/navigation/image-layout PASS; CSS tinycss2 0 errores. Se registran advertencias externas de deprecación en Actions/Node, no atribuibles al cambio.
- QA visual run 47485788227: SUCCESS. Navegación/teclado 213/213 PASS; responsive 136 ejecuciones, 0 incidencias; axe 26 escaneos, 0 violaciones y 0 críticas/serias (REVIEW por incomplete).
- Sin cambios en hash/history, menú lateral, foco, paneles anteriores o navegación manual. No se ejecutó despliegue Pages.
- **Resultado:** MAN-UX-ACCORDION-AUTONEXT-001 COMPLETADO.
