# Auditoría — MAN-M5-ARNES-RELE-IMG-001

## Alcance
- Repositorio: `infogpstech/Manual`
- Rama de trabajo: `redesign/manual-ux-2026-11-30`
- Rama protegida: `main` (no modificar).
- Archivo principal: `modulos/modulo5.html`.
- Estilos previstos: `assets/css/style.css`.
- Revisión de contenido relacionado: `modulos/modulo7.html`, `modulos/modulo1.html`, `modulos/modulo2.html` y fuente `documentos/fuentes/manual/manual.html`, páginas impresas 44–47.
- No se editarán otros módulos salvo que sea imprescindible para completar una migración aprobada y se registre expresamente.

## Estado inicial verificado
- §5.1.1 contiene un párrafo introductorio, una lista ordenada de ensamble y dos imágenes de arnés GV58LAU; no contiene actualmente una lista no ordenada.
- §5.1.2 «Unidades GV300» contiene una lista no ordenada de asignación de pines. El diagrama `m2_arnes_gv300_conexiones_fuente.png` aparece antes del encabezado 5.1.2, dentro del contenido previo.
- Las cuatro imágenes de referencia `m4_puntos_conexion_arnes.jpg`, `m4_ruta_cableado_puerta_estribo.jpg`, `m4_calibres_cableado_referencia.png` y `m4_empalmes_escalonados.png` están en sus posiciones actuales en 5.1.3–5.1.5 y no deben reubicarse.
- Los siete archivos de imagen indicados por el usuario existen en `assets/images/` en la rama de trabajo.
- El módulo 5 ya incluye §5.1.7 sobre relé para motocicletas.
- El módulo 7 contiene §7.1 con selección del relé, descripción de terminales 30/85/86/87/87a, configuración básica de corte de ignición, funcionamiento, diagnóstico de relé, diagnóstico de no arranque y configuración especial de Mitsubishi L200 GL 2025; su bloque incluye además la configuración de motocicletas.
- El manual fuente convertido `documentos/fuentes/manual/manual.html` contiene las páginas impresas 44–47:
  - p.44: descripción de relé de cinco pines, terminales y comienzo de configuración básica.
  - p.45: conexiones 85 y 86, funcionamiento del relé desactivado/activado y referencia de arnés GV58LAU.
  - p.46: configuración modificada del Mitsubishi L200 GL 2025 con encendido de llave y advertencia de identificación/señalización de entradas y salidas.
  - p.47: relé para motocicletas con apagado por pulso negativo y comienzo del tema de empalmes.
- El módulo 7 ya contiene gran parte de ese material, ampliado y con advertencias técnicas actuales. El módulo 5 contiene una versión de motocicletas en §5.1.7. Se requiere evitar duplicar instrucciones o perder las advertencias y diferencias de configuración.

## Hallazgos
| ID | Ubicación | Hallazgo | Acción |
|---|---|---|---|
| H-01 | 5.1.1 | Las dos imágenes nuevas de arnés GV3xx y GV58LAU no están en un grupo horizontal común. | Crear un contenedor compartido con dos columnas, proporción natural y adaptación móvil. |
| H-02 | 5.1.1 / 5.1.2 | La descripción de ubicación solicitada menciona una lista no ordenada en 5.1.1, pero la estructura actual tiene una lista ordenada en 5.1.1 y la lista no ordenada está en 5.1.2. | Confirmar ubicación precisa de la pareja para no insertar imágenes en una sección distinta a la solicitada. |
| H-03 | 5.1.2 | El diagrama GV300 está fuera de la subsección de unidades GV300 y antes de su lista. | Colocarlo después de la lista no ordenada de §5.1.2. |
| H-04 | 5.1.3–5.1.5 | Las cuatro figuras solicitadas usan el estilo general y no ocupan el 80% del espacio horizontal. | Añadir clase de presentación específica con ancho 80%, altura automática, sin recorte ni deformación y ajuste móvil, conservando su posición en el DOM. |
| H-05 | 5.1.7 y 7.1 | La configuración de relés del material fuente ya está parcialmente desarrollada en 7.1; la configuración de motocicletas también aparece en 5.1.7. | Integrar el contenido fuente que corresponde al ensamble del arnés en el módulo 5, preservando advertencias y evitando duplicar el bloque existente de motocicletas. Evaluar el tratamiento de §7.1 como referencia o contenido fuente antes de retirarlo. |

## Criterios de seguridad y precisión
- No convertir el esquema de cinco pines en una conexión universal.
- No afirmar que el corte de ignición, corte de alimentación de bomba y corte de motor son equivalentes.
- Conservar la diferencia entre bobina y contactos, y verificar la polaridad de 85/86 en el diagrama del relé específico.
- La configuración Mitsubishi L200 GL 2025 se mantendrá como caso específico, no como regla general.
- Las pruebas de inmovilización no deben plantearse para vehículo en movimiento.
- Para motocicletas, conservar el aislamiento entre señal GPS y circuito original; no universalizar el pulso negativo.
- No modificar la ubicación actual de las cuatro imágenes de cableado.

## Respaldo y validación pendientes
Antes de editar se guardará un respaldo íntegro de `modulos/modulo5.html` y `assets/css/style.css`. Se validarán rutas de imágenes, ubicación de nodos, proporción y reglas responsive, estructura HTML y comparación contra los respaldos. La inspección visual en navegador se reportará por separado.
