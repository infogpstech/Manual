# Plan — MAN-BETA-TESTS-M11-001

1. Auditar la lista Beta y confirmar que el módulo M11 está presente en el manual: completado.
2. Respaldar la lista Beta: blob no versionado `f6560e1978748031d5b281462180d6c62a2cab0d`.
3. Ampliar cobertura de escritorio M1–M11 y añadir pruebas específicas del PDF fuente ST-907: completado.
4. Revisar el diff y conservar las comprobaciones previas: completado.
5. Ejecutar las comprobaciones añadidas en el entorno Beta desplegado: pendiente de revisión manual; no se simula ejecución.


## Resultado automatizado y pendiente manual
- M11 queda integrado y QA automatizado PASS 69/69 (run 47200306280); Pages build 47201395343 SUCCESS.
- Los iframes PDF aparecen vacíos en capturas headless, por lo que la prueba Beta debe verificar el renderizado en navegador real. Mantener los enlaces directos como fallback.
- Si la prueba real confirma que no se visualiza el PDF, sustituir cada iframe por el medio DOCX correspondiente: image2.jpeg (unidad/arnés) e image3.png (orden de trabajo), una sola vez cada uno y sin recortes PDF duplicados.


## Revisión del alcance vigente — 2026-12-05
- El paso 3 original (dos PDF fuente embebidos) quedó obsoleto por el commit `4063dceb7fcea7e2af7fe5077b604acb8c37a153`, que retiró el visor PDF del ST-907.
- M11 actual no contiene iframes ni rutas PDF; muestra una figura local del arnés con alt y figcaption. Se sustituye la comprobación Beta de PDF por carga, proporción, legibilidad y presentación responsive de esa figura y de la tabla de pines.
- QA automatizada responsive 149 ejecuciones/0 incidencias (run `47527518399`); QA visual posterior `47541808858` SUCCESS. La prueba en navegador/dispositivo real sigue pendiente.
- **Estado:** alcance documental actualizado; aceptación Beta manual pendiente. No cambiar producción sin evidencia de un defecto real.
