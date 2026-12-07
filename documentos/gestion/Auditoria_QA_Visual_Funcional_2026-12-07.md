# Auditoría QA visual y funcional — Manual

- **ID:** MAN-QA-VISUAL-FUNCIONAL-002
- **Estado:** ABIERTA — auditoría nueva; sin hallazgos evaluados todavía.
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