# Plan de implementación P1 — Manual Digital

## Alcance
- Normalizar los documentos de gestión y reglas internas.
- Auditar portal, CSS, JS, módulos y fuentes documentales.
- Actualizar portal y estilos compartidos dentro del alcance visual.
- Mejorar títulos y navegación sin reescribir contenido técnico no cotejado con la fuente.
- Dejar las verificaciones de despliegue y cotejo visual de fuentes para beta.

## Hallazgos
- Portal: tarjetas con CSS inline, color/sombra azul, títulos numéricos genéricos.
- CSS: falta consistencia sobria, navegación compacta y manejo responsive específico de imágenes y módulos.
- JS: accordion básico sin estado accesible/aria.
- Documentos fuente: PDF pesado; no se pudo verificar visualmente su contenido mediante la sesión de conector.

## Pasos
1. Crear documentación normativa, tareas, auditoría, plan y checkpoints.
2. Crear respaldo lógico mediante revisión del SHA y contenido de cada archivo previo; comparar los cambios contra la versión base.
3. Rediseñar portal y CSS centralizado.
4. Ajustar navegación, títulos, imágenes, QR y enlaces cuando el cotejo fuente permita identificar destinos fiables.
5. CodeReview y pruebas estáticas de HTML/CSS/JS y enlaces.
6. Registrar resultados, pendientes beta y checkpoint final.

## Criterios de aceptación
- No alterar `main`; trabajar en rama dedicada.
- CSS centralizado, sin bloques duplicados ni estilos inline de presentación en portal.
- Interfaz compacta, tonalidad neutral, contraste y navegación móvil.
- Los enlaces y anchors deben validarse; fuente PDF y videos requieren revisión beta.
- Registrar limitaciones y pruebas sin declarar verificaciones no realizadas.

## Propuesta preliminar de arquitectura P2 — Organización del repositorio
> La migración no debe ejecutarse hasta verificar el árbol real, dependencias y configuración de publicación. Los nombres siguientes son una propuesta.

```
/
├── index.html                 # portal (raíz si lo requiere el hosting)
├── assets/
│   ├── css/                   # estilos
│   ├── js/                    # scripts
│   ├── images/                 # imágenes y logos
│   └── media/                  # recursos multimedia
├── modulos/                   # HTML de temas
├── presentaciones/             # material complementario
├── documentos/
│   ├── fuentes/                # PDFs y referencias
│   └── gestion/                # normas, tareas, auditoría, changelog, planes/checkpoints
└── README.md                   # guía del repositorio
```

### Reglas de migración
1. Mantener en raíz archivos exigidos por plataforma o configuración, justificando excepciones.
2. Clasificar antes de mover; no borrar ni consolidar activos sin trazabilidad.
3. Elaborar matriz origen → destino y lista de archivos que contienen referencias.
4. Actualizar HTML (href/src), CSS (url/import), JS, descargas, anchors, navegación, multimedia y configuración.
5. Revisar rutas relativas según ubicación y evitar duplicación.
6. No cambiar contenido técnico como efecto incidental.
7. Ejecutar pruebas de enlaces/rutas, revisión estructural y beta; comprobar ruta base.
8. Migrar por lotes con checkpoint reversible y preservar archivos.
9. Ajustar README y mantenimiento a la estructura final.



## MAN-UX-010 — Ajuste editorial y compacto de portada (2026-11-30)
### Requisitos
- Control inicial rotulado únicamente «Contenido», con icono de tres líneas horizontales (hamburger) y padding compacto.
- Título de portada centrado, dispuesto en dos líneas: «Manual de capacitación» / «Técnica».
- Eliminar «Guía de capacitación», «Manual de formación técnica» y la leyenda «Vehículos de referencia para la capacitación técnica».
- Subtítulo bajo el título: «Manual de Capacitación de técnico instalador de sistemas GPS».
### Plan de revisión
1. Respaldo exacto de index.html y style.css.
2. Ajustar marcado semántico de la portada, icono (SVG inline accesible) y textos.
3. Estilos compactos para botón, jerarquía y título centrado en dos líneas; adaptar a móvil.
4. Revisión estática de textos removidos, etiqueta, icono, contraste, estructura y responsive CSS.
5. Code review y comparación con respaldo; registrar limitaciones de prueba visual real.
6. Actualizar auditoría, tarea, changelog y checkpoint.


## Cierre visual MAN-UX-010 — 2026-12-05
- Artifact `qa-navigation-manual-207.zip`, run 47526513791, ID 15935029682: capturas index-360/768/1366 verifican botón «Contenido» compacto con icono hamburger, título en dos líneas centradas, subtítulo correcto y ausencia de textos antiguos.
- Navegación/teclado 230/230 PASS; HTML5 47526513685 SUCCESS; CSS 47526513718 SUCCESS; Pages 47526513015 SUCCESS.
- **Estado:** completada para implementación y validación visual/funcional automatizada. Beta física permanece independiente.


## Cierre QA MAN-UX-010/011 — 2026-12-05
- Capturas 360/768/1366 verifican portada compacta, CTA «Contenido», título de dos líneas centradas y subtítulo correcto.
- Navegación 230/230; responsive 136/136 sin incidencias; HTML5/CSS SUCCESS; axe sin violaciones ni hallazgos críticos/serios (REVIEW por incomplete); Pages SUCCESS.
- Beta física/manual permanece como seguimiento independiente.
