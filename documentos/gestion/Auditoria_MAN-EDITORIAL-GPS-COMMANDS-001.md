# Auditoría — MAN-EDITORIAL-GPS-COMMANDS-001
Fecha: 2026-12-03
Rama: redesign/manual-ux-2026-11-30
HEAD auditado: 0968d0ad2c711bebd17801f4e4136200b13376be
Alcance: contenido publicado en modulos/modulo1.html a modulo10.html.

## Resultado de búsqueda
- Se revisaron los diez módulos HTML del manual.
- Única instrucción concreta de programación/configuración por SMS encontrada: M1, líneas 70–103, encabezado «Configuración vía SMS (ejemplos estándar)».
- El bloque indica que el dispositivo debe configurarse vía SMS y presenta tres comandos:
  - APN: AT+APN=nombre.apn,usuario,clave
  - Servidor/IP: AT+SERVER=1,ip.del.servidor,puerto
  - Frecuencia: AT+REPORT=frecuencia_segundos
- El bloque se presenta como estándar, pero no es un procedimiento universal para los distintos modelos GPS. Su eliminación coincide con la instrucción del responsable.
- No se encontraron otros comandos AT ni pasos de consulta interna por SMS en M1–M10.

## Ocurrencias relacionadas que NO son instrucciones internas
- M1 define conceptos generales como IMEI/ICCID y comunicación GSM/LTE; no explica cómo consultar esos identificadores ni ejecutar comandos. Se conservan.
- M6 §6.7 describe reactivación administrativa: la reprogramación queda a cargo de personal autorizado, sin mostrar comandos, parámetros ni secuencias de programación. Se conserva.
- M10 contiene definiciones generales de comandos remotos y pruebas funcionales; no instruye programación interna ni consulta de datos. Se conserva.
- M3 usa «programación de citas» en contexto de agenda, sin relación con programación del dispositivo; se conserva.

## Archivo y respaldo
- Archivo a modificar: modulos/modulo1.html.
- Rango auditado: líneas 70–103 (bloque SMS completo).
- SHA/blob exacto del original para comparación: 5f694327d8831e39875a4ffb3971d54d9881e274.
- Dependencia: solo M1; no se requiere CSS, JavaScript, navegación ni cambios de módulos adyacentes.
- Impacto esperado: retirar 34 líneas aproximadas de contenido específico de modelo y dejar continuidad directa entre «Diferenciación de Usos» y «GPS vs. Rastreador».

## Cambio autorizado
1. Eliminar únicamente el h4 «Configuración vía SMS (ejemplos estándar)», el párrafo que exige configurar vía SMS y la lista con los tres comandos AT y descripciones.
2. No sustituirlo por otros comandos, parámetros, ejemplos universales ni instrucciones de consulta.
3. No modificar definiciones de APN/IMEI/ICCID, funciones generales del GPS, pruebas funcionales o procesos administrativos.
4. Comparar el diff con el blob de respaldo y verificar que la única diferencia sea el bloque auditado.

## Pruebas de aceptación
- Búsqueda global M1–M10: cero ocurrencias de AT+APN, AT+SERVER, AT+REPORT o encabezado «Configuración vía SMS».
- No quedan instrucciones equivalentes de programación o consulta interna específicas de modelo.
- M1 conserva estructura, IDs y navegación; HTML válido, sin cambios en otros módulos.
- Ejecutar Code Review y workflow HTML/Pages disponibles.

## Estado
Auditoría completada; no se ha modificado aún el contenido productivo.



## Implementación — 2026-12-03
- Respaldo exacto: blob 5f694327d8831e39875a4ffb3971d54d9881e274.
- Se retiró únicamente el encabezado, párrafo y lista del bloque SMS/APN/Servidor/IP/Frecuencia.
- Se conservaron las secciones adyacentes, definiciones IMEI/ICCID y referencias generales de M6/M10.
- No se modificaron CSS, JavaScript ni otros módulos.
- Diff limitado al rango auditado; búsqueda global, Code Review y QA final pendientes.


## Verificación final — 2026-12-05
- La eliminación se encuentra aplicada desde el commit `77b3320e5c31fe84950c327c3a074159463a5ec0`.
- Revisión del contenido vigente M1–M10: cero ocurrencias de los tres comandos y del encabezado «Configuración vía SMS». Las definiciones generales IMEI/ICCID y referencias conceptuales no operativas se conservan.
- QA del commit de implementación: workflow Chromium `47135012339` SUCCESS (axe, navegación/teclado y responsive). QA posterior de HTML5 `47522222484` SUCCESS (0 errores/0 warnings); QA visual posterior `47541808858` SUCCESS; Pages `47542200843` SUCCESS.
- Code Review del alcance: favorable; el cambio sigue delimitado al bloque identificado. **Estado: COMPLETADA.**
