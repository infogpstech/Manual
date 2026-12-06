# Auditoría MAN-M2-TEMP-001 — información de supervisión del sensor de temperatura

- Fecha: 2026-12-06.
- Rama: `redesign/manual-ux-2026-11-30`; HEAD auditado: `e1a91785aae7dfec7aadb7f46c50ac7ce4449dbd`.
- Fuente: Parte VII, párrafos 113–120.
- Destino: M2 §2.3.6, subsección «Sensor de temperatura».
- Backup exacto: `documentos/gestion/respaldo_MAN-M2-TEMP-001/modulo2.html`, blob `e3461bdb1b7dba901a0390f8485fa7c69f77d940`.

## Hallazgo
M2 ya indica que el sensor mide y reporta la temperatura de una carga/compartimento, que puede requerir una interfaz o módulo adicional y que debe asociarse/configurarse con la unidad y plataforma. La fuente añade dos detalles que no están explícitos: medición y registro en tiempo real, y utilidad de detectar variaciones que puedan afectar la conservación de la carga.

## Alcance mínimo
Ampliar el primer párrafo con esos dos detalles, manteniendo el ejemplo de vehículos refrigerados y la dependencia de la integración respecto del sistema. No añadir rangos, precisión, intervalos, umbrales, compatibilidad ni especificaciones no documentadas.

## Verificación
Cotejo de párrafos 113–120; backup exacto; diff limitado al primer párrafo; Code Review e inspección estática. No depender de Actions ni declarar QA de navegador no ejecutado.

## Estado
AUDITORÍA COMPLETADA; implementación pendiente.
