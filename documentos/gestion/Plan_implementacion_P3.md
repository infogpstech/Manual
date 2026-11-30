# Plan de implementación P3 — Navegación global y maquetado lateral

## Tarea
MAN-UX-004 — Incorporar tabla de contenido global en panel lateral izquierdo para todos los módulos.

## Alcance funcional
- Sidebar compartido en los diez documentos HTML de módulos.
- Índice agrupado por módulo y tema, generado desde títulos reales de cada página para reducir divergencias entre contenido y navegación.
- Cada destino debe tener un identificador estable; al abrir una ruta con hash se expande el acordeón asociado o se desplaza a la sección directa.
- En escritorio, sidebar persistente y área de lectura flexible.
- En móvil, sidebar oculto por defecto y accesible mediante botón de menú; selección de tema cierra el panel.
- Retirar exclusivamente la lista/tabla de contenido del primer panel del módulo 1. Conservar control de versiones, presaberes y demás contenido.

## Hallazgos de auditoría
- No existe navegación lateral global.
- Módulos 1–5, 7–9 usan botones de acordeón con paneles; módulos 6 y 10 contienen apartados directos sin paneles.
- Los botones no tienen IDs estables y algunos temas directos carecen de destinos.
- main.js solo gestiona acordeones y openSection(id).
- style.css no define estructura de sidebar ni comportamiento móvil.

## Implementación prevista
1. Respaldar exactamente CSS, JS y los diez HTML de módulos.
2. Crear un componente de navegación compartida generado desde los títulos de tema detectados en el documento, con enlaces relativos y hashes estables.
3. Envolver el contenido en una estructura de dos columnas con botón accesible para móvil.
4. Actualizar la inicialización JS: generación del índice, asignación estable de IDs cuando falten, navegación a hash, apertura del acordeón correcto, foco/estado activo y cierre del panel móvil.
5. Retirar la lista de contenido incrustada en módulo 1 sin tocar el control documental ni el texto de presaberes.
6. Añadir estilos de sidebar, lectura, estados activo/hover/foco y responsive, conservando la paleta actual.
7. Comparar con respaldos, ejecutar revisión de código y pruebas estáticas de rutas, hashes, estructura y sintaxis.

## Criterios de aceptación
- Los diez módulos presentan el mismo panel lateral.
- El índice muestra los temas agrupados por módulo y enlaza a la sección real.
- Los destinos funcionan al navegar desde otra página y al recargar un enlace profundo.
- Los acordeones se abren automáticamente al llegar a un tema.
- Las secciones directas de módulos 6 y 10 también son navegables.
- En móvil el menú se puede abrir/cerrar, no cubre permanentemente el contenido y se cierra al elegir un tema.
- No se elimina contenido técnico, imágenes ni controles documentales.
- main permanece intacta.

## Validación
No declarar pruebas de navegador o deployment si no se ejecutan. Registrar limitaciones de verificación visual cuando aplique.


## Registro de ejecución — 2026-11-30
- Se completó la auditoría inicial y se registraron los hallazgos en Auditoría.md.
- Se generaron respaldos íntegros de los diez módulos, CSS y JS en `documentos/gestion/respaldo_MAN-UX-004/`.
- Se implementó la estructura lateral compartida en `modulos/modulo1.html` a `modulo10.html`.
- `assets/js/navigation.js` construye la tabla global a partir de los títulos .accordion reales, crea enlaces profundos por módulo y tema, gestiona el hash y abre automáticamente el panel correspondiente.
- `assets/css/style.css` incorpora el layout de dos columnas y el panel móvil con cierre por selección, clic fuera y tecla Escape.
- Se retiró la lista de temas del módulo 1 y se renombró el primer acordeón como «Control documental y presaberes»; se preservó el control de versiones y el contenido técnico.
- **Validación estática:** los diez archivos presentan exactamente un layout, un sidebar, un control móvil y una región TOC; todos cargan ambos scripts. Módulo 1 ya no contiene el encabezado/lista de tabla de contenido.
- **Limitación:** no se ejecutó navegador real ni despliegue; por tanto, la validación visual, el comportamiento real del fetch entre páginas y los breakpoints deben confirmarse en beta.


## Code Review y verificación posterior
- Se corrigió un error de escape doble en las expresiones regulares del archivo `navigation.js` detectado durante la revisión.
- Se validó la sintaxis del archivo mediante compilación JS y el reconocimiento de rutas de los módulos 1 y 10.
- La validación estática no sustituye la prueba de navegador real. MAN-UX-004 queda implementada y en estado de beta funcional pendiente.
