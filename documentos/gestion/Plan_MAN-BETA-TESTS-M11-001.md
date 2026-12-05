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
