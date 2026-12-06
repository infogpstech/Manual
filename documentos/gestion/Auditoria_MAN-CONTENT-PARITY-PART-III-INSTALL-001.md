# Auditoría — MAN-CONTENT-PARITY-PART-III-INSTALL-001

- Fecha: 2026-12-05.
- Fuente: `Manual Borrador_parte III.docx`, sección VII, párrafos 163–234; extracción del artifact `15933803623`.
- Destinos: `modulos/modulo5.html` (desmontaje y herramientas), `modulos/modulo4.html` (ensamble, empalmes y tendido del arnés).
- Respaldo M5 antes del ajuste puntual: blob `19eb8df5ee828ddcea4113bdab1b4d9175c38b21`.

## Hallazgos

1. **Herramientas plásticas, clips, tornillos ocultos y fuerza gradual:** M5 contiene las instrucciones de usar herramientas plásticas, identificar puntos de fijación, liberar clips, aplicar fuerza controlada y desmontar progresivamente. Cobertura presente.
2. **Orientación de piezas y conectores:** M5 solicita registrar la posición con fotografías y revisar la orientación antes de desconectar conectores. Cobertura presente.
3. **Almacenamiento y daño accidental:** M5 indica guardar piezas/tornillos/clips de forma ordenada y reportar inmediatamente cualquier daño accidental al superior. Cobertura presente.
4. **Lubricante en clips rígidos:** M5 reproduce una sugerencia de aerosol sin indicar compatibilidad con el plástico, acabado o componentes próximos. No debe recomendarse lubricante genérico; sustituir por indicación de no forzar ni aplicar productos salvo aprobación/compatibilidad del fabricante.
5. **Ensamble y distribución del arnés:** M4 cubre planificación, agrupación funcional, terminales, encintado, calibre según corriente y especificación, tendido siguiendo el arnés original, sujeción, separación de calor/movimiento/bordes, holgura, fijación y distribución discreta. Cobertura presente.
6. **Conexiones, polaridades y calibre/color:** la fuente contiene ejemplos de color naranja, GND, +12 V y calibres 16/22. M4 prioriza diagrama específico, polaridad, variante del dispositivo y calibre según corriente; no se deben importar colores/calibres como regla universal. La fuente tampoco sustituye diagramas OEM.
7. **Seguridad:** M4 contiene advertencias y criterios para verificar el circuito por vehículo/modelo; mantener la prohibición de generalizar puntos de conexión, colores o funciones.

## Resultado
- Cobertura de desmontaje y arnés: presente en M5/M4.
- Cambio productivo requerido: una frase de M5 para evitar uso indiscriminado de lubricante en plásticos.
- Sin cambios en diagramas, imágenes, pinouts, colores ni calibre específico.
- Beta de desmontaje/reensamble y revisión de vehículo real pendiente.


## Implementación y revisión — 2026-12-05
- M5 commit `d7f076c334f9f18e201599455d3dc1ca027272b5`: se retiró la sugerencia genérica de aplicar aerosol o girar clips rígidos. Ahora se indica no forzar y consultar el método OEM; usar productos solo con compatibilidad confirmada para plástico, acabado y componentes cercanos.
- Diff: una sola línea textual; el resto de las instrucciones de desmontaje y los recursos visuales no cambian.
- Code Review: PASS; cambio dentro del alcance y sin alterar procedimientos de arnés.
- HTMLParser sobre el fragmento modificado: PASS.
- M4 permanece sin cambios; sus secciones 4.1–4.2 cubren ensamble, selección por corriente/especificación, distribución y protección del cableado, empalmes y comprobaciones. Los ejemplos de color/calibre/puntos fuente no se generalizan.
- Beta de desmontaje/reensamble y validación de compatibilidad de productos en vehículo: pendiente.
