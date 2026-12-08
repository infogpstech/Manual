# Registro de tareas activas — continuación 60

## MAN-CORR-B02 — restituir glosario y terminología fuente M1

- **Fecha:** 2026-12-07.
- **Fase:** 2 — M1: contenido y trazabilidad didáctica.
- **Prioridad:** media.
- **Rama:** redesign/manual-ux-2026-11-30.
- **Base protegida:** main — NO MODIFICAR.
- **Estado:** IMPLEMENTACIÓN Y PREVISUALIZACIÓN LOCAL COMPLETADAS; integración del sitio completo pendiente de red.
- **Checkpoint de inicio:** MAN-CP-MAN-CORR-B02-INICIO-129.

### Fuentes
- PDF consolidado p.8, «3. Términos y conceptos claves».
- DOCX Parte I p.9, párrafos 166–182.
- Artefacto textual run 47842603679 / artifact 16070121595.
- Artefacto render run 47893102337 / artifact 16091319603.
- PDF SHA 2fb4f9e24421a53108803d5e1a4c140c560a8def; DOCX Parte I SHA 49f85292df0ae2eabe6e7ec538f9025ef462ce84.

### Correcciones obligatorias
Restituir los 14 términos fuente y todos sus atributos:
1. Instalación nueva: montaje, conexión eléctrica y configuración inicial.
2. Desinstalación: equipo y periféricos; retorno del sistema eléctrico a estado original sin daños.
3. Reinstalación: integridad del cableado y vigencia de configuración técnica.
4. Traspaso: retiro/instalación entre unidades y actualización de datos en plataforma.
5. Revisión por falla: diagnóstico y corrección de mal funcionamiento del equipo o calidad de señal.
6. Revisión preventiva: empalmes, firmeza de conexiones, batería de respaldo y funcionamiento integral.
7. Bloqueo de motor (corte): relevador (relay), interrupción de combustible o ignición y detención remota.
8. Apertura de seguros: integración GPS/cierre centralizado y desbloqueo remoto.
9. Botón de pánico (SOS): alerta silenciosa e inmediata enviada por el conductor en emergencia.
10. Ubicación (Pooling): consulta de coordenadas en tiempo real sobre la cartografía de la plataforma.
11. Pruebas manuales: probador de línea y validación antes/después de la instalación.
12. Pruebas de plataforma: ubicación, eventos y ejecución de comandos (cortes/aperturas).
13. Orden de Trabajo (OT): documento oficial que autoriza/detalla servicio y registra cliente, vehículo, materiales y estado final.
14. Datos de instalación: detalles del vehículo, contacto, ubicación, horario, tipo de servicio e identidad/compatibilidad antes de intervenir.

### Aclaraciones actuales que pueden permanecer
- Compatibilidad y autorización para bloqueo/apertura.
- Procedimiento aplicable para desinstalación/reinstalación.
- Revisión de accesorios, instalación o comunicación según el caso.
- Alimentación, señales y funcionamiento de conexiones/accesorios en pruebas manuales.
- Componentes instalados y observaciones en OT.
- Verificación de identidad y compatibilidad de componentes en datos de instalación.
Estas aclaraciones no deben reemplazar ni resumir los atributos fuente.

### Términos complementarios
Conservar después de las 14 entradas fuente: GNSS, Trilateración, A-GPS, TTFF, GSM/LTE, IMEI e ICCID. No eliminarlos ni moverlos por delante de los términos originales.

### Alcance
- Archivo: modulos/modulo1.html, tabla de 1.4 Glosario.
- No modificar CSS/JS, otras tablas, fuentes PDF/DOCX ni otros módulos.
- Mantener wrapper .table-scroll, role=region, tabindex=0 y aviso de desplazamiento.

### Resultado de implementación y previsualización
- Respaldo exacto: modulos/modulo1.html SHA 445240b1d1557297855a0a066de01fd8778be8c5; archivo actualizado SHA 4960333488d81084d8ddc3d23bafcb2032ca8fb8.
- Se restauraron los atributos fuente en las 14 filas originales y el término «Ubicación (Pooling)». Las siete entradas complementarias permanecen en el orden original después de las 14.
- Se añadió la clase table-scroll--wide al wrapper del glosario para activar el min-width existente de 520 px; no se modificó CSS/JS.
- Code Review estático: PASS; 21 filas, 14 términos fuente primero y 7 complementarios después. Las definiciones contienen todos los atributos de PDF p.8/DOCX p.9 y conservan precauciones actuales.
- Mockup Playwright 1.57.0 / Chromium 144.0.7559.96: 390/768/1366 px. A 390, tabla 520 px dentro de wrapper 332 px, scroll interno activo e hint visible; a 768/1366 no requiere scroll; documentElement.scrollWidth coincide con viewport en todos los tamaños. Capturas revisadas.
- PDF/DOCX fuente no modificados; el resto del módulo permanece intacto.

### Criterios de aceptación
1. Los 14 términos fuente y todos sus atributos están completos y en orden.
2. «Ubicación (Pooling)» sustituye a «Consulta de ubicación».
3. Los siete términos complementarios permanecen al final.
4. Las aclaraciones actuales permanecen como complemento.
5. Tabla legible y desplazable en móvil, sin overflow de página.
6. Respaldo exacto, diff, Code Review y previsualización 390/768/1366 registrados.

### Siguiente tarea
MAN-CORR-B03 — resolver terminología GNSS («Triangulación»/«Trilateración») con decisión documentada.
