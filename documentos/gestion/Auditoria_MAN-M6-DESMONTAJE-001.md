# Auditoría — MAN-M6-DESMONTAJE-001

- Fecha: 2026-12-26.
- Repositorio: `infogpstech/Manual`; rama: `redesign/manual-ux-2026-11-30`.
- Fuente oficial: `documentos/fuentes/Manual Borrador.pdf`, SHA `2fb4f9e24421a53108803d5e1a4c140c560a8def`, tamaño 13,957,866 bytes. Se procesaron las páginas impresas 38–39 y sus objetos de imagen incrustados.
- Alcance: reorganización del módulo 6, separación de fotografías compuestas y consolidación de desinstalación/reactivación en el módulo 9.

## Hallazgos
1. La página 38 contiene «VII. Instalación → 1. Desarme de paneles de plásticos»: técnicas de desmontaje, herramientas plásticas e identificación de clips y tornillos ocultos.
2. La página 39 desarrolla aplicación de fuerza uniforme, desconexión cuidadosa de conexiones eléctricas y retiro/almacenamiento de piezas.
3. Objetos fuente: 382 (herramientas, 652×419), 383 (detalle de borde/pestaña, 716×478), 385 (secuencia de tres fotografías, 1218×298), 386 (conectores, 545×311) y 387 (secuencia de tres fotografías, 757×194).
4. Las imágenes web `m2_prevencion_de_corto_circuito_13.png` y `_16.png` contenían tres fotografías cada una. Se retiraron sus referencias de M6 y se generaron seis SVG individuales mediante recorte de las fotografías incrustadas en los objetos 385 y 387. No se recrearon las fotografías.
5. Los compuestos originales permanecen en el repositorio como fuentes. Los nuevos recursos individuales se guardan en `assets/images`.
6. M6 tenía contenido de desinstalación/reactivación duplicado: M9 ya dispone de §§9.4 y 9.5. Se integraron en M9 los detalles únicos de M6: límites de las pruebas posteriores (sin prueba de corte, desconexión de batería ni conducción), confirmación de elegibilidad y datos de cliente/vehículo, y condición excepcional para usar una unidad nueva.
7. Las referencias `m2_prevencion_de_corto_circuito_11.png` a `_16.png` no aparecen en los HTML de M1–M5.

## Cambios
- `modulos/modulo6.html`: reorganizado en preparación, herramientas, identificación de puntos de acceso/fijación, procedimiento de desmontaje, precauciones, reinstalación y limpieza.
- `modulos/modulo9.html`: consolidados los detalles únicos en 9.4 y 9.5.
- `assets/css/style.css`: bloque responsivo para mostrar fotografías individuales en tres columnas de escritorio y una columna en móvil. Sin cambios de JavaScript.
- Nuevos recursos: `m6_desmontaje_panel_01.svg` a `_03.svg` y `m6_desmontaje_tablero_01.svg` a `_03.svg`.
- Changelog y checkpoint actualizados.

## Respaldos y verificación
Se generaron blobs de respaldo exactos de los cinco archivos existentes modificados. Los SHA de respaldo coinciden con los blobs originales:
- `modulos/modulo6.html`: `044c67fd1ddae629994b54047ba2a32c814222f8`.
- `modulos/modulo9.html`: `51e7cb7d50b00f9190b1f1c328993dd870948016`.
- `assets/css/style.css`: `cfe118aaa907a1a1bde17b46d3c1d8df0e648fcc`.
- `CHANGESLOGS.md`: `252048b7a92d88bcc3da81164835e09e412b641f`.
- `documentos/gestion/Checkpoint.md`: `bc144c59e0a6ac331ca58b7bc7a8a2ac75db8d68`.
No se creó rama de respaldo ni se modificó `main`.
- Seis referencias nuevas únicas; M6 no referencia los compuestos 13/16 ni conserva secciones duplicadas de desinstalación/reactivación.
- M9 conserva 9.4 y 9.5 con detalles adicionales integrados.
- CSS con llaves balanceadas; sin JavaScript nuevo.
- QA visual en navegador real pendiente. Los recortes se cotejaron con los objetos fuente del PDF; falta verificar el render final de los SVG en navegador.

Resultado de revisión estática: sin incidencias bloqueantes conocidas en alcance, referencias, estructura HTML y CSS. No se declara aprobado el QA visual de navegador hasta comprobar el render real.

## Verificación complementaria de continuidad — 2026-12-26
- Rama de trabajo revisada: `redesign/manual-ux-2026-11-30`. La rama `main` no se modificó.
- El PDF fuente existe en `documentos/Manual Borrador.pdf` y `documentos/fuentes/Manual Borrador.pdf`; ambos paths comparten el blob SHA `2fb4f9e24421a53108803d5e1a4c140c560a8def` y tamaño 13,957,866 bytes.
- Los seis SVG nuevos existen en `assets/images` y contienen una raíz SVG con imagen raster incrustada. Las diez referencias de imagen de M6 son únicas y todos los recursos están presentes en el árbol.
- M6 no referencia las composiciones `_13.png` ni `_16.png` y ya no contiene secciones de desinstalación/reactivación. Las referencias antiguas `_11.png` a `_16.png` no se utilizan en M1–M5.
- **Pendiente de cierre:** QA visual en navegador real, en escritorio y móvil, para verificar carga y encuadre de los seis SVG, proporción de figuras, tres columnas en escritorio/una en móvil y visualización completa de los acordeones. No se declara aprobado sin esa comprobación.
- La implementación y las comprobaciones estáticas quedan completadas; el cierre definitivo depende únicamente del QA visual indicado.
- Respaldo exacto previo de esta auditoría: blob `332127e8002c34d0d39701971346632e65c28526`; no se agregó al árbol de trabajo.
