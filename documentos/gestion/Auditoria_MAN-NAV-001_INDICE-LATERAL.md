# Auditoría y plan de corrección — MAN-NAV-001

## Alcance
Investigar la regresión del índice de contenidos del panel lateral, con énfasis en los cambios recientes de M3. Rama exclusiva: `redesign/manual-ux-2026-11-30`. Rama protegida `main`: no modificar.

## Estado y respaldos previos
- HEAD verificado al iniciar: `b9c2ca0fdda861300e633b6e7ac7eaecfdc65ae6`.
- `assets/js/main.js`: blob previo `4be023a978254f4b0e8b0b6b6dd73dcd76efd3ae`.
- `assets/js/navigation.js`: blob previo `13305b7f5dda6f91ffcbec4395d4f2109a66bac2`.
- `assets/css/style.css`: blob previo `b8187d691c058d5a66ed10a11e4c361c6622385e`.
- Los blobs SHA identifican versiones inmutables de Git y permiten comparar exactamente los archivos originales; no se versionan copias temporales.

## Hallazgos

### MAN-NAV-001-A — condición de inicialización M3 no coincide con la URL
- Archivo: `assets/js/main.js`, línea 3.
- Código observado: `/modulo3\\.html$/i` dentro de una expresión regular literal.
- Evidencia: el archivo base en `30f02df1b90f7fd6e43e475f5193aeefb084797b` no contenía esta condición; fue introducida en la modificación posterior de `main.js` (+45 líneas).
- Causa: en una expresión regular literal, la secuencia doble `\\.` busca una barra invertida seguida de cualquier carácter; no reconoce la ruta real `/modulos/modulo3.html`. La condición siempre resulta falsa para la ruta normal del módulo.
- Dependencias: `#m1_inspeccion_de_vehiculo`, encabezados `h2[id^='m3-']`, creación de acordeones por `main.js` y construcción del índice M3 en `assets/js/navigation.js` (bloque `loadTOC`, líneas 507–554).
- Impacto: no se ejecuta la transformación de encabezados M3 en acordeones. El índice lateral pierde los subtemas M3 que dependen de esos acordeones; el contenido permanece en el HTML, pero no se incorpora a la estructura navegable prevista.

### MAN-NAV-001-B — expresión de ruta global revisada y descartada como causa
- Archivo: `assets/js/navigation.js`, línea 5.
- La expresión `/modulo(\\d+)\\.html$/i` en el texto devuelto por GitHub representa la expresión JavaScript válida `/modulo(\d+)\.html$/i`; identifica correctamente las rutas `moduloN.html`.
- No modificar esta expresión ni cambiar las rutas de carga sin evidencia adicional.

### MAN-NAV-001-C — CSS del panel lateral
- Archivo: `assets/css/style.css`, reglas `.manual-sidebar` y media query de 850 px.
- En escritorio el panel se muestra en la cuadrícula; en móvil se oculta hasta que el usuario activa `.is-open`. No se encontró una regla global que oculte el panel en escritorio.
- No se modifica CSS en esta corrección.

## Plan de implementación
1. Corregir únicamente la expresión regular de M3 en `assets/js/main.js` a `/modulo3\.html$/i`.
2. Conservar intactos la lógica de acordeones, la generación del índice y el resto de módulos.
3. Verificar por comparación con el blob de respaldo que el diff contenga solo la corrección prevista.
4. Comprobar la coincidencia de la ruta real `/modulos/modulo3.html` con la expresión corregida y la no coincidencia con la expresión defectuosa.
5. Revisar sintaxis y dependencias del archivo. La validación visual/interactiva real en Chromium no está disponible mediante las herramientas de esta sesión; no declararla ejecutada.
6. Actualizar `CHANGESLOGS.md`, este registro, el registro maestro y `checkpoint.md` con commit y limitaciones.

## Criterios de aceptación
- La condición reconoce `/modulos/modulo3.html` y `/modulos/modulo3.html?...` no forma parte de pathname.
- Se ejecuta la inicialización de las subsecciones M3.
- El índice lateral vuelve a incluir los subtemas M3 derivados de acordeones/encabezados.
- No hay cambios en `main`, CSS ni rutas de navegación.
- Diff limitado y respaldado por SHA.

## Evidencia y límites
Auditoría estática de HTML M3, `main.js`, `navigation.js`, CSS compartido, README.txt y normas del repositorio. El README.md solicitado no existe; el registro BLK-003 ya documenta que la fuente disponible es README.txt. No se encontró `Lista_pruebas_Beta.md` ni `Pruebas_Beta.md` en las rutas consultadas. No se ejecutó navegador ni prueba responsive.


## MAN-NAV-REG-001 — revisión del índice lateral tras cambios M3 (2026-12-08)

- Evidencia: Chromium run `48126781714`, artifact `qa-navigation-manual-427`, ID `16196833934`; 228/233 comprobaciones PASS.
- Los cinco fallos se reducen a dos causas de QA, no a una regresión de carga general:
  1. El sub-TOC M3 contiene 14 encabezados etiquetados y dos acordeones (16 enlaces). La aserción heredada esperaba 13 encabezados/15 enlaces y tamaño de IDs 12; los encabezados adicionales proceden de la sección de preinstalación y están presentes en el HTML fuente.
  2. La prueba de reapertura leía el foco inmediatamente después de que `openMenu()` programara el foco mediante `requestAnimationFrame`; no esperaba que el TOC terminara de cargar ni que el buscador quedara habilitado. Se observó el enlace activo visible y el href correcto.
- El resto de navegación, deep links, retorno al índice, teclado, búsqueda y drawer pasó en las resoluciones probadas.
- Corrección de QA: derivar el número esperado de encabezados del HTML fuente + dos acordeones; comprobar unicidad sobre todos los enlaces; esperar TOC listo y foco del buscador antes de medir la reapertura.
- No se modifica `navigation.js` ni el comportamiento productivo. Repetir Chromium antes de cerrar el hallazgo.


## Re-test MAN-NAV-REG-001 — PASS

- Run `48128022647`; artifact `qa-navigation-manual-428`, ID `16199090413`.
- Resultado: 233/233 comprobaciones PASS; cero incidencias.
- El sub-TOC M3 se valida con 14 encabezados fuente y dos acordeones; la prueba de reapertura espera TOC listo y foco del buscador.
- No se modificó `assets/js/navigation.js`; solo se actualizaron las aserciones y sincronización de la prueba.
