
## Resultado de implementación
Se integran image13 e image14 en M7 en sus contextos fuente. Conversiones WebP lossless; transparencia preservada; comparación inversa exacta; IDs/referencias/alt PASS; CSS sin cambios. QA visual responsive pendiente.
# Plan UX070 — integrar iconos de Sleep Mode y testigo de motor en M7

**Tarea:** MAN-UX-PARTV-IMG-006C  
**Rama:** redesign/manual-ux-2026-11-30

## Auditoría
- Parte V image13: 450×225, candados abiertos/cerrados, p98/p100; contexto de bloqueo/desbloqueo con control remoto en Sleep Mode.
- Parte V image14: 1280×1024, testigo de motor con transparencia; p108, contexto de advertencias del corte a bomba.
- M7 contiene ambos contextos. CSS .img-container ya es responsive.

## Implementación
1. Convertir image13 e image14 a WebP lossless; preservar transparencia.
2. Insertar image13 tras la lista de cierre centralizado y antes de la explicación de Sleep Mode.
3. Insertar image14 tras la advertencia de corte a bomba, con nota de que es un ejemplo y los indicadores varían por vehículo.
4. Usar alt descriptivo y .img-container existente.
5. Comparación inversa exacta del HTML; verificar IDs únicos, referencias únicas, alt, dimensiones y archivos WebP.

## Exclusiones
No modificar CSS, ni instrucciones eléctricas, ni diagramas de relé. No convertir los iconos en procedimientos.

## Estado
Auditoría y respaldo completados; implementación pendiente.


## Resultado de preparación
Se incorpora el script automatizado y el paso del workflow. La ejecución y QA visual quedan pendientes.


## Commit y despliegue
- Commit funcional: 4e7433d5067d6299032367927d17ea72e7918f33.
- Actions 46872428782 SUCCESS; Pages 46872549985 SUCCESS.
- QA visual responsive pendiente.
