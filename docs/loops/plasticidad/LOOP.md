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
| [L41](L41.md) | ¿Aprende si nadie avisa a las células qué se intentó, y cada una sabe solo lo que ella sintió? | **sí: 6 de 7, 0,82, contra 0,23 y 0 de 7 con la señal de otra vida.** La séptima lo aprendió y lo perdió |
| [L42](L42.md) | "Se me escapa", ¿enseña el cuerpo que tiene o empuja siempre a invertir? | **enseña el que tiene: en el normal, 1,00 y 7 de 7.** El 98 % de las sinapsis cambia al revés en cada cuerpo. Con la señal de otra vida, 0,26. Basta el ojo simple, solo LC10a: 7 de 7 |
| [L43](L43.md) | Lo mínimo junto, sin avisos y con dos células de juicio: ¿sirve para los dos cuerpos? | **invertido: 7 de 7, 0,89.** Solo aprende DNb06: sostiene el blanco pero tarda en traerlo de atrás. **Normal: 7 de 7, 1,00.** Con la señal de otra vida, 0,25 y 0 de 7 |
| [L44](L44.md) | Intentar tanto como el blanco se escapa: ¿actúa con lo que sabe y no lo pierde? | **lo aprende 7 de 7 y no lo pierde en 30 minutos, pero no se calma nunca:** al frente 1,00 en el examen y 0,39 mientras vive. Sabe sostener el blanco, no traerlo de vuelta. Falta el cuerpo normal, en cola |
| [L45](L45.md) | Un cuerpo herido que además tira hacia un lado: ¿aprende ese en particular? | no corrió, la reemplaza L57 |
| [L48](L48.md) | Si los intentos llegan a las células que traen el blanco de vuelta, ¿aprende también eso sin avisos? | **sí: 7 de 7, y al frente mientras vive 0,82** contra 0,41 con una fuente y 0,22 con la señal de otra vida. Trae el blanco de vuelta en 10 s contra 22; había predicho 8 |
| [L52](L52.md) | ¿Se calma cuando sus intentos llegan a todas las células de giro? | **sí: 7 de 7 aprenden y se calman antes del minuto 8.** Al frente 0,99 mientras vive, contra 0,39 en L44, y no lo pierden en 30 minutos. Falta el cuerpo normal, en cola |
| [L54](L54.md) | ¿Puede el vaivén de los intentos salir del propio conectoma? | explorado: células del LAL se turnan solo si su inhibición mutua está intacta (-0,66 contra -0,02). La prueba es L65 |
| [L55](L55.md) | ¿Persigue solo con lo suyo, sin intentos del programa, si sus células de giro tienen actividad al caminar? | **sí: 0,90 cerca del blanco contra 0,24 sin esa actividad, 7 de 7 vidas; recién nacido 0,00.** Tampoco necesita intentar: 0,89. La actividad la puse yo, falta de dónde sale |
| [L56](L56.md) | Nacer en el cuerpo equivocado y aprenderlo caminando, con intentos, juicio y búsqueda propios | **aprende el cuerpo en 5 de 7, pero persigue mal, 0,18** (predije 0,25). Veía con una sola clase de células, por un descuido mío. Se rehace en L63 |
| [L57](L57.md) | Se hiere a mitad de su vida y nadie le avisa: ¿lo nota y se recupera? | **se recupera a medias: de 0,53 a 0,67** (pedí 0,80). Lo nota solo en dos minutos y compensa su herida, no la contraria (0,35). Falta el control |
| [L65](L65.md) | El vaivén de los intentos, hecho por células del conectoma que se turnan, ¿alcanza para aprender el cuerpo? | **aprenden 7 de 7: 0,94 contra 0,28 al nacer, con los dos ojos bien.** Con la señal de otra vida, 0 de 7 (0,20). No se calman solos. Faltan dos controles. Antes: con actividad de base bastan seis células de giro, sin DNb06 (1,00 contra 0,36 y 0,43) |
| [L68](L68.md) | Cuatro de las diez células del vaivén quizá usan serotonina y no frenan. ¿Aprende igual sin ellas? | **predicción refutada:** examen 0,67 contra 0,94. Los dos ojos bien 7 de 7, y 0,95 si se le quita el giro fijo que también aprende. Falta el control |
| [L69](L69.md) | La misma herida con actividad de base en las células de giro: ¿se recupera entera? | **0,93 contra 0,67 sin base**, 6 de 7, y se calma. Con la señal de otra vida, 0,45 y 0 de 7. Lo aprendido está repartido |
| [L72](L72.md) | El giro fijo que aprende sin sentirlo, ¿se corrige si el vaivén descansa cuando el blanco está al frente? | **casi: examen 0,99, 7 de 7, contra 0,67 sin descanso.** El giro fijo baja de 66 a 32 °/s, pero solo 4 de 7 quedan bajo 35: esa predicción falla |
| [L73](L73.md) | Un cerebro, una vida: nace en el cuerpo equivocado, se hiere, se hiere del otro lado y sana, sin reiniciar nada | **Refutado: aprende el cuerpo invertido y lo conserva, pero no se acomoda a ningún tirón (0 de 4).** Gira contra el tirón, siempre al lado correcto, y solo la mitad de lo necesario. En el examen sin buscar sí sostiene el primero (0,77) y a medias el segundo (0,61). **Causa: al buscar, el vaivén casi apaga las células de giro, por una corriente de base que medí mal** |
| [L79](L79.md) | ¿Deja de estorbarse el vaivén si cada turno dura segundos? | **Descartado antes de probarlo:** el cansancio no alarga los turnos (1,8 a 1,5 s), porque un lado nunca calla al otro |
| [L80](L80.md) | La vida de L73 con las células de giro despiertas: 30 Hz de base con el vaivén encendido, no apagado | **Siete vidas: se acomodan al cuerpo 7 de 7, al primer tirón 6, al contrario 5, y sanan 7. Con mi error (L73), 0 de 4 con cualquier tirón.** Pasan las cuatro etapas 4 de 7. Examen sin buscar: sostiene cada tirón 0,93 y 0,98, y sano 1,00. Con la señal de otra vida, 0 de 7 en todas (examen 0,22 a 0,33). **Cumple sus seis predicciones.** PR #33. Siete semillas nuevas, pedidas por Fable, dan lo mismo: 7, 6, 5 y 7 de 7. En las catorce, los seis fallos son con −180, y cinco de esas seis sabían: sin buscar dan 0,91 a 1,00. Sigue en L97 |
| [L97](L97.md) | Las que fallan con el tirón a la derecha, ¿no pueden o no alcanzaron? | **no alcanzaron: con 5 minutos más se acomodan 7 de 7, sin cambiar nada.** Si las células del vaivén se cansan, lo hacen en 1 o 2 minutos y no en 3 a 5. Buscar siempre más suave da lo mismo |
| [L98](L98.md) | La vida de los cuatro cuerpos con células que se cansan de buscar; y con una búsqueda más suave | **las dos sueltan el tirón a la derecha: 7 de 7 en 2 o 3 minutos** (con la búsqueda fuerte de L80, 3 de 7 en 10). Con la suave se acomodan las 28 etapas de las siete vidas. Lo que trababa era un número mío. 5 de 6 predicciones; falla una por una vida. Con la suave, el examen del cuerpo recién vivido da 1,00 en las cuatro etapas |
| [L99](L99.md) | ¿Hace falta decirle al cerebro cuánto buscar? La vida de L80 con un vaivén suave que nunca cambia, sin la fórmula de L44 | **no hace falta**: se acomodan las 28 de 28, 0,02 bajo el control; y en el examen dan 1,00, 0,99, 1,00 y 1,00. Al final guarda dos cuerpos, no los tres |
| [L103](L103.md) | ¿Puede cada cerebro encontrar sus propias maestras, sin que yo elija las células? | **no con ese criterio**: refutada, 0 de 7 con el tirón a la izquierda. Su promedio se queja igual cerca que lejos. Sigue en L112 |
| [L112](L112.md) | ¿Aprende de maestras que nadie nombró, si callan hasta que el blanco está lejos? | **sí**: se acomodan 28 de 28, tan rápido como con las que elegí yo. El examen también: 1,00 · 1,00 · 1,00 · 0,99. Sin las dos AOTU025, igual: 28 de 28, y el examen 1,00 · 1,00 · 1,00 · 1,00 |
| [L120](L120.md) | Aprendió el cuerpo invertido siguiendo un punto. ¿También sus otros sentidos? | **no**: el punto se da vuelta en 7 de 7, lo que crece en ninguna. En el cuerpo nuevo giraría hacia la amenaza. El signo del cuerpo hay que aprenderlo debajo del cerebro |
| [L121](L121.md) | ¿Y si el cuerpo se aprende debajo del cerebro? Las vidas de F03, con la pregunta de L120 | **sí**: aprendido debajo, el punto y los cinco tipos de lo que crece se dan vuelta en 7 de 7, sin haberlos practicado. Dentro del cerebro, 0 de 7 |
| [L122](L122.md) | el cuerpo invertido en un mismo robot, aprendido adentro y aprendido debajo: ¿hacia dónde gira cuando disparan las células de una amenaza que nunca vivió? | **depende de dónde aprendió**: los dos siguen el punto igual (0,95 y 0,96), pero aprendido adentro gira hacia la amenaza y aprendido debajo se aleja, con los cinco tipos, 7 de 7 |
| [L88](L88.md) | ¿Puede cada célula de giro encontrar sola su corriente de reposo, en vez de mi tabla de L80? | sin cuerpo sí: redescubre la tabla y borra la diferencia entre lados. La vida de cuatro cuerpos, predicción escrita, en cola |
| [L123](L123.md) | el cordón ya sabe el cuerpo, y además algo tira siempre a un lado: ¿aprende el cerebro a compensarlo a través del cordón, sin perder la huida? | **no**: aprende a dejarse llevar (0,23 → 0,26) y estropea el seguimiento sin tirón (0,91 → 0,17); la huida sobrevive 7 de 7 |
| [L124](L124.md) | ¿aguanta lo que mostré si cada célula oye solo los contactos que están donde escucha? | **sí**: los mismos signos en 168 de 168, lo aprendido se traslada entero, y desde nacer se acomoda en 28 de 28 etapas |
| [L125](L125.md) | ¿aprende a resistir si el tirón crece en pasos menores que lo que una prueba puede mover? | **no**, y sin tirón tampoco sirve: la regla baja el seguimiento de 0,91 a 0,29. El tirón no era el problema |
| [L126](L126.md) | ¿deja de aprender al revés si perder el punto de vista duele? | no: 0,25 con el tirón y 0,19 sin él, igual que sin esa señal |
| [L127](L127.md) | ¿la regla estropea lo que el cerebro ya hacía bien al nacer? | **no** en el robot de L99: 1,00 antes y después en 7 de 7. Los otros dos brazos dan lo mismo. Lo de L125 es del robot con cordón |
| [L128](L128.md) | ¿estropea porque el vaivén confunde lo que intenta con lo que ve? Un vaivén que no oye al resto del cerebro | **sí, era eso**: sin tirón conserva 0,93 (antes 0,29), con 40 pasa de 0,79 a 0,90 y con 120 de 0,25 a 0,66 |
| [L129](L129.md) | ¿y si aprende en las células de salida que sienten el vaivén, que el mapa señala solo, y no en mis diez? | mueven al robot tres veces más, pero al aprender es todo o nada: 3 de 7 sin tirón siguen mejor que nunca y el resto se queda girando. Lo arregla L132 |
| [L130](L130.md) | una vida entera en que nadie nombra células y el mundo cambia cuatro veces: ¿se toma el cuerpo, se adapta y conserva? | se toma el cuerpo y se adapta (25 de 28 etapas); **no conserva** lo que aprendió de cada tirón (0,36 al final, 0,48 al nacer) |
| [L131](L131.md) | ¿aprende en las 45 sin quedarse girando si va más lento, o si cada célula conserva el total de lo que recibe? | refutada: conservan 3, 4 y 0 de 7. El problema era qué se anota la regla (L132) |
| [L132](L132.md) | ¿aprende a través del cordón si cada célula separa su intento del reflejo? | **sí, 7 de 7** resisten un tirón de 120 °/s; sin separar, 0 de 7. Basta con anotarse lo que cambia en 0,2 s. No sirve para aprender el cuerpo sin cordón |
| [L133](L133.md) | ¿hace falta el cableado de la mosca entre el vaivén y las salidas? | **sí**: con él 7 de 7; repartido dentro del mismo lado, 0 de 7 |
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
