# Plan por fases — MAN-SOURCE-MIGRATION-NO-PDF-003

Fecha: 2026-12-03  
Repositorio: `infogpstech/Manual`  
Rama: `redesign/manual-ux-2026-11-30`  
Base protegida: `main` (NO MODIFICAR).

## Objetivo
Eliminar los visores PDF de la experiencia del manual y trasladar el contenido textual, tablas, diagramas y fotografías de los PDF/DOCX al HTML del manual. Las fuentes originales se conservan en `documentos/fuentes/` solo como material de referencia; el lector debe poder consultar el contenido sin abrir un PDF.

## Fases

### Fase 0 — Auditoría y trazabilidad
- [x] Leer las dos normas obligatorias.
- [x] Leer README, checkpoint, tareas, planes, auditorías y Beta disponibles.
- [x] Verificar rama y HEAD.
- [x] Inventariar ST-907 y Dashcam DOCX/PDF.
- [x] Registrar los hallazgos y restricciones técnicas.
- [ ] Confirmar hashes y fecha del artefacto de extracción contra HEAD actual.

### Fase 1 — ST-907: retirar visor PDF de M11
- [ ] Respaldar `modulos/modulo11.html` y los estilos afectados.
- [ ] Comparar las dos páginas del PDF con los medios extraídos del DOCX.
- [ ] Incorporar en `assets/images/` los recursos estáticos definitivos de unidad/arnés y orden de trabajo, con fidelidad visual y resolución suficiente.
- [ ] Reemplazar los dos `iframe` por imágenes HTML con texto alternativo contextual, pies y dimensiones responsivas.
- [ ] Retirar los enlaces que abren el PDF desde el contenido del manual.
- [ ] Mantener el archivo PDF fuente en `documentos/fuentes/`, sin incrustarlo ni ofrecerlo como sustituto del contenido.
- [ ] Code Review, prueba de carga de imágenes, responsive 360/390/768/1366, navegación y axe.
- [ ] Actualizar Pruebas_Beta_Manual.md: confirmar imágenes, zoom accesible y ausencia de visor.

### Fase 2 — Dashcam JC371: módulo web completo
- [ ] Crear respaldo de los archivos de navegación/índice que se modifiquen.
- [ ] Cotejar el texto del DOCX con el PDF de 15 páginas y la extracción de 34 medios.
- [ ] Crear el módulo Dashcam después de M11, integrarlo a índice, navegación, búsqueda y paginación.
- [ ] Migrar las secciones de descripción, LED, componentes, avisos, preparación, diagramas, instalación, cámaras adicionales, pruebas, operación y registro SIM/IMEI.
- [ ] Colocar cada imagen junto al paso o apartado al que pertenece, respetando orden, proporción, legibilidad y pie/alt.
- [ ] No instalar ni describir como parte del servicio el botón SOS ni el relé de apagado remoto.
- [ ] No fijar ubicación final de la unidad hasta resolver la discrepancia inferior central vs superior central detrás del retrovisor. Mantener la condición en el módulo y en el registro de tareas.
- [ ] Excluir OBD2 como estándar; citarlo únicamente como variante en algunos modelos, si se conserva el contexto de la fuente.
- [ ] Code Review y QA responsive, navegación, teclado, axe, rutas y carga de medios.

### Fase 3 — Paridad de los siete Word del manual general
- [ ] Ejecutar extracción y confirmar hashes de las siete partes.
- [ ] Revisar todos los párrafos, listas, tablas, advertencias, pies y medios frente a M1–M12.
- [ ] Clasificar cada bloque como presente, parcial, omisión confirmada, ambiguo/contradictorio, específico de modelo, obsoleto o no aplicable.
- [ ] Migrar omisiones verificadas por lotes pequeños, sin duplicar contenido.
- [ ] Mantener registro de fuente, parte, sección/página, módulo destino y respaldo por lote.
- [ ] No generalizar pinouts ni procedimientos de corte dependientes del modelo.

### Fase 4 — Auditoría visual global
- [ ] Comparar inventario de medios, hashes, referencias HTML y capturas.
- [ ] Revisar todos los grupos M1–M12, incluyendo secuencias y pares de testigos.
- [ ] Confirmar que no falten imágenes de fuente y que ninguna quede asociada a una sección incorrecta.
- [ ] Corregir imágenes faltantes, duplicadas, borrosas, desproporcionadas o con recortes que eliminen información.
- [ ] Capturas y mediciones a 360/390/768/1366 px; cero overflow horizontal del documento.

### Fase 5 — Validación y cierre
- [ ] Ejecutar pruebas de contenido, responsive, navegación/teclado, axe, enlaces, imágenes y consola.
- [ ] Ejecutar GitHub Actions y revisar artefactos/capturas.
- [ ] Revisar visualmente el sitio desplegado.
- [ ] Actualizar tareas, auditoría, changelog, checkpoint y Beta.
- [ ] Cerrar solo con evidencia de cobertura y pruebas PASS.

## Criterios de aceptación
- Ningún módulo contiene visor PDF ni depende de un iframe PDF para mostrar información.
- Todo el contenido aplicable de los documentos fuente está integrado como texto, tablas y medios web.
- Las imágenes se muestran en el contexto correcto, conservan su apariencia y se pueden ampliar sin desbordar la página.
- La ubicación controvertida JC371 no se presenta como definitiva hasta validación.
- No hay regresiones en navegación, accesibilidad ni responsive.
- `main` permanece intacta.
