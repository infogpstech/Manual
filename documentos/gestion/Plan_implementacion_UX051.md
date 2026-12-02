# Plan UX051 — revisión segura de métodos de apagado remoto (Parte V)

**Tarea:** MAN-UX-CUT-METHODS-005  
**Checkpoint de inicio:** MAN-CP-UX-CUT-METHODS-005-START  
**Rama:** redesign/manual-ux-2026-11-30  
**Commit base:** 440a9afe285037381374c1f3d53e8e42880bb67a

## Fuente
Manual Borrador, Parte V, apartados 6.5.1–6.5.5: señal Push Start, corte de bomba de combustible, corte de ignición, bloqueo de arranque y apagado remoto en motocicletas.

## Auditoría de seguridad
La fuente contiene pasos de conexión, identificación de conductores, pruebas con vehículo encendido y cortes de circuitos que no son universales. No se deben publicar como procedimientos generales sin diagrama OEM exacto, validación por marca/modelo/año y autorización técnica. M7 ya advierte no cortar conductores Push Start sin diagrama, pero después recomienda genéricamente cortar bomba o relé principal; esa contradicción debe eliminarse. M9 ya cuenta con una evaluación de factibilidad para vehículos especiales y se conserva como filtro.

## Alcance seguro
1. Añadir advertencia de que los esquemas genéricos de relé son ilustrativos y requieren verificación/validación específica; no intervenir circuitos de seguridad ni activar apagado remoto con el vehículo en movimiento.
2. Reemplazar la recomendación genérica de corte de bomba/Main Relay en M7 §7.3 por un resumen de cinco familias de método y sus límites: Push Start, bomba de combustible, ignición, bloqueo de arranque y motocicletas.
3. Establecer criterios de detención: sin diagrama fiable, método autorizado o identificación inequívoca, no realizar corte y escalar al responsable técnico.
4. Remitir vehículos especiales a la evaluación de factibilidad de M9.
5. No incluir pines, colores, ubicaciones, pasos de corte, pruebas en conductores energizados ni procedimientos de conexión. Las instrucciones específicas quedan bloqueadas hasta validación OEM y aprobación técnica.

## Exclusiones y dependencias
No se modifica M9, que ya contiene la evaluación de factibilidad. No se añaden figuras; la matriz visual de Parte V permanece en MAN-UX-PARTV-IMG-006. La implementación de texto seguro es parcial; el procedimiento detallado no se considera autorizado.

## Respaldo
Copia exacta de modulos/modulo7.html en documentos/gestion/respaldo/2026-12-01_MAN-UX-CUT-METHODS-005/modulos__modulo7.html. Blob original: 8528e30a87b3c39cb6c3cc044be77feefb50db56.

## Pruebas
Comparación inversa; presencia de las cinco familias y restricciones; ausencia de instrucciones de cableado/corte; criterios de detención y referencia a M9; IDs únicos, HTML balanceado y Code Review estático. No declarar QA visual real ni Beta.


## Resultado de implementación segura
M7 §11 ahora advierte que el esquema de relé es ilustrativo y requiere validación por vehículo. M7 §7.3 presenta cinco familias de método y sus límites, elimina la recomendación genérica de corte y define condiciones de detención/escalamiento. M9 conserva la evaluación de factibilidad. No se publican instrucciones de conexión/corte. La tarea sigue parcialmente abierta hasta obtener diagramas OEM y aprobación técnica para procedimientos específicos.
