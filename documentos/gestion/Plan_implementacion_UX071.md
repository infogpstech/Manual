# Plan UX071 — ilustración original del multímetro digital en M5

**Tarea:** MAN-UX-TOOLS-MULTIMETER-001  
**Rama:** redesign/manual-ux-2026-11-30

## Auditoría
Parte I image13 tiene marca de agua «pngtree» y no se publicará. M5 contiene el apartado «Multímetro digital» y una precaución, pero carece de imagen.

## Solución
Crear un SVG original, sin marca ni modelo comercial, con una representación genérica de multímetro digital, pantalla, selector y puntas de prueba. No representar conexiones a un vehículo, terminales específicos ni valores de medición.

## Ubicación
M5, después del párrafo descriptivo de «Multímetro digital» y antes del warning-box existente.

## Criterios
- SVG válido, viewBox escalable, sin recursos externos.
- Alt descriptivo y nota «ilustración referencial; el diseño puede variar».
- CSS existente .img-container; no modificar CSS.
- Comparación inversa exacta del HTML; IDs únicos; referencia única; validar archivo SVG con parser XML.

## Estado
Auditoría y respaldo completados; implementación pendiente.


## Resultado de implementación
Se descarta la foto con marca de agua y se integra la ilustración SVG original en M5. XML/render PASS, referencia única, comparación inversa exacta y CSS sin cambios. QA visual responsive pendiente.


## Commit y Pages
- Commit funcional: 18f5897e9b86a722294870d9f81e062262629f6f.
- GitHub Pages run 46873616679: SUCCESS.
- QA visual responsive pendiente.
