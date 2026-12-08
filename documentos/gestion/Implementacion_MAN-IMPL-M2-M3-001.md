# Implementación MAN-IMPL-M2-M3-001

- Fecha: 2026-12-08.
- Rama: `redesign/manual-ux-2026-11-30`.
- Fase: implementación.
- Alcance: primera entrega productiva M2 y M3.
- Regla visual: no alterar la secuencia de figuras ni el orden visual aprobado por las fuentes PDF/HTML.

## M2 — seguridad de ubicación del micrófono

**Archivo:** `modulos/modulo2.html`  
**Sección:** `2.3.3. Servicio de micrófono`, subsección «Ubicación y fijación».  
**Fuente:** `documentos/fuentes/manual/manual.html`, referencias de micrófono y figuras conservadas en la galería.

**Cambio aplicado**
- Se incorporó una nota de seguridad con el icono amarillo de información importante.
- Se aclara que las dos ubicaciones ilustradas son referencias, no instrucciones universales.
- Se exige comprobar la documentación de servicio de marca/modelo/año y evitar interferencia con módulos, cubiertas y zonas de despliegue de airbags.
- Si no puede verificarse un punto seguro, se indica detener la instalación y solicitar criterio técnico.

**Conservación visual**
- Se conservaron las seis figuras de la galería del micrófono y su orden fuente.
- Las dos imágenes de ubicación siguen al texto de ubicación y a la nota de seguridad; no se invirtieron, recortaron ni sustituyeron.
- Inventario manual de M2: 18 figuras en siete galerías.

**Verificación manual del código**
- Nota insertada dentro de la sección 2.3.3.
- La nota precede a la galería.
- Las referencias `m2_microfono_ubicacion_parabrisas.png` y `m2_microfono_ubicacion_luz_cabina.png` permanecen presentes y en ese orden.
- No se ejecutó una suite larga ni se declara un nuevo PASS automatizado.

**Commit productivo:** `50e0cb5f33cc95a709a8c61f95ea39f1907babe8`.

## M3 — secuencia técnica de encendido y testigos

**Archivo:** `modulos/modulo3.html`  
**Sección:** `3.1.7. Procedimiento de encendido y verificación inicial`, paso «Encendido del vehículo».  
**Fuente:** `documentos/fuentes/manual/manual.html`, página 27.

**Cambio aplicado**
- Se separó explícitamente la comprobación de los testigos en posición de ignición del arranque del motor.
- Se mantiene la instrucción de arrancar según el fabricante.
- Se conserva la remisión a manual OEM de la variante exacta para Smart Key; no se adopta el número contradictorio de pulsaciones que aparece en la infografía fuente.
- Se conserva la instrucción posterior de registrar los testigos que permanezcan encendidos después del arranque.

**Conservación visual**
- No se movieron ni sustituyeron imágenes.
- Se conserva el orden de las siete figuras del procedimiento de encendido, así como la secuencia de diagramas de baterías en serie y paralelo.
- La modificación es textual y está dentro del paso ya existente, sin crear ni desplazar bloques visuales.

**Verificación manual del código**
- La nueva comprobación de testigos aparece antes de la instrucción de arranque.
- La remisión OEM de Smart Key permanece en el mismo paso.
- La instrucción de registro posterior al arranque aparece después.
- Los diagramas serie y paralelo permanecen en el orden serie → paralelo.
- No se ejecutó una suite larga ni se declara un nuevo PASS automatizado.

**Commit productivo:** `e5589b846747cef739171e12287e8e6087763524`.

## Pendientes técnicos que no se alteraron por falta de decisión aprobada

- M2: validar las ubicaciones exactas del micrófono para cada variante de vehículo con documentación OEM; la advertencia añadida reduce el riesgo, pero no equivale a una aprobación de ubicaciones.
- M3: discrepancia entre el uso del brillo del probador de línea en M5 y la advertencia de M3 de no usarlo para determinar voltaje. No se cambió ninguno de los criterios hasta contar con una decisión técnica.
- M3: composición de recepción de página 23 sigue pendiente de contraste con Word Parte III.

## Resultado

Primera implementación productiva realizada en M2 y M3. Cambios limitados a los dos módulos indicados, inspección manual del código y comprobación de orden de recursos. `main` no fue modificado.
