# Plan — MAN-ELECTRICAL-CONTENT-102, lote 20 / Parte V: bloqueo de arranque y motocicletas

- Rama: `redesign/manual-ux-2026-11-30`; `main` protegida.
- Fuente: Parte V DOCX §§6.5.4–6.5.5; artifact 15596249451.
- Destino: M7 §7.5.

## Alcance
1. Cotejar el contenido de bloqueo de arranque y apagado remoto en motocicletas.
2. Completar únicamente criterios que no estén presentes en M7 y que puedan publicarse sin asignaciones eléctricas no verificadas.
3. Explicar la diferencia conceptual entre señal START y alimentación del switch sin publicar conexiones ni terminales.
4. Añadir criterios de localización orientativa de fusilera, Kill Switch, EFI y señal Shock, con advertencias específicas.
5. Delimitar el ejemplo Honda Africa Twin 2022 a su fusible FUEL PUMP de 10 A; no extrapolarlo.
6. Inspeccionar los medios restantes y registrar exclusiones por falta de identificación o riesgo de generalización.

## Resultado
- M7 ahora explica que START y alimentación del switch son referencias diferentes, dependientes de la arquitectura OEM.
- Se añadió ubicación orientativa de la fusilera en algunas motocicletas, sin convertirla en regla universal.
- Se amplió Kill Switch, señal Shock, acceso a paneles y alternativa EFI; se añadió el ejemplo Honda Africa Twin 2022 FUEL PUMP 10 A con alcance específico.
- No se agregaron pinouts, colores, instrucciones de corte ni pruebas capaces de apagar el motor.

## Pendientes
- Revisar procedencia y variante de image22, image25–28 y image30–31 antes de publicación.
- Crear mockup responsive una vez integrados los binarios aprobados.
- Continuar cotejo de la siguiente brecha fuente.
