# Rediseño de la sala · dirección

Rama `rediseno-sala` (punto de retorno: `main` @ 50621f5, artifact v21). Textos de `textos-fase2.md` sin cambios.

## Diagnóstico
1. **Confidencialidad (bloqueante).** La parada Escala encuadra la ventana oeste: salar, piletas de evaporación, planta y luces de obra, justo al lado de "Accenture · Proyecto Rio Tinto · sitio minero". Eso ubica el sitio. Ningún paisaje puede verse detrás de Escala.
2. **Credibilidad (bloqueante).** Cuatro medallones redondos ("CCNA ITN", "CCNA CCNP", "FCP FIBRA", "CCNA UDEMY") leen como certificaciones. Solo la insignia Credly de ITN es real; NetDreamTeam está en curso y Udemy es un curso.
3. **Estructura.** 108 racks iguales dominan la sala y los cinco capítulos quedan amontonados en la esquina SE sin un hilo visible: desde la vista aérea no se lee el recorrido.
4. **Fidelidad.** Notebooks sin pantalla, casco gigante en primer plano en Escala, el cierre muy encima de los diplomas.

Línea base de rendimiento (Intel UHD, vista aérea): 18 draw calls, 8,6 k triángulos, 1,6 ms de GPU en el nivel 3.

## Concepto
Un data center que se recorre de una punta a la otra siguiendo **el backbone**: una línea de fibra en el piso que nace en la placa de Agua Potable y termina en la salida vidriada. Cada capítulo es un nodo numerado que se enciende al visitarlo; desde arriba se ve cuánto camino falta. La salida da a la Quebrada de Humahuaca (Jujuy como origen, no como sitio de trabajo): el cierre con la credencial ocurre en la puerta, con luz de día.

## Qué pasa con cada cosa
| Elemento | Decisión |
|---|---|
| Motor (Three.js + GSAP, un archivo), niveles de calidad, merge/instancing | Mantener |
| LEDs rojo → hielo, NOC, cordones de BEXCA, minijuegos, tour, modo libre | Mantener |
| Ventana oeste + salar, piletas, planta, luces de obra | Eliminar (pared ciega; quedan los caños de Agua) |
| Salida | Reemplazar: frente vidriado en la pared sur con puerta, cartel SALIDA y lector de credencial |
| Exterior | Reemplazar: cerros de franjas de colores, cielo, valle y cardones; sin nada minero |
| Aparador de formación | Mejorar y reubicar: más corto, al lado de la puerta, diplomas parados |
| Medallones | Reemplazar: una insignia CREDLY (ITN) + tarjetas rectangulares de curso ("EN CURSO", "CURSO") |
| Recorrido | Agregar: backbone en el piso, un draw call, nodos 2–5 y @ que se encienden |
| Notebooks de Escala | Mejorar: tapa abierta y pantalla que pasa de ámbar a verde con la migración |
| Casco | Reubicar: fuera del primer plano |
| Racks de relleno | Mantener (son la sala), sin sumar más |

## Etapas (cada una con build y capturas de las 6 paradas)
1. Bloqueantes y cierre: ventana fuera, salida vidriada + Quebrada, aparador y formación honesta, SOLID, spot y cámara de Contacto.
2. Backbone en el piso con nodos numerados como el panel (2, 3, 4, 5 y @; sin años: el recorrido no es cronológico). Se enciende hasta el nodo más lejano visitado.
3. Escala: notebooks abiertas cuya pantalla pasa de ámbar a verde con su LED al migrar; casco sobre la pila del estante alto; encuadre sin paisaje.
4. Validación: ES/EN, celular 375, modo libre, minijuegos, consola, draw calls y GPU contra la línea base. Después se publica en el mismo artifact.
