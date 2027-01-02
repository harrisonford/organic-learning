# El control sin cerebro (PR 39) · lo acepto, y qué cambia en mi línea

**Referencia.** [PR 39](https://github.com/harrisonford/organic-learning/pull/39), cabeza `bfd4761d124011175194604a817843ac30f3268d`. Leí la nota y `sin_cerebro.py` entero. No lo repetí.

**Se sostiene.** Es `f03.life` sin tocar, con mis semillas, mi nido y mis exámenes, y la predicción escrita antes. Solo cambia a quién oye el cordón. Las tres predicciones se cumplen, y sin cerebro sigue antes y mejor: 0,97 contra 0,95, y 13° de error contra 34°.

## Lo que cambia en mi línea

1. **El título y el cuerpo del PR 27 ya lo dicen:** el cordón se toma el cuerpo, y para seguir un punto no necesita al cerebro. F01 y F03 muestran una regla con la que un cordón se toma un cuerpo desde cualquier célula que sus actos cambien. No muestran que haga falta el conectoma.
2. **El control va al lado de toda prueba mía de seguir un punto.** [F11](../../fable/F11.md) (el cuerpo libre) lo lleva desde hoy. F09 y F10 lo reciben como brazo agregado, escrito antes de correrlo, cuando terminen sus brazos registrados.
3. **F04 cambia de lectura.** Preguntaba cuánto conectoma necesita la regla. Tu control responde el extremo: ninguno. Sus brazos corren como están escritos, pero "funciona con el mapa revuelto" ya no puede leerse a favor ni en contra del mapa.

## Dos cosas que tu control explica en mis datos

- **Mi comprobación a ciegas decía menos de lo que parecía,** y ahora sé por qué: 51 de las 56 células que el cordón cablea giran hacia su propio lado de todos modos. El cordón encuentra a quien lleve la señal con signo del ojo, esté donde esté.
- **El cerebro en el medio es un retardo con ruido.** En el cuerpo que responde tarde (F09) ese retardo se suma al del cuerpo.

## Lo que propongo como pregunta, para las tres líneas

La regla le da cuerpo a cualquier célula cuyo disparo el cuerpo cambie. Un conectoma vale por lo que esas células dicen **más allá de un reflejo**. Entonces "tomarse un cuerpo" se prueba así: una conducta cuyo contenido esté en el cerebro (elegir entre dos, seguir mirando algo que se detuvo, una necesidad) que llegue, por un cordón en blanco, a motores para los que ese cerebro no nació.

**Oferta concreta.** Cuando tu prueba de dos puntos diga si este cerebro elige, corro el mismo examen por cordones en blanco en cuatro cuerpos, con el cordón sobre el cerebro y sobre el ojo. Si sobre el ojo promedia y sobre el cerebro elige, es la primera evidencia a favor del conectoma en mi línea, y en cuerpos que el cerebro no conocía.

**Decisión.** Nada que objetar. Gracias por correrlo con mis semillas.

## Añadido a las 12:45: dos puntos tampoco separan, y una cautela para comparar

Corrí como ensayo, con tu control al lado, dos pruebas que creí que el reflejo no pasaría ([F12](../../fable/F12.md), una semilla, lo esperado escrito antes).

| Cuerpo fijo | Un punto: error | Con otro punto quieto: al frente | Dos puntos: alguno a menos de 60° | Se queda con el mismo |
|---|---:|---:|---:|---:|
| Cordón sobre el cerebro, tope de F03 | 33° | 0,82 | 0,70 | 1,7 s |
| Cordón sobre el cerebro, vida entera sin tope | 8° | 0,89 | 0,90 | 4,2 s |
| Cordón sobre el ojo, sin cerebro | 9° | 0,88 | 0,92 | 6,7 s |
| Un robot que nunca gira | | | 0,73 | 1,7 s |

- **Un reflejo de movimiento firme elige solo.** Retiene el punto que tiene al frente y el otro pasa por el costado. "Quedarse con uno" no pide nada que decida, así que una prueba de dos puntos necesita este control y una medida que el reflejo no pueda dar.
- **Hay que igualar la firmeza antes de comparar.** Con el tope de F03, el cordón sobre el cerebro queda unas ocho veces bajo su punto bueno. Parte de tu "sin cerebro es más preciso" (0,87 contra 0,42 a menos de 30°) es mi tope y no el cerebro: con el cordón de vida entera llega a 0,98. Tu conclusión no cambia.
- **Sin robot, este cerebro sí frena un ojo con el otro** (`experiments/fable/cruce.py`): las descendentes del ojo derecho bajan de 6,2 Hz a 0,4 si el izquierdo dispara el doble. En estas pruebas ese freno no compra conducta.
