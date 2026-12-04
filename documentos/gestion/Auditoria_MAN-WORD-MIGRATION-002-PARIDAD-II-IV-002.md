# Auditoría de paridad — MAN-WORD-MIGRATION-002 partes II–IV (cierre de cobertura)

- Fecha: 2026-12-04.
- Rama: `redesign/manual-ux-2026-11-30`; base protegida `main` sin cambios.
- HEAD de producto revisado: `fe26a71faddaa2991a3c9b04745f6dfd9aaabc1d`.
- Fuentes: artefacto `fuentes-texto-trazabilidad`, run 47254852055; TXT de Manual Borrador partes II, III y IV; HTML M2–M7.
- Alcance: confirmar dónde quedó integrado el contenido de cada bloque y distinguir omisiones reales de contenido trasladado o excluido deliberadamente por seguridad/compatibilidad.

## Parte II — herramientas y protocolo
- **Herramientas:** desarmadores, cúter, pelacables y remachadora integrados en M5. El párrafo de desarmador plano/clips ya fue corregido: plano solo para tapas/puntos diseñados; clips y molduras con herramienta plástica.
- **Prevención con cúter:** orientación de la hoja opuesta al cuerpo y al cableado interno integrada en M5.
- **Pelacables:** preservación de filamentos y evitar herramientas improvisadas/cortes excesivos integrados.
- **Remachadora:** compatibilidad de cavidad/terminal, verificación del crimpeado, fallas por contacto, calor, caída de voltaje, vibración y protección frente a humedad/corrosión integradas.
- **Preparación logística, materiales, OT y Tracklink:** contenidos trasladados al flujo de recepción/preparación de M3. No duplicar en M5.
- Resultado: no se confirma omisión material dentro del alcance revisado.

## Parte III — recepción e inspección
- Inspección interior, parabrisas, tapizados/asientos, herramientas y repuesto, inspección exterior/carrocería, comunicación al cliente, contacto, firma e inicio del procedimiento tienen cobertura en M3.
- La inspección de asientos contempla limpieza/estado, movimiento y ajuste; no se limita a una comprobación visual superficial.
- Los detalles preinstalación eléctrica y de alimentación se distribuyen en M4; las restricciones sobre señales y sistemas del vehículo se mantienen en M4/M7.
- Resultado: no se confirma omisión material en los bloques revisados.

## Parte IV — arnés, terminales, botón de pánico y cableado
- **2.9 relé en motocicletas:** sección M4 dedicada al caso de pulso negativo, con alcance limitado a modelos compatibles, exigencia de diagrama específico y advertencia de no intervenir CDI/ECU/bobina ni sistemas críticos sin validación.
- **3 empalmes:** Wester Short y derivaciones tipo T están integrados en M4; el Wester Short se relaciona expresamente con extensión del arnés y conexión del pulsador.
- **4 encintado:** protección individual de empalmes y agrupación/organización del arnés tienen cobertura en M4.
- **5 terminales remachables:** sección M4 `4.3 Uso de Terminales Remachables`; incluye selección compatible, crimpeado, terminales de chasis y batería y recomendación de conexión sin desconectar la terminal de batería/chasis cuando sea posible.
- **5.5 botón de pánico:** integrado en M2 `2.3.1 Botón de pánico`; también se menciona en preparación del arnés M4 y en la lista de materiales de M3. No duplicar el bloque completo en M4.
- **6 identificación de cables / ignición:** M7 `7.5 Métodos de Apagado Remoto: Criterios y Restricciones` conserva criterios generales y restricciones. No se trasladan los pasos operativos de corte, prueba de conductor o conexiones por colores/pines de la fuente, pues dependen de arquitectura y modelo y podrían convertirse en instrucciones universales peligrosas. M7 advierte no intervenir señales Push Start sin diagrama OEM y procedimiento validado; no inferir función por color.
- Resultado: el contenido general tiene cobertura. Las instrucciones específicas de corte, cable blanco/café y puentes de terminales no deben añadirse sin documentación OEM y autorización técnica.

## QA del cambio M4 y semántica M3
- Commit M4 `9c374db1742e09a9b8fa2dcd8e485c520cf1e4c6`: tres suites Chromium SUCCESS y Pages SUCCESS (runs 47323089607 y 47323087868).
- Informe axe: 0 violaciones; 0 hallazgos críticos/serios/moderados/menores. Se inspeccionaron los incomplete: M3 tenía `aria-label` sobre `div` sin rol; se corrigió añadiendo `role="group"` en commit `fe26a71faddaa2991a3c9b04745f6dfd9aaabc1d`.
- Incomplete restantes: M2 captions y M8/M10/M12 celdas de tablas donde el fondo no se pudo determinar por superposición/scroll; las verificaciones explícitas de contraste no encontraron ratios inferiores a 4.5:1. M7 tiene iframes externos marcados `frame-tested` incomplete; poseen títulos descriptivos y no pueden auditarse desde el documento padre.
- QA del commit `fe26a71faddaa2991a3c9b04745f6dfd9aaabc1d` posterior a la corrección semántica M3: pendiente de completar al momento de esta auditoría.

## Decisión
- Cerrar la revisión de cobertura de partes II–IV sin introducir duplicados.
- No añadir el procedimiento específico de corte/ignición de Parte IV a M7 sin validación OEM.
- Siguiente bloque: QA del commit M3 y revisión manual de Beta de la recepción/inspección M3 en móvil y escritorio; documentar evidencias sin cambiar procedimientos técnicos.
