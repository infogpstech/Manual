# Auditoría de migración — Manual Borrador parte III a M4

## Alcance
Se comparó el bloque «VI. Consideraciones pre-instalación» de Manual Borrador parte III con M4. El módulo ya contenía selección de fuente de alimentación, empalmes y limpieza, pero no explicaba de forma suficiente la verificación de 12/24 V, la configuración de baterías, la selección de bobina del relé ni la identificación de coaxial/fibra óptica y circuitos sensibles.

## Cambios
- Se añadió verificación del voltaje nominal y selección de relé compatible.
- Se explica la diferencia entre baterías en serie y paralelo, con recomendación de confirmar mediante multímetro y documentación del vehículo.
- Se agregó advertencia de no desconectar batería de forma automática y de no intervenir circuitos de airbags/sistemas críticos.
- Se describen cable coaxial, fibra óptica y cable eléctrico común, con prohibición de probar/cortar coaxiales y fibra óptica.

## Respaldo
- Archivo previo: `modulos/modulo4.html`
- Blob SHA: 17b1f861273225155df4afdcb3198ffda3c06f71

## Validación pendiente
- QA responsive, navegación, teclado y axe-core en M1–M12.
- Revisión técnica de la redacción frente a los procedimientos del fabricante.
