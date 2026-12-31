# Loop de plasticidad

**Meta.** Que un conectoma se tome el cuerpo de un robot, se comporte en sus tareas de forma parecida a como lo hacía en el animal, y se adapte al cuerpo que le tocó.

**Cada vuelta.** Ver qué terminó, escribir el resultado contra su predicción, revisar la cola de PR, dejar corriendo la siguiente prueba.

**Turnos con Astra.** Astra parte y mide solo si no hay ninguna unidad `organic-plasticidad-*` viva. Todo cálculo de esta línea entra por
[turn.sh](../../../experiments/lazo/turn.sh): espera mientras Astra espera o trabaja, y después corre una sola tarea de 25 minutos como máximo. Varias tareas cortas van
juntas en un turno con [batch.py](../../../experiments/lazo/batch.py), para no gastar una espera en cada una. Durante el turno de
Astra se escribe, se lee, se programa y se analiza.

| Prueba | Pregunta | Estado |
|---|---|---|
| [L01](L01.md) | ¿Transmite el cableado una orden hasta las descendentes? | cerrada, con disparos sí en 4 de 6 vías |
| [L02](L02.md) | ¿Mantiene un punto al frente? | cerrada, predicción fallida, ventaja en 8 de 8 |
| [L03](L03.md) | ¿Contra recableados que también mueven el robot? | A se cumple, 0,91 contra 0,35. B refutada: no busca |
| [L04](L04.md) | ¿Existe la vía para girar al revés? | cerrada, sí en la mosca, no en tres recableados |
| [L05](L05.md) | ¿Reaprende con el giro invertido? | cerrada: 4 de 7 vidas, predije 6. Acoplado 0,26 y barajados 0,33 contra 0,59 |
| [L06](L06.md) | ¿Conserva lo aprendido? | 0,78 contra 0,34 del acoplado, 5 de 7 vidas, pedía 6. Una lo pierde. Falta el brazo calma |
| [L07](L07.md) | ¿Encuentra el blanco si se mueve para ver? | sí en parte: contacto 0,29 contra 0,00 de los controles, falla en 2 de 4 trayectorias |
| [L08](L08.md) | ¿Pueden los giros propios salir del cableado? | exploración: no con DopaMeander sola ni con actividad de fondo. El modelo pasa de mudo a encendido |
| [L11](L11.md) | ¿Lo aprendido sirve para alcanzar el blanco avanzando? | sí, a medias: 0,11 contra 0 de los controles y 0,22 del cuerpo normal. Pedía 0,15 |
| [L12](L12.md) | ¿La misma regla sirve para otros cuerpos? | en cola: qué cuerpos descomponen al cerebro de nacimiento |
| [L13](L13.md) | ¿Aprende con intentos que nacen en el complejo central? | las PFL3 mandan girar por el cableado, vaivén parecido al dado. Aprendizaje en cola |
| [L28](L28.md) | ¿Las vidas que fallan se quedan pegadas por estar corridas del centro? | sí: en el centro salen 14 de 15 y corridas 4 de 15. Varias fallas contadas a la regla eran del montaje |
| [L29](L29.md) | ¿Aprende si el "me fue bien" lo dicen neuronas del propio cerebro? | no: 0,26, igual que con la señal de otra vida (0,29). Predicción refutada. Son muy estrechas, y al modelo solo le entra LC10a |
| [L33](L33.md) | Con el cuerpo sobre un eje, ¿aprender siempre deja de estropear lo innato? | **sí, con eje: normal 7 de 7 en 1,00, invertido 7 de 7 sobre 0,97 en 3 a 6 minutos.** Lo que fallaba era el robot corrido de su lugar |
| [L34](L34.md) | Con más células del ojo encendidas, ¿el cerebro puede juzgar solo cómo le va? | explorando. El cerebro trae dos señales: "se me escapa" (AOTU025) y "lo veo" (CB0732, PVLP099, con cuatro tipos más del ojo). Falta probar si juntas enseñan |
| [L35](L35.md) | ¿Aprende si el juicio lo ponen "lo veo" y "se me escapa", dos señales del propio cerebro? | **sí: 7 de 7, 0,99, contra 0,21 con la señal de otra vida, 0,95 con la del programa y 0,22 al nacer.** Las cuatro predicciones se cumplen |
| [L39](L39.md) | ¿Enseña una sola de las dos señales? ¿Enseñan tres células cualquiera? | **"se me escapa" sola basta: 1,00, 7 de 7.** "Lo veo" sola, 0,21. Mis dos predicciones refutadas. Tres al azar, 0,38 |
| [L42](L42.md) | "Se me escapa", ¿enseña el cuerpo que tiene o empuja siempre a invertir? | **enseña el que tiene: en el normal, 1,00 y 7 de 7.** El 98 % de las sinapsis cambia al revés en cada cuerpo. Con la señal de otra vida, 0,26. Basta el ojo simple, solo LC10a: 7 de 7 |
| L09, rama `loop/plasticidad/freno` | ¿Puede el cerebro estar activo sin encenderse? | exploración: sí, con sinapsis que se gastan. Copia de trabajo aparte hasta que termine L06 |

**Después.**
0. Los giros propios desde las PFL3 (L13). DopaMeander sola no mueve nada en este modelo (L08).
1. Avanzar y alcanzar el blanco con el cuerpo invertido.
2. Unir el aprendizaje a la salida motora nativa que prepara Astra, en lugar de la lectura de diez descendentes a ruedas que uso aquí.
   El movimiento nativo del cuerpo es de Astra. Esta línea se queda con ver, aprender y conservar.

**Mientras corre L06** no cambiar `lif.cpp`, `brain.py`, `learn.py`, `l05.py`, `l06.py` ni `hold.py` en esta copia: los pasos en cola los cargan al partir.

**Trabajo cercano.** Asis 2026, preimpresión, leída completa (https://doi.org/10.48550/arXiv.2611.09930). Cerebro completo de FlyWire con los mismos parámetros de neurona.
Aprende a evitar un olor castigado y a desaprenderlo, y mueve una mosca simulada (NeuroMechFly v2) en un corredor. Diferencias con esta línea:
- Cambia las sinapsis de las células de Kenyon a las neuronas de salida del cuerpo pedunculado. Aquí cambian las que llegan a las descendentes de giro.
- El castigo se inyecta en 12 neuronas dopaminérgicas. Aquí la consecuencia es lo que ven los ojos después del acto.
- El cuerpo es el de una mosca y no cambia. No pregunta por un cuerpo distinto.
- También ve ráfagas del cerebro entero al subir la fuerza de las sinapsis (0,37 a 0,39 mV). Coincide con el encendido de L08 y L09.
