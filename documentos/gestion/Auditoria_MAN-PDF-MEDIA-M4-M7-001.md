# Auditoría — MAN-PDF-MEDIA-M4-M7-001

## Alcance
Cotejo selectivo de medios exclusivos del PDF consolidado en páginas 41–42 y 67–73, contra las fuentes Word y módulos M4/M7.

## Inventario y correspondencia visual
| Página/medio | Resultado del cotejo | Destino/decisión |
|---|---|---|
| p.41 img001, 314 B | Imagen completamente negra | No visible en el render completo de p.41; se registra sin contenido visual |
| p.41 img002 | Icono triangular de advertencia | Ya representado por el icono de advertencia de M7; no duplicar |
| p.41 img003 | Diagrama de ubicaciones: switch/Push Start, clúster, fusilera y posapié | Posible omisión en M4; integrar tras validar render y respaldo |
| p.42 img001 | Fotografía del recorrido de cableado en puerta/estribo | Posible omisión en M4; integrar tras validar render y respaldo |
| p.67 img001 | Tabla F29/diagrama de fusilera Ford Territory | Visualmente representado en `ford-territory-2025-fusible-encendido-f29.webp` |
| p.67 img002 | Tabla RY02 | Visualmente representado en `ford-territory-2025-rele-encendido-ry02.webp` |
| p.68 img001 | Fotografía de fusilera Ford Territory | Visualmente representada en `ford-territory-2025-fusilera-fisica.webp` |
| p.68 img002, 1109 B | XObject negro; no aparece como contenido visible en el render completo de p.68 |
| p.68 img003 | Diagrama de conexión de relé | Visualmente representado en `m7_rele_ignicion_bobina_diagrama.png` |
| p.72 img002, 1585 B | XObject extraído negro; el render de p.72 muestra un QR legible, recuperado del render |
| p.72 img003 | Fotografía de arnés de motocicleta Yamaha | Visualmente representada por `m7_moto_kill_switch_arnes.png`; el rótulo PDF añade Yamaha WR155 |
| p.73 img001, 1173 B | XObject negro; no aparece como contenido visible en el render completo de p.73 |
| p.73 img002 | Fotografía de señal en CDI | Visualmente representada por `m7_moto_cdi_senal_apagado.jpg` |
| p.73 img003 | Diagrama de relé para señal Shock | Visualmente representado por `m7_rele_interfaz_senal_positiva.png` |

## Estado de verificación
- Run `47678069602`: extracción SUCCESS; artefacto `main-pdf-m4-m7-media` publicado con 14 medios.
- Los renders de página completa confirmaron tres XObjects sin contenido visible (p.41 img001, p.68 img002, p.73 img001). El recurso p.72 img002 sí corresponde a un QR visible; se decodificó como https://youtu.be/IfSSr1jprfs?si=5DtpX2IAdShgsib6.
- Los recursos duplicados se documentan para evitar duplicación visual; los dos medios nuevos (p.41 img003 y p.42 img001) se mantienen pendientes de integración.
- No se publica ningún pinout como universal; se conserva el contexto específico de la fuente y el modelo.
