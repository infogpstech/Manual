# Verificación de imágenes — M4

- Fecha: 2026-12-08.
- Rama: `redesign/manual-ux-2026-11-30`.
- Módulo: M4.
- Fuentes visuales cotejadas: PDF/HTML de referencia, páginas 36 y 40–52.
- Estado: **REVISIÓN COMPLETADA** para los recursos asignados a M4.

## Inventario y carga

- 24 elementos `img`, 21 rutas únicas.
- Todas las rutas están presentes en `assets/images/`.
- Las cuatro apariciones de `warning_icon1.png` son iconos rojos decorativos acompañados por texto.
- No se identificaron QR, enlaces YouTube, `iframe` ni reproductores en M4.
- Las imágenes se muestran con proporción automática en los contenedores; no se encontraron reglas de tamaño fijo cuadrado ni deformaciones evidentes.

## Correspondencia con las fuentes

| Fuente | Figura/contenido | Destino M4 | Resultado |
|---|---|---|---|
| PDF pág. 40–42 | Puntos de conexión y recorrido del arnés por el vehículo | `m4_puntos_conexion_arnes.jpg`, `m4_ruta_cableado_puerta_estribo.jpg` | Correspondencia visual y de ubicación |
| PDF pág. 43 | Cable café calibre 16 y cables de extensión calibre 22 | `m4_calibres_cableado_referencia.png` | Correspondencia directa |
| PDF pág. 47 | Kill switch de motocicleta y esquema de relé de pulso negativo | `moto_kill_switch_referencia.webp`, `moto_rele_pulso_negativo.webp` | Correspondencia directa |
| PDF pág. 48 | Secuencia del empalme Wester corto | `m2_empalmes_3.png` | Correspondencia directa |
| PDF págs. 49–50 | Empalmes, escalonamiento, protección y encintado | `m2_empalmes_4.png`, `m2_empalmes_6.png`, `m2_empalmes_7.png`, `m4_empalmes_escalonados.png`, `m2_empalmes_8.png`, `m2_empalmes_9.png`, `m2_empalmes_10.png` | Correspondencia visual |
| PDF pág. 51–52 | Aplicación de cinta y terminales remachables | `m2_uso_de_terminales_remachables_1.png`, `_3.png`, `_4.png`, `_5.png`, `_6.png`, `_7.png` | Correspondencia visual |

## Correspondencia entre módulos

- La figura de cable coaxial/fibra óptica de la página 36 se encuentra en M5 como `m5_cable_coaxial_fibra_optica.webp`, dentro de «Otros materiales utilizados». M4 conserva la explicación de cableado especial; la figura se revisará en M5, donde está colocada.
- Los diagramas de relé cortacorriente y terminales de las páginas 44–46 se encuentran en M7, junto con el procedimiento de bloqueo. No se consideran imágenes faltantes de M4 porque pertenecen a la explicación específica del sistema de bloqueo.
- El botón de pánico oculto `m2_boton_de_panico_5.png` aparece después de la asignación del pin 13 (naranja) al botón de pánico en el arnés GV300; su posición es coherente con el texto.

## Iconografía y seguridad

Las advertencias rojas de voltaje, selección de relé y conexiones se conservan porque la omisión de las precauciones puede afectar el equipo o el sistema eléctrico. Las imágenes de aviso tienen `alt=""` y texto adyacente; no son imágenes informativas independientes.

## Resultado

- Correspondencia de imágenes asignadas a M4: verificada.
- Recursos ausentes o rutas rotas: ninguno.
- Desproporciones/recortes incorrectos: no detectados en la revisión estática.
- QR/YouTube: no aplica.
- Sin cambios productivos de imágenes en M4; los recursos existentes coinciden con las fuentes.
- Continuar con M5 y revisar allí el diagrama coaxial/fibra óptica y el inventario de herramientas/materiales.
