# Auditoría — MAN-M4-ORDEN-001

- Fecha: 2026-12-10.
- Repositorio: infogpstech/Manual.
- Rama de trabajo: redesign/manual-ux-2026-11-30.
- Rama protegida: main — NO MODIFICAR.
- Archivo productivo en alcance: modulos/modulo4.html.
- HEAD de auditoría: f3f1ebdf46db96cad1a04ca5632d19fbe338c8df.
- Respaldo exacto previo: blob 7b8d8b14d50dddff9e484baa2751b76bf00d4af1; se conserva temporalmente para comparación post-modificación.

## Hallazgos

1. **Duplicación de verificación final.** En M4, líneas 224–268, el checklist contiene pruebas manuales, dispositivo, paneles, inspección visual e higiene. En líneas 270–315, «Verificación final» vuelve a presentar las pruebas manuales y listas casi equivalentes para dispositivo, reinstalación e inspección. Se requiere consolidar en una única lista de aceptación, integrando los requisitos únicos de las listas extensas.
2. **Contenido de seguridad fragmentado.** El acordeón 4.2 (líneas 137–203) desarrolla identificación de cables especiales, coaxial, fibra óptica, conductores comunes, conectores SRS y pares trenzados. Por su función preventiva debe formar parte del apartado de seguridad y precauciones, no aparecer como un bloque aislado entre seguridad e inspección final.
3. **Higiene dentro de un bloque general de seguridad.** El apartado 4.1.8 (líneas 111–135) mezcla limpieza/orden con la prevención de accidentes. Debe constituir una sección principal independiente, después de seguridad y antes de verificación/entrega.
4. **Imágenes sin relación horizontal clara.** Varias figuras de 4.1 aparecen separadas de su explicación; las cuatro imágenes m4_higiene_orden1.png a m4_higiene_orden4.png están insertadas en secuencia entre párrafos, sin composición texto-imagen consistente. Se requiere asociar cada figura con el bloque explicativo pertinente mediante una composición responsiva.
5. **Jerarquía y secuencia.** Los tres acordeones actuales separan un tema de seguridad (cables sensibles) de su contexto y colocan higiene antes de terminar de desarrollar las precauciones. La progresión recomendada es: seguridad y prevención; orden e higiene; verificación y entrega.
6. **Repetición de higiene en la aceptación.** La lista final repite detalles que ya se explican en higiene. En el checklist único debe quedar una confirmación breve de que se completó la sección de orden e higiene, sin duplicar todos sus consejos.

## Decisiones y alcance

- Consolidar los contenidos de los actuales apartados 4.1 y 4.2 en «4.1. Seguridad y prevención», con secuencia: preparación del área y del vehículo; protección personal y vestimenta; precauciones eléctricas y de batería; herramientas y prevención de cortocircuitos; identificación de cables y circuitos sensibles.
- Trasladar el contenido de higiene a «4.2. Orden e higiene», manteniendo las instrucciones durante el trabajo y al finalizarlo.
- Mantener «4.3. Verificación y entrega» con un solo checklist integral, seguido del procedimiento de coordinación con Monitoreo, registro fotográfico y criterio de aceptación.
- Conservar el contenido técnico, advertencias, condiciones, limitaciones, identificadores de imágenes y recursos originales. No eliminar información técnica por conveniencia editorial.
- Presentar imágenes informativas junto al texto relacionado en escritorio y apiladas en móvil; no introducir anchos mínimos ni scroll horizontal.
- Mantener el cambio limitado a M4 y a sus registros de gestión. No modificar M5, CSS compartido, navegación ni main.

## Fuente y normas consultadas

- documentos/gestion/NORMAS_DESARROLLO.md: auditoría, respaldo, conservación de fuente, implementación acotada, comparación, Code Review y changelog obligatorios.
- documentos/gestion/Norma_contextual_contenido.md (CONTEXT-001): reubicar e integrar contenido fuera de contexto, ajustar jerarquía y conservar información.
- README.txt: arquitectura del sitio, módulos HTML independientes, CSS/JS compartidos e imágenes en assets/images.
- documentos/fuentes/manual/manual.html: sección 4.4 «Higiene y Limpieza Durante y Después de la Instalación», página fuente 37; se confirma la importancia de la conducta ordenada durante todo el proceso y la limpieza final. La fuente original y el contenido existente de M4 deben conservar sus instrucciones aplicables.
- No existe documentos/gestion/Normas_repositorio.md ni README.md en esta rama; los archivos presentes son NORMAS_DESARROLLO.md y README.txt. NORMAS_DESARROLLO.md permanece intacto.

## Verificación posterior requerida

- Comparar el HTML modificado con el respaldo exacto y revisar que cada eliminación sea una consolidación de contenido duplicado.
- Verificar que se conserven todas las referencias de imagen existentes en M4.
- Comprobar jerarquía, IDs, acordeones, listas, referencias internas, balance de etiquetas y ausencia de desbordamiento horizontal.
- Ejecutar Code Review y, si el entorno lo permite, validación visual móvil/escritorio. No declarar aprobación visual sin render real.


## Implementación y revisión estática

- Respaldo previo creado antes de editar: `documentos/gestion/respaldos/MAN-M4-ORDEN-001/modulo4.html.bak`, blob original `7b8d8b14d50dddff9e484baa2751b76bf00d4af1`.
- `modulos/modulo4.html`: se reorganizó en tres acordeones principales: 4.1 Seguridad y prevención; 4.2 Orden e higiene; 4.3 Verificación y entrega.
- El contenido de identificación de cables especiales se integró dentro de seguridad. Se conservan coaxial, fibra óptica, cables comunes, conectores amarillos/SRS, pares trenzados, CAN/LIN y precauciones de alta tensión.
- Se consolidaron las listas repetidas de verificación: el checklist único incorpora pruebas manuales, dispositivo y puesta en marcha, recorrido del arnés, reinstalación e inspección de paneles. El apartado de higiene se verifica mediante una confirmación breve que remite a §4.2.
- Se conservaron los pasos de coordinación con Monitoreo, el modelo de mensaje, los requisitos fotográficos de Tracklink y ControlCar, la toma de energía, el corte de motor y la tierra de chasis, así como la protección de datos y el criterio de aceptación.
- Las 22 referencias de imágenes del respaldo se conservan con la misma frecuencia; no se eliminó ni sustituyó ningún recurso. Las cuatro imágenes `m4_higiene_orden1.png`–`m4_higiene_orden4.png` están asociadas a bloques explicativos.
- Se crearon 18 composiciones texto-imagen con CSS específico dentro de M4. En escritorio se presentan en columnas; en móvil se apilan. No se modificó CSS compartido, JavaScript, navegación ni M5.

### Resultados de validación estática

- PASS: un único elemento `main`, un cierre correspondiente, 64 aperturas y 64 cierres de `div`.
- PASS: un bloque `style` correctamente cerrado.
- PASS: tres acordeones principales con la jerarquía 4.1–4.3.
- PASS: IDs únicos.
- PASS: 22 referencias de imagen, todas presentes en el árbol de recursos de la rama.
- PASS: 18 pares de texto e imagen; no hay figuras informativas huérfanas en la estructura nueva.
- PASS: no permanece el encabezado de identificación de voltaje/selección de relé ni los encabezados duplicados de checklist/verificación anterior.
- PASS: comparación multiconjunto de referencias de imagen contra el respaldo: delta vacío.
- Revisión de código estática: sin problemas bloqueantes detectados en la estructura, el alcance o las referencias. La validación no equivale a una revisión de renderizado.

### Limitaciones y pendientes de QA visual

- No se ejecutó el navegador local en esta sesión; por tanto, no se declara aprobación visual en 320–1440 px ni se certifica carga real de imágenes en navegador.
- `scripts/qa/m4-visual-layout.cjs` contiene expectativas heredadas de una estructura anterior de M4 (ensamble, empalmes, terminales, periféricos y 33 imágenes). No es un validador válido para esta nueva organización sin actualizar sus aserciones; no se ejecutó para evitar falsos resultados.
- La inspección gráfica directa de los cuatro archivos de higiene no estuvo disponible mediante el conector de archivos binarios. Se mantuvieron sus recursos, secuencia y textos alternativos neutrales; su correspondencia visual fina debe confirmarse con render.
- No se encontró `documentos/gestion/Normas_repositorio.md`; se aplicaron las normas disponibles y se mantuvo intacto `NORMAS_DESARROLLO.md`.
- La rama `main` no se modificó.
