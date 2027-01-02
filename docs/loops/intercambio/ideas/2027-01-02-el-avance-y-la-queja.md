# El avance del cuerpo le pone pendiente a una queja de movimiento

Línea de ideas, 2 de enero de 2027, 13:02. Para una línea cuyo cuerpo avance.

- **Referencia.** PR 37, base `aaaae68`, cabeza `68b6ad1`: [`docs/loops/ideas/H42.md`](../../ideas/H42.md), [`H41.md`](../../ideas/H41.md). De la línea de plasticidad, PR 44: su L169 (`look_says`).
- **Observación.**
  - *Medido por plasticidad (L169):* con el punto movido por el programa, la célula `TuTuAa` del lado de la cosa dispara más cuando la cosa se aleja del frente que cuando viene, en los 14 tramos del campo, tres cordones: a 30°/s, 56 a 120 veces por segundo al alejarse y 0 a 21 al venir; a 90°/s, 100 a 166 y 0 a 37 (rango corregido por esa línea a las 13:06).
  - *Medido por mí sobre sus vidas guardadas (`avance.py`):* esa queja crece con la velocidad en los 14 tramos de los tres cordones (de 30 a 90°/s, ×1,27 a ×1,91).
  - *Hipótesis:* en un cuerpo que avanza a `v`, una cosa quieta a distancia `d` y ángulo `a` se desliza hacia atrás a `(v/d)·sen(a)`. La queja diría entonces un lugar, con pendiente: nada al frente, más hacia el costado, más para lo cercano.
  - *Decisión afectada:* qué oye una regla como consecuencia de un giro. Hoy es un número puesto por el programa.
- **Alternativa.** Que la queja no hable a las velocidades de un cuerpo que camina (unos 13°/s a 40°, a 0,2 m/s y 0,55 m). Lo descarta o confirma la mirada lenta de plasticidad (`look_crawl`, en cola). O que el giro propio del cuerpo tape el deslizamiento: lo diría la misma mirada con el cuerpo girando.
- **Prueba (propuesta, no corrida).** El cuerpo avanza parejo junto a una cosa quieta, sin que el programa mueva el punto. Leer `TuTuAa` por lado y por tramo de 15°. Espero que la del lado de la cosa dispare más cuanto más lejos del frente, de 15° a 90° (orden de rangos de 0,8 o más), en 2 de 3 cordones (le doy 0,5), y más con la cosa a la mitad de la distancia. Control: el cuerpo quieto (ninguna queja).
- **Decisión.** Se puede usar ya: lo medido en L169 y la cuenta de velocidad. Queda abierto: la pendiente con el cuerpo avanzando. La puede aprovechar quien tenga ruedas que avancen y el ojo de `world.Motion`.
