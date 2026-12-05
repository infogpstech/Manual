# Plan de implementación UX098 — numeración, panel lateral y contenido Word

**Repositorio:** infogpstech/Manual  
**Rama:** redesign/manual-ux-2026-11-30  
**HEAD inicial:** 30cd5639ec02e9e94cfcdb0d519dfa076e7cb5e4  
**Fecha:** 2026-12-02

## Objetivo
Normalizar la numeración jerárquica de los diez módulos, justificar el texto de introducción del panel lateral y completar brechas editoriales confirmadas mediante el cotejo de los siete documentos Word segmentados.

## Fuentes y evidencia
- Normas vigentes: documentos/gestion/NORMAS_DESARROLLO.md y Normas_repositorio.md, leídas íntegramente.
- Arquitectura: README.txt, index.html, assets/css/style.css, assets/js/navigation.js y módulos M1–M10.
- Fuentes: documentos/fuentes/Manual Borrador_parte I.docx a Parte VII.docx; artifact extraído 15596249451, workflow 46871152142. Se inspeccionaron los siete TXT extraídos.
- Registro de tareas, checkpoint, auditoría y changelog revisados. No hay una lista Beta independiente en el árbol del repositorio.

## Fase A — numeración
1. Prefijar los H1 de M1–M10 con su número de módulo (1–10).
2. Numerar los acordeones/secciones según el módulo: M1 1.1–1.2; M2 2.1–2.4; M3 3.1; M4 4.1–4.4; M5 5.1–5.4; M6 6.1–6.7; M7 7.1–7.5; M8 8.1–8.3; M9 9.1–9.2; M10 10.1–10.5.
3. Ajustar encabezados internos que ya usan numeración explícita para subordinarlos a su sección, sin renumerar listas procedimentales.
4. Adaptar el generador del TOC para no duplicar el prefijo del H1; conservar diez grupos, anchors y parejas acordeón/panel.

## Fase B — introducción del panel lateral
- Añadir text-align: justify solo a .portal-sidebar .sidebar-intro p; no modificar estilos globales ni el párrafo de M1.

## Fase C — contenido faltante de Word
- M6: incorporar 6.6 Desinstalación del dispositivo GPS y 6.7 Reactivación del servicio, usando Parte VII §§VIII–IX y resumiendo solo pasos editoriales/administrativos seguros.
- M8: incorporar 8.2 Revisión de fallas del dispositivo y 8.3 Atención de reclamos, usando Parte VII §X en modo no invasivo: síntomas, registro, revisión visual, consulta con monitoreo y derivación autorizada.
- No duplicar checklist postinstalación de M4 ni higiene/limpieza de M6.
- No reproducir instrucciones de corte, pinout/terminales de relé, restauración eléctrica detallada, medición de corriente, pruebas A/B de batería, umbrales, desconexión o reprogramación no autorizada. Esas diferencias de Parte VII siguen sujetas a validación OEM/empresa (UX086/UX087).

## Verificación
- Comparar cada archivo modificado con el SHA/blob de respaldo indicado en Auditoría.md.
- Revisar títulos y numeración M1–M10, duplicación en TOC, cantidad de grupos y enlaces/IDs.
- HTML parser, conteos de acordeón/panel, unicidad de IDs, Node check para navigation.js, verificación CSS y búsquedas de contenido duplicado.
- Code Review estático de alcance, seguridad editorial, regresiones y consistencia.
- Pages build y QA real de navegador/viewport si está disponible; no declarar prueba visual sin navegador.

## Criterios de aceptación
- Diez módulos numerados de 1 a 10.
- Todas las secciones con prefijo del módulo y decimal incremental.
- El TOC muestra un solo prefijo por módulo.
- El párrafo de introducción del sidebar aparece justificado.
- M6 y M8 reciben contenido trazable a Word sin copiar procedimientos técnicos no aprobados.
- Backups comparados, diff acotado, registros incrementales y checkpoint por commit.

## Resultado final y continuidad
- Implementación estática completada en M1–M10, navigation.js y style.css.
- Numeración de módulo/sección homogénea; M6/M8 amplían contenido desde Parte VII; sidebar justificado.
- Commits de implementación: 5b6f42615ec54252c2e2ba3cf1cb0f3221f615db y 2c1d3bdac2b1c9ffb43771d650b95d59042c63eb.
- Code Review estático favorable, sin bloqueantes identificados.
- Pendiente QA real de navegador y cotejo integral de las siete fuentes Word; procedimientos eléctricos detallados siguen sujetos a validación OEM/empresa.

## Avance de cotejo — Parte I
- Se incorpora M1 §1.3 con las siete competencias de Parte I §2.1.
- Se conserva el glosario al final de M10; no se duplica en M1.
- Otras diferencias del contenido introductorio y términos sin fuente localizada continúan en la matriz de trazabilidad y no se alteran sin aprobación editorial/técnica.

## Avance adicional — Parte I
- Añadida M1 §1.3 «Conocimientos y habilidades básicas para la instalación», basada en Parte I §2.1 y resumida en siete competencias.
- Conteo M1 actualizado a tres acordeones/paneles; IDs únicos.
- Se registra MAN-SRC-CONTENT-009 para cotejo granular de Partes II–VI. La cobertura preliminar de títulos no equivale a aprobación integral del contenido técnico.


## Cotejo textual de Partes II–VI — avance 2026-12-02
- **Parte II:** M3 cubre materiales, orden de trabajo, recepción, identificación, inspección y verificación; M5 cubre las herramientas. M2 ya cubre botón de pánico.
- **Parte III:** M3 cubre inspección y preinstalación; M5/M7 describen tipos de cable; M6/M4 cubren higiene; M6 desmontaje; M4/M7 arnés. No duplicar las consideraciones de voltaje/batería que ya aparecen en M3.
- **Parte IV:** M4 cubre empalmes, derivaciones, encintado y terminales; los procedimientos de relé/corte permanecen en M7 y no se amplían.
- **Parte V:** métodos de corte y bloqueo ya tienen representación en M7; no copiar ni ampliar instrucciones de bomba, ignición, arranque o motocicletas sin validación OEM/empresa.
- **Parte VI:** alimentación, ignición y apertura de seguros están en M7; categorías generales de vehículos no aptos en M9. La lista de modelos específicos no se publica hasta validar año, versión, mercado y documentación OEM.
- **Brecha incorporada:** M2 §2.3 se titula «Instalación de Periféricos» y ahora contiene 2.3.1 Botón de pánico, 2.3.2 Antena GPS externa y 2.3.3 Servicio de micrófono. La ampliación se basa en Parte VI §6.10 y evita pinouts genéricos, asignaciones por color y procedimientos no validados.
- **Pendiente:** cotejo de imágenes/tablas mediante el mapa de contexto DOCX y QA visual responsive en navegador real.


## Verificación estática de la ampliación M2 — 2026-12-02
- M2 conserva cuatro acordeones y cuatro paneles; los contenedores `div` están balanceados (47/47).
- La sección 2.3 contiene tres subsecciones 2.3.1–2.3.3; 2.4 CAN/LIN no se renumera ni se altera.
- Verificación global M1–M10: diez H1 con prefijo correcto y todos los acordeones numerados con el prefijo de su módulo; conteos [3,4,1,4,4,7,5,3,2,5].
- No se ha ejecutado navegador real ni se confirma Pages/Actions para el commit actual.


## Resultado de cotejo visual MAN-SRC-CONTENT-009 — Partes II–VI (2026-12-02)
- Se inspeccionó el mapa de 260 referencias de imagen del corpus DOCX (260 OK, 0 relaciones sin resolver) y los medios visuales de Partes II–VI mediante hojas de contacto.
- Conteo II–VI: 202 referencias, 179 medios por nombre, 159 huellas SHA distintas y cuatro grupos de duplicados exactos entre partes.
- Parte II: herramientas y recepción cubiertas en M3/M5; Parte III: inspección y preinstalación cubiertas en M3/M5, con candidatos visuales para M6 aún sujetos a licencia; Parte IV: empalmes/terminales cubiertos en M4 y botón de pánico en M2; Parte V conserva su matriz propia; Parte VI: periféricos en M2 §2.3, pero los recursos de pinout permanecen bloqueados.
- El extractor no reporta bloques de tabla nativa en los TXT de II–VI; las tablas visuales detectadas son imágenes rasterizadas (Parte V image15–16 y Parte VI image24–25). No se recrean ni se trasladan valores a HTML.
- Matriz de detalle: `Matriz_imagenes_Partes_II_III_IV_VI.md`. Registro central: `Auditoría.md`.
- No se añaden assets ni se modifica contenido técnico. Pendientes: derechos, aprobación OEM de diagramas/tablas, verificación de candidatos visuales y QA responsive real.
- La etapa de cotejo contextual visual queda avanzada; MAN-SRC-CONTENT-009 permanece abierta hasta completar validación técnica y de derechos, y hasta revisar los recursos tabulares rasterizados con fuentes oficiales.


## Verificación estructural global — 2026-12-02
- M1–M10 verificados: un H1 por módulo con prefijo correcto; acordeones y paneles emparejados con conteos [3,4,1,4,4,7,5,3,2,5]; div balanceados; IDs únicos; retorno al índice presente.
- `navigation.js` genera diez grupos de TOC y evita duplicar el prefijo del H1. `index.html` incluye sidebar, contenedor de TOC y script de navegación.
- Glosario retirado de M1 y ubicado en M10 §10.4; control documental en §10.5.
- CSS de introducción del sidebar permanece limitado a `.portal-sidebar .sidebar-intro p`.
- No se realiza reordenamiento de módulos. Se deja para decisión editorial la secuencia M4 arnés/conexiones → M5 seguridad/herramientas → M6 desmontaje, porque cambiarla exige renumeración y revisión de enlaces/anchors.
- QA estática PASS. QA visual/navegación real pendiente; no se declara Pages/Actions para los commits recientes.
