# Auditoría e implementación — MAN-M3-SOURCE-SEQ-004

- Fecha: 2026-12-09.
- Rama: `redesign/manual-ux-2026-11-30`.
- Alcance: cotejo del Módulo 3 contra `documentos/fuentes/manual/manual.html`, sección V «Recepción del vehículo» (páginas 23–32) y sección VI «Consideraciones pre-instalación» (páginas 32–37).
- Regla aplicada: corregir las omisiones y el orden confirmados; conservar la información adicional mientras no se demuestre que sea duplicada u obsoleta.

## Hallazgos y correcciones

1. **Solicitud de documentos del vehículo — corregido.** En la aproximación inicial faltaba solicitar los documentos con información del vehículo. Se añadió el paso junto a la solicitud de llaves/control, incluyendo revisión vehicular o permiso de tránsito, según la página 23.
2. **Secuencia y numeración — corregido.** «Registro de la Orden de Trabajo» aparecía antes de la aproximación al cliente, aunque su texto indica que se completa después de la instalación. Se trasladó al final de la secuencia de recepción, después de «Inicio del procedimiento de instalación», y quedó numerado como 3.1.15. Se conservaron sus datos y listas.
3. **Verificación de testigos y funciones eléctricas — corregido.** Los contenidos de los puntos fuente 6 y 7 estaban como párrafos sin encabezados propios. Se añadieron los encabezados 3.1.8 y 3.1.9 para hacer explícita la secuencia.
4. **Aspectos y funcionalidades — corregido.** Se incorporó el encabezado 3.1.10 antes de los textos e imágenes de funciones del vehículo, de acuerdo con el punto 8 fuente.
5. **Inspección física interior — corregido.** Faltaban los detalles de la página 30 sobre plásticos/tapas/paneles, estado del parabrisas y polarizado, tapizados, alfombras y ajustes de asientos. Se añadieron como «Condiciones generales del interior» sin retirar la revisión existente de herramientas y llanta de repuesto.
6. **Numeración posterior — corregido.** Se alinearon los apartados de inspección interior, exterior, comunicación de resultados e inicio de instalación con el orden de la fuente. La subsección de informe de observaciones se actualizó a 3.1.13.1 y la revisión de carrocería a 3.1.12.1.
7. **Jerarquía de preinstalación — corregido.** Se identificaron y numeraron la verificación del sistema de baterías, la conexión serie/paralelo, la verificación de voltaje en cabina y la selección del relé como 3.2.2, 3.2.2.1, 3.2.2.2 y 3.2.3.
8. **Contenido de páginas 35–37 — cotejado en módulos destino.** La información de tipos de cables de las páginas 35–36 está presente en M5; el contenido de higiene y limpieza de la página 37 está presente en M6. Se conserva en esos módulos y no se duplica en M3.
9. **Imágenes — verificación estática.** Se comprobaron 40 referencias de imagen en M3, 39 recursos únicos, cero rutas inexistentes y cero IDs HTML duplicados. La imagen `m1_inspeccion_de_vehiculo_23.png` permanece una sola vez después de «Confirmación y firma del cliente» y antes del inicio de instalación. La secuencia de grupos existentes se mantiene: materiales/formulario; recepción e identificación; área e inspección; encendido/testigos; funciones; interior; exterior; comunicación; baterías/voltaje/relé.

## Información conservada y consultas

- Los apartados iniciales de preparación de materiales y formularios, así como el registro de datos de instalación, son contenido adicional respecto de la secuencia V visible en la fuente. No se eliminaron: no se comprobó que fueran duplicados u obsoletos. El bloque de registro se reubicó al final de la secuencia principal por describir una acción posterior a la instalación.
- La fuente de la página 27 contiene instrucciones contradictorias para Smart Key: el texto indica una pulsación y la secuencia ilustrada indica dos. El texto web actual evita fijar un número universal y remite al procedimiento OEM del modelo. Se registra la discrepancia para confirmación editorial/técnica; no se inventa una resolución.
- Las páginas 24–26 del HTML fuente contienen texto principalmente como imagen de página y no ofrecen texto extraíble suficiente para un cotejo literal completo. Se conservaron los bloques e imágenes correspondientes del módulo, pero queda pendiente la comparación visual directa de esas páginas fuente.
- No se ejecutó renderizado en navegador ni inspección responsive durante esta operación. No se declara QA visual aprobado.

## Respaldos y commits

- Respaldo del HTML antes del primer ajuste de secuencia: blob `2c4eb83d75e6a5868de55e1e4e1fdaf427280851`.
- Respaldo antes de incorporar los detalles de inspección interior: blob `9d91617695afc9544d39e71fc1656d4506a86d1b`.
- Commits de implementación: `77dbbcad59d9a5ae8417fab9936347b1aec0b6c2`, `8df0fdc2d7b0e3b35a3473c167f52527eead740f`, `58dceeedb2667a280dd58dfcf397b84f8ea73a59`.

## Estado

- Omisiones textuales identificadas y viables: corregidas.
- Secuencia y jerarquía: corregidas.
- Recursos de imagen: referencias y rutas verificadas estáticamente; comparación visual fuente/web pendiente.
- Pendiente: inspección visual de páginas fuente 23–37 frente al módulo web en escritorio y móvil, y consulta sobre la contradicción Smart Key.
