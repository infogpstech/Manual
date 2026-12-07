# Auditoría QA visual y funcional — Manual

- **ID:** MAN-QA-VISUAL-FUNCIONAL-002
- **Estado:** ABIERTA — auditoría en curso; primer hallazgo confirmado en navegación.
- **Inicio:** 2026-12-07.
- **Rama:** `redesign/manual-ux-2026-11-30`.
- **Alcance:** auditoría manual del manual web frente al manual fuente consolidado en PDF y sus siete documentos DOCX.
- **Restricción:** no modificar HTML, CSS, JavaScript ni recursos productivos durante esta etapa.

## 1. Regla de vigencia

Este documento inicia una auditoría desde cero. Los informes anteriores fueron retirados por instrucción expresa del responsable y no constituyen evidencia vigente. No copiar hallazgos, estados, conteos, conclusiones ni prioridades anteriores sin verificarlos directamente contra el código y las fuentes actuales.

Los registros de tareas y checkpoints se conservan como historial de trabajo, pero sus referencias a auditorías anteriores no son evidencia técnica actual.

## 2. Fuentes de comparación

- PDF consolidado: `documentos/fuentes/Manual Borrador.pdf`.
- Siete DOCX: `Manual Borrador_parte I.docx` a `Manual Borrador_parte VII.docx`, dentro de `documentos/fuentes/`.
- Manual web actual: módulos, navegación, estilos, scripts y recursos presentes en la rama durante cada inspección.

Los siete DOCX representan partes de un mismo manual. No confundir los manuales complementarios de equipos con las siete partes del manual principal.

## 3. Criterios obligatorios

### 3.1 Identificación de elementos
- Distinguir iconos de fotografías, imágenes editoriales, diagramas e infografías.
- Check Engine y EPC deben tratarse como iconos de tablero y conservar la apariencia de la fuente.
- Lock y Unlock deben representarse como iconos independientes cuando así aparezcan en el contexto fuente.
- Distinguir el triángulo de nota importante del triángulo de advertencia: función, color, tamaño y ubicación.
- Mantener las infografías con su tamaño editorial actual y presentación coherente con las dimensiones de la Orden de Instalación y la Orden de Trabajo.
- Distinguir imágenes de referencia, formularios, Orden de Instalación y Orden de Trabajo; comparar contenido, proporción, escala, recorte y legibilidad.

### 3.2 Imágenes y recortes
- Calcular el tamaño adecuado de fotografías, diagramas e imágenes de referencia según su presentación visible en PDF/DOCX.
- No usar las dimensiones del raster extraído como sustituto del tamaño visible en el documento.
- Detectar imágenes cuyo marco de Word recorta parte del recurso original.
- Comprobar que la web conserve el recorte y contexto que realmente ve el lector en la fuente.
- Identificar imágenes desproporcionadas, estiradas, comprimidas, demasiado grandes o pequeñas.

### 3.3 Estructura y navegación
- Contrastar los temas y subtemas del panel lateral con los bloques reales de contenido.
- Verificar que cada subtema importante tenga representación y destino coherentes.
- Comprobar que los acordeones no agrupen indebidamente subtemas que el panel lateral presenta como secciones separadas.
- Revisar especialmente “Recepción y preparación para la instalación”: la jerarquía lateral debe coincidir con la estructura real del módulo.

### 3.4 Funcionamiento y animaciones
- Comprobar apertura automática de acordeones según el contexto de navegación, evitando clics innecesarios.
- Verificar enlaces profundos, navegación entre temas y sincronización del panel lateral.
- Confirmar que el panel lateral conserve una posición útil y estable en el tema consultado.
- Inspeccionar transiciones, animaciones, estados activos y comportamiento al desplazarse.
- Comprobar que no existan saltos, cierres inesperados, superposiciones ni contenido inaccesible.

### 3.5 Responsive
- Revisar móvil como prioridad y también escritorio.
- Comprobar proporciones, márgenes, alineación, legibilidad, desbordamiento horizontal y adaptación de tablas, formularios, órdenes e infografías.
- Registrar viewport, navegador y módulo de cada observación.

## 4. Procedimiento

1. Confirmar el commit inspeccionado.
2. Revisar la fuente de la sección cotejada.
3. Abrir el módulo web correspondiente y comparar secuencia, texto, elementos visuales y comportamiento.
4. Clasificar cada elemento como conforme, discrepancia confirmada o pendiente de evidencia.
5. Registrar ubicación exacta, evidencia fuente, evidencia web, impacto y corrección requerida.
6. No convertir hipótesis en hallazgos confirmados.
7. No modificar código ni recursos durante esta fase.
8. Mantener todos los hallazgos exclusivamente en este documento.

## 5. Registro de hallazgos

No hay hallazgos registrados todavía. Usar esta estructura:

### QA-VIS-XXX — [título breve]
- **Módulo/sección:**
- **Prioridad:** bloqueante / alta / media / baja.
- **Estado:** pendiente de evidencia / confirmado / conforme / resuelto en auditoría.
- **Fuente:** documento, parte, página/sección, figura o formulario.
- **Web:** archivo, selector/componente, ubicación o interacción.
- **Viewport/navegador:**
- **Evidencia observada:**
- **Impacto:**
- **Corrección requerida:**
- **Dependencias o dudas:**

## 6. Cobertura

| Área | Estado |
|---|---|
| Parte I | Pendiente |
| Parte II | Pendiente |
| Parte III | Pendiente |
| Parte IV | Pendiente |
| Parte V | Pendiente |
| Parte VI | Pendiente |
| Parte VII | Pendiente |
| Iconos y triángulos | Pendiente |
| Infografías, imágenes y recortes | Pendiente |
| Formularios y órdenes | Pendiente |
| Panel lateral y jerarquía | Pendiente |
| Acordeones y apertura contextual | Pendiente |
| Animaciones y navegación | Pendiente |
| Responsive móvil/escritorio | Pendiente |

## 7. Cierre

La auditoría solo podrá cerrarse cuando las siete partes hayan sido cotejadas y cada discrepancia esté registrada, resuelta o marcada explícitamente como pendiente con su motivo. La implementación posterior utilizará exclusivamente los hallazgos confirmados de este documento.

## 8. Aclaración obligatoria del responsable: portada, introducción, índice y glosario

Esta aclaración prevalece al evaluar la estructura editorial y evita registrar como defectos elementos que están dispuestos intencionalmente:

- La portada permanece como página inicial independiente en `index.html`.
- La introducción tiene dos accesos/representaciones complementarias: una síntesis y enlace en el panel lateral de la portada, y el contenido introductorio completo al comienzo de M1, inmediatamente después de la portada.
- La tabla de contenido del PDF no debe reproducirse como una página del manual web. En la web, la navegación se sustituye por el panel lateral, que debe mantener su propia jerarquía de módulos y subtemas.
- El panel lateral debe indicar y conservar la ubicación actual del usuario tanto al navegar mediante enlaces como al desplazarse manualmente por el contenido.
- El glosario se ubica al final de los módulos. Esa posición es correcta y no debe registrarse como omisión, desorden ni error de estructura.
- La auditoría debe distinguir la organización editorial del PDF de la navegación propia de la aplicación web. No exigir una copia literal de la tabla de contenido ni de la paginación del PDF.

## 9. Inspección estructural inicial: portada, introducción y M1

- `index.html` líneas 21–34: el contenido principal contiene la portada; no se reproduce una página de tabla de contenido del PDF.
- `index.html` líneas 12–19: el panel lateral contiene una síntesis de introducción, el enlace «Leer introducción» y el contenedor de navegación dinámica por módulos.
- `modulos/modulo1.html` líneas 19–34: M1 comienza con «1. Introducción» y el bloque «Propósito del manual», después de la portada independiente.
- `modulos/modulo1.html` líneas 315–345 y continuación: «1.4. Glosario de términos operativos» aparece como último acordeón/contenido de M1.
- `assets/js/navigation.js` construye el panel a partir de los encabezados y subtemas de los módulos (líneas 355–418). La estructura examinada es compatible con la navegación lateral solicitada.
- Resultado de esta comprobación de estructura: conforme preliminar; falta el cotejo visual directo con PDF/DOCX y la prueba de navegador en móvil/escritorio.

### QA-VIS-001 — El estado activo del panel lateral no sigue el desplazamiento manual

- **Módulo/sección:** navegación global; M1 como primer módulo inspeccionado.
- **Prioridad:** media.
- **Estado:** confirmado por inspección estática; prueba de navegador pendiente.
- **Fuente:** requisito de navegación indicado por el responsable y criterio 3.3 de esta auditoría.
- **Web:** `assets/js/navigation.js`, función `updateActiveLink()` líneas 175–179; eventos de actualización líneas 442–443.
- **Viewport/navegador:** inspección estática; no se ejecutó navegador en esta pasada.
- **Evidencia observada:** la función elimina el estado `aria-current` y solo lo asigna al enlace cuyo fragmento coincide con `location.hash`. Sus invocaciones globales están asociadas a `hashchange` y `popstate`; no se encontró un listener de desplazamiento ni un `IntersectionObserver` que sincronice la sección visible al hacer scroll manual.
- **Impacto:** al desplazarse por el contenido sin cambiar el hash, el panel puede conservar un enlace anterior o no señalar la sección visible.
- **Corrección requerida:** en la fase de implementación, sincronizar el enlace activo con la sección realmente visible, sin romper enlaces profundos, navegación por hash, apertura de acordeones ni comportamiento móvil. No implementar durante esta auditoría.
- **Dependencias o dudas:** comprobar en navegador la reproducción del estado y definir umbral/orden de prioridad cuando dos secciones estén simultáneamente visibles.

## 10. Próximo paso de auditoría

Completar el cotejo visual y estructural de M1 contra `documentos/fuentes/Manual Borrador.pdf` y `documentos/fuentes/Manual Borrador_parte I.docx`, incluyendo secuencia, texto, figuras, dimensiones relativas, recortes y contexto. Después continuar con M2 y las siguientes partes en orden. La conformidad preliminar de la portada/introducción/glosario no equivale al cierre de paridad de contenido.
