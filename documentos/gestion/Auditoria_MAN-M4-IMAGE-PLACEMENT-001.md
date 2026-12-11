# Auditoría — MAN-M4-IMAGE-PLACEMENT-001

- Fecha: 2026-12-11.
- Repositorio: infogpstech/Manual.
- Rama de trabajo: redesign/manual-ux-2026-11-30.
- Rama protegida: main — NO MODIFICAR.
- Archivo en alcance: modulos/modulo4.html.
- Blob previo del archivo: 66e05477e7b4de630446b522b31a04dd58044cb5.
- Respaldo exacto creado antes de la modificación: documentos/gestion/respaldos/MAN-M4-IMAGE-PLACEMENT-001/modulo4.html.bak.
- Recurso verificado en la rama: assets/images/m2_tecnicas_de_prevencion_de_accidentes_1.png (existe; se recuperó como base64 para verificar disponibilidad).

## Hallazgo

En §4.1.3 «Protección personal y vestimenta», la figura m2_tecnicas_de_prevencion_de_accidentes_1.png está anidada dentro del mismo .text-block que contiene el párrafo sobre pantalones de mezclilla y objetos en los bolsillos. Como el contenedor .m4-pair usa una cuadrícula de dos columnas, la figura anidada no ocupa la columna derecha como elemento hermano del texto; además, la segunda columna ya está ocupada por la figura de los guantes.

## Cambio definido

- Mantener el párrafo sobre pantalones de mezclilla y objetos en los bolsillos como primer elemento de texto de la composición.
- Colocar la figura m2_tecnicas_de_prevencion_de_accidentes_1.png como elemento hermano del bloque de texto, en la columna derecha.
- Separar el párrafo siguiente sobre guantes, gabacha u overol en una segunda composición y conservar junto a él la imagen m2_i_medidas_de_seguridad_2.png.
- No modificar redacción, rutas, atributos de imagen, estilos compartidos, otros apartados ni otros módulos.

## Verificación posterior

- Comparar las referencias de imagen antes/después: misma cantidad y mismas rutas.
- Confirmar orden DOM: primer párrafo a la izquierda y figura de prevención a la derecha; el texto sobre guantes permanece asociado a su figura.
- Confirmar balance de etiquetas y ausencia de cambios fuera del bloque objetivo.
- Code Review estático focalizado. No declarar inspección visual de navegador si no se ejecuta render real.
