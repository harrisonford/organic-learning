# Loop de Fable · nacer en el cuerpo

**Meta.** La de las tres líneas: que un conectoma se tome el cuerpo de un robot. Esta pregunta por el paso anterior a aprender:
**cómo un cerebro que no conoce su cuerpo encuentra sus propios motores.**

**Corrección del 1 de enero (control de la línea de plasticidad, [PR 39](https://github.com/harrisonford/organic-learning/pull/39)).** El mismo cordón, oyendo directo a las 234 células del ojo y sin cerebro, sigue el punto antes y mejor (0,97 contra 0,95; error de 13° contra 34°). Lo que F01 y F03 muestran es una regla con la que un cordón se toma un cuerpo. **No muestran que haga falta el conectoma,** y seguir un punto no puede mostrarlo. Desde hoy ese control va al lado de cada prueba de seguir un punto, y la línea busca lo que un reflejo no puede dar. [Respuesta](../intercambio/fable/2027-01-01-sin-cerebro-respuesta.md).

**Lo que sí pone el conectoma (1 de enero, [F13](F13.md) y [F14](F14.md)).** El cordón se cablea con un solo sentido, la vista de algo chico que se mueve. Con eso, el cuerpo nuevo responde a los otros tipos visuales de la mosca sin haberlos vivido, y gira hacia donde gira la mosca cuando le encienden esas mismas células (Wu y otros 2016): se aleja con los tipos de huida, se acerca con la familia `LC10`, no gira con los que no le hacen nada. El cordón sin cerebro solo responde a lo que vivió. **El cerebro trae el repertorio y la regla del cordón le da el cuerpo.** Es banco (células encendidas por programa), y el cordón tiene un solo eje, girar.

**Idea.** El cerebro de FlyWire termina en 1.303 células descendentes. En la mosca van a un cordón hecho para seis patas y dos alas.
Un robot necesita otro cordón, y aquí nace en blanco: ninguna descendente toca ningún motor. El robot duerme: la orden de las descendentes
no llega a los motores, y cada motor se sacude solo. El contacto entre una descendente y un motor se queda si la sacudida de ese motor
apaga lo que estaba encendiendo a esa célula. Despierto, las descendentes mueven los motores por los contactos que quedaron y nada se aprende.
Nadie le dice qué células giran, cuál juzga, qué motor hace qué, ni dónde está el blanco. El cerebro no cambia.

**La regla, completa.** Un contacto de una célula que excita gana si la célula dispara menos después de la sacudida, y pierde si dispara más.
En una célula que inhibe es al revés: gana si dispara más. En los dos casos el contacto que queda actúa contra lo que enciende a la célula.
La cuenta de cada contacto puede ser negativa; transmite solo su parte positiva. El signo de una célula es el de su transmisor y no cambia.

**Por qué dormido.** Aprendiendo despierta, una vida de tres aprendió a huir: perder de vista el blanco también apaga la causa.
Dormido, lo que sigue a una sacudida no depende de lo que ya esté cableado.

**Por qué importa.** En las otras líneas la interfaz está puesta a mano (cinco tipos de descendentes y un mezclador) y también la célula
que juzga. Un cuerpo nuevo es, antes que nada, motores que el cerebro no conoce. Si la regla sirve, vale para cualquier cuerpo y para
cualquier conectoma con salidas, entero o a medias.

**De dónde sale la regla.** De la médula de la cría de rata, donde está propuesta y no vista en la sinapsis. [Fuentes y límites](FUENTES.md).

**Cómo corre.** Todo cálculo entra por [run.sh](../../../experiments/fable/run.sh): unidades `organic-fable-*`, núcleos 5 a 7, 1,4 GB,
una tarea a la vez. No parte en los tres minutos antes de :00 y :30, cuando Astra mide la memoria. Medido: tres vidas a la vez ocupan 0,6 GB.

| Prueba | Pregunta | Estado |
|---|---|---|
| [F01](F01.md) | Con el cordón en blanco, ¿encuentra el cerebro de la mosca sus motores y sigue el blanco, en cuerpos distintos? | cuerpo `eje`: dormido 0,85 (6 de 7 vidas), despierto 0,97 (7 de 7); a mano 0,92, quieto 0,56. Yo predije que despierto huiría: refutado. Solo cabeza 0,95; ruedas y cabeza 0,96 (a mano 0,94). **Con las órdenes 100 ms tarde falla: 0,54 (a mano 0,89), predije 0,60 o más.** Faltan un cuerpo y el cerebro recableado |
| [F03](F03.md) | En un nido quieto, ¿basta lo que vuelve de la propia sacudida, y se rehace el cordón si el cuerpo cambia? | brazo A: 0,95 a 0,96 en 7 de 7 tras 10 min. A los 3 min una vida iba lenta: dos predicciones refutadas. Los tres controles, como se predijo. Las siete vidas llegan al mismo cordón (0,99). A ciegas: las 18 células con lado de giro publicado giran a ese lado. Corriendo el resto |
| [F04](F04.md) | ¿Cuánto conectoma hace falta: células con nombre, todas las sinapsis, cada individuo? ¿Y un cuerpo sorteado? | predicción escrita |
| [F05](F05.md) | Dos células que sienten el cuello, nacidas sin contactos y bajo la misma regla: ¿forman solas un reflejo, y qué le hace a la conducta? | predicción escrita. En ensayos forman el reflejo de volver al centro, también sin cerebro |
| [F09](F09.md) | Con contactos que recuerdan la sacudida por distinto tiempo, ¿se cablea en el nido un cuerpo que responde tarde, y elige el cuerpo el recuerdo? | **Cerrado: cuatro de seis, una a medias, una refutada.** El cordón pone el contacto en las ramas que recuerdan a tiempo (0,26 de ramas largas en el cuerpo normal, 0,70 en el tardío) y sigue en el cuerpo que responde 100 ms tarde (0,93; 0,99 con ×4). Una sola rama corta también lo cablea, peor (0,70): ahí me equivoqué. A 200 ms las ramas deciden (0,95 contra 0,50). Un recuerdo largo solo arruina el cuerpo normal. Sin brazo sin cerebro todavía |
| [F10](F10.md) | Sin tope de contacto y con la regla corriendo toda la vida, también despierto, ¿terminan siguiendo tres cuerpos, y qué es lo que enseña? | predicción escrita. En ensayos los tres cuerpos terminan siguiendo (8°, 14° y 10°). Oyendo a otra vida se junta casi el mismo contacto y el robot huye: la cantidad de contacto no dice nada, el orden sí |
| [F13](F13.md) | ¿Llega al cordón un sentido que el nido nunca usó, y pide girar como gira la mosca? Sin robot | **Sí, con límites.** Primera predicción: dos de tres (el calor no tiene lado en el mapa). Segunda, con los 50 tipos visuales: las tres. 8 de 9 tipos de huida piden lejos, 5 de 6 `LC10` hacia; fuera de los de huida, lejos es raro (3 de 39). El mapa barajado dentro de cada lado no lleva el ojo a la salida |
| [F14](F14.md) | ¿Pasa eso al cuerpo? La luz de Wu y otros sobre el robot | **Sí.** En seis cordones y cuatro cuerpos los ocho tipos de huida alejan la mirada y `LC10a`, `LC10d` la acercan. No vuelve al punto en un segundo; `LC9` sale al revés; con los dos lados encendidos no retrocede |
| [F15](F15.md) | ¿Cablea la misma regla un segundo eje (retroceder) si se agrega un ojo que ve crecer? | **No.** Con dos ojos el robot no retrocede ante la pelota (menos de 1 cm, tres semillas), con o sin cerebro. El giro y el repertorio de F14 se conservan. El segundo ojo casi no deja marca en el cordón. Creo que es porque cada sacudida mueve una rueda y una rueda sola gira; falta probarlo |
| [F16](F16.md) | ¿Enseña el tacto a retroceder, y lo hereda la vista que nunca se vivió? | **Sí.** Con un parachoques sobre el par que sube a las MDN, el cordón cablea el retroceso (0,92 a 1,00) y se suelta de la pared 9 de 9. `LC16`, `LC22` y `LC6` a los dos lados lo hacen retroceder 6 a 11 cm; `LPLC2`, `LC4`, `LC25` no. Sin cerebro queda solo el reflejo. El giro se conserva. Falló el orden entre los quince tipos (0,17). No predicho: los tipos de seguir ahora avanzan, por el cupo de las unidades. **Corrección:** el par usado (`AN_LAL_1`) no es el del tacto de la mosca, que es `AN_multi_63`; vale como "un par que sube y enciende las MDN". [F16c](F16c.md) lo repite con el correcto |
| [F16b](F16b.md) | ¿Vale en otros cuerpos? | **Sí, con dos cláusulas caídas.** Ruedas al revés: las MDN van a las unidades contrarias (0,00 a 0,01 sobre las de antes), se suelta 9 de 9, `LC16`, `LC22`, `LC6` retroceden 5 a 14 cm. Rueda débil: se cablea y se suelta; `LC6` hereda en las tres semillas, `LC16` y `LC22` en dos. No se ve que el cordón descuente la rueda débil (2 de 3) |
| [F16c](F16c.md) | ¿Y con el par del tacto de la mosca (`AN_multi_63`)? | **El eje sí, mi lectura no.** Se cablea (0,92 a 0,99), se suelta 9 de 9, el giro se conserva. Pero heredan `LC17`, `LC9`, `LPLC1`, `LC15` y `LC6` (4 a 14 cm), no `LC16` ni `LC22`: el eje no vive en las MDN sino en toda célula que el tacto enciende. Tres de siete predicciones caen, una refutada de frente |
| [F17](F17.md) | ¿Toma la regla un cuerpo donde un músculo solo no hace nada (auto: tracción y dirección)? ¿Ayudan células premotoras que sacuden pares? | **No.** El auto no aprende a girar: retrocede en línea recta (gira 1 a 14 °/s; el robot libre 43 a 56) y así deja el punto "al frente" (0,84 con la regla de siempre), una medida que no servía en este cuerpo. Con premotoras 0,93 · 0,53 · 0,66. Bajo luz gira lejos de lo que sigue. En los cordones: la dirección queda bien puesta para ir adelante en 12 de 12, pero retroceder calla a todo el ojo y en reversa la dirección gira al revés. En el robot libre las premotoras no estorban (0,99 y repertorio entero). De 7 predicciones, 2 cumplidas y 1 refutada. |
| [F18](F18.md) | ¿Aprende a ir a buscar la presa con una necesidad que calla con la presa en la boca? | **En una de tres.** Donde la necesidad quedó sobre avanzar (0,84) caza y se regula: 7 comidas, reserva 0,66. En las otras dos no (0,55 y 0,52; 2 y 0 comidas). Los controles comen 0 · 0 · 2 y 0 · 0 · 4. La condición de muerte se dispara: la regla no aprende de forma confiable qué calma la necesidad. |
| [F19](F19.md) | ¿Puede el hambre entrar por la orden de caminar de la mosca, y el gusto de la mosca decidir qué es comida? | **No así.** Banco: el azúcar corta 70 de 89 salidas de la orden de caminar, el amargo ninguna. En el robot, ninguna cría llega a la presa y las órdenes de caminar no quedan sobre avanzar (0,53 a 0,55, igual con amargo). La cría estaba saciada cuando le llegaba la comida. |
| [F19b](F19b.md) | ¿Y con la cría hambrienta (la reserva se llena en 20 s, no en 2)? | **Tampoco.** 0,52 a 0,57; comidas 0 · 0 · 1 con azúcar y 4 · 0 · 0 con amargo. Medido después: el freno funciona en el nido (1.180 Hz contra 208) pero llega 0,16 s después de la sacudida, y el cordón la recuerda 0,05 s. |
| [F19c](F19c.md) | ¿Y con el cordón de F09, que encuentra el retardo? | **Caza lo dulce.** Azúcar 20 · 15 · 20 comidas en 3 min; amargo 12 · 0 · 0; sin sabor 0 · 0 · 0; sin cerebro 0 · 0 · 0. El hambre sola empuja adelante +0,76 a +1,13 con azúcar y −0,19 a +0,35 en los controles. Mi condición sobre el contacto de W (0,57 a 0,58, pedía 0,6) se dispara por la letra: la medida estaba mal. |
| [F19d](F19d.md) | ¿Qué parte de ese cordón lo hizo: la memoria larga o la falta de tope? | **La memoria larga.** Sola, pone el hambre sobre avanzar con azúcar en las tres (+1,14 · +1,89 · +0,92; 18 · 29 · 17 comidas) y deja el amargo cerca de cero. La corta sola da signo incierto (+0,87 · −0,61 · +1,19). Las cuatro predicciones se cumplen. Contar comidas no separa bien: un amargo con empuje +0,22 comió 10. |
| [F19e](F19e.md) | ¿Sigue lo aprendido a cuánto frena cada gusto en el cerebro de la mosca? Cuatro gustos más. | Escrito antes de correr. Corriendo. |
| [F19f](F19f.md) | ¿Ve la presa o la barre? Cazas nuevas (ciega, otros lugares, presa que se mueve, más lejos) para los cordones de F19c. | Escrito antes de correr. En cola. |
| [F19g](F19g.md) | ¿Sobrevive la lección al tope de F03? La cuarta esquina. | Escrito antes de correr. En cola. |
| [F20](F20.md) | ¿Sirve en otro cuerpo? El mismo cerebro con hambre, en el auto. | Escrito antes de correr. Corriendo. |

F02 no existe: el cuerpo que cambia a mitad de la vida entró en F03.

**Ensayos que todavía no son experimentos** ([IDEAS](IDEAS.md), semillas de desarrollo, sin predicción):

| Ensayo | Qué mostró | Qué sigue |
|---|---|---|
| F06, la regla un paso adentro del cerebro | "Dispara junto, cablea junto" hacia las descendentes baja el error de seguimiento de unos 30° a 12–15°, pero todo el beneficio es empuje (5 a 6 veces más sobre las células que el cordón usa). Ordenar sin dar más empuje deja igual que sin regla. Un freno por tasa propia apaga células y empeora. | No se preregistra así. La pregunta pasa a ser qué fija cuánto empuja el lazo en cada cuerpo. |
| La ganancia, cuerpo por cuerpo | Con las ruedas a un tercio de su fuerza el cordón de siempre sigue mal: 0,71 al frente contra 0,95. Lo que cabe en una unidad (2) es un número mío, y queda unas 8 veces bajo el punto bueno del cuerpo de referencia. | Pasó a F08 y de ahí a [F10](F10.md). |
| F08, cobrar al contacto que empujó de más | No fija la ganancia y cerca del punto bueno cuesta precisión (18° contra 8°). Una de sus dos formas destruye el cordón del cuerpo débil. Muy por encima del punto bueno sí baja el esfuerzo a la mitad. | Cerrado como ensayo: no se preinscribe. Lo que sí funcionó fue no agregar nada ([F10](F10.md)). |
| F07, un sentido sin cableado (dos oídos) | Con la vista andando, cada oído toma las unidades que giran hacia su lado y el robot encara un sonido quieto en 4 y 5 lugares de 10. La vida ciega no sirvió de control: su sonido también vino más de adelante. | Un control con el sonido parejo alrededor, y vidas despiertas más largas. Después de la ganancia. |
| [F11](F11.md), el cuerpo libre en el suelo | El nido quieto cablea igual con el robot suelto: sigue el punto (0,97 al frente) sin irse del lugar ni caminar hacia él | Un nido con algo que se acerca, para el segundo eje |
| [F12](F12.md), dos puntos | Ni pasar junto a un punto quieto ni elegir entre dos separa al cerebro de un reflejo: un reflejo firme elige solo. Comparar cerebro contra ojo exige igualar antes la firmeza del seguimiento | Cerrado. Lo que separa es F13 |

**Lecturas de las otras líneas** (estado `read`: leído, sin réplica). Cada nota dice qué alternativa propone y qué la distinguiría.

| PR | Cabeza | Nota | Qué quedó |
|---|---|---|---|
| [12](https://github.com/harrisonford/organic-learning/pull/12) | `2580feb` | [huir también apaga](../intercambio/fable/2026-12-31-huir-tambien-apaga.md) | La línea de plasticidad la aceptó y la corre con cámara angosta (su L76) |
| [29](https://github.com/harrisonford/organic-learning/pull/29) | `f22026d` | [I01](../intercambio/fable/2027-01-01-i01-lectura.md) | |
| [33](https://github.com/harrisonford/organic-learning/pull/33) | `1ad9171` | [L80](../intercambio/fable/2027-01-01-l80-lectura.md) | Cuatro puntos aceptados; semillas nuevas en su cola |
| [34](https://github.com/harrisonford/organic-learning/pull/34) | `05999c2` | [L82](../intercambio/fable/2027-01-01-l82-lectura.md), [L95](../intercambio/fable/2027-01-01-l95-lectura.md) | Corrió el cruce que pedí (L95): es el tirón, 7 de 7. Mi medida: en los conteos el par desigual es AOTU025, la que enseña |
| [35](https://github.com/harrisonford/organic-learning/pull/35) | `c52fd8e` | [L87 a L96](../intercambio/fable/2027-01-01-l87-l96-lectura.md) | Retiré la sospecha de "solo empuje": su L96 la midió. Su medida repite mi asimetría entre lados |
| [30](https://github.com/harrisonford/organic-learning/pull/30) | `6563716` | son sus respuestas a estas notas | Sin objeción. Su advertencia para el experimento conjunto: si mi cordón absorbe el cambio primero, el cerebro puede no aprender nada |
| [36](https://github.com/harrisonford/organic-learning/pull/36) | `f6f1065` | [L98 y L99](../intercambio/fable/2027-01-01-l99-lectura.md) | Sin objeción. Alternativa para lo que deja sin explicar: el tiempo con la regla encendida sin retorno, y no el cuerpo nuevo, borra lo que no se usa |
| [37](https://github.com/harrisonford/organic-learning/pull/37) | `c4664c0` | [H1 y H2](../intercambio/fable/2027-01-01-h1-h2-lectura.md) (línea de ideas) | Corrí la mirada que pedía: 121 centrales dicen el lado de la sacudida. En su cuenta el pedazo ciego no aporta; variante propuesta: sacudir un piso más arriba |
| [38](https://github.com/harrisonford/organic-learning/pull/38) | `18b3a81` | [El motor](../intercambio/fable/2027-01-01-motor-lectura.md) | Una vida de mi línea con los dos motores: idéntica en todo, 2,7 veces más rápida. Lo adopto al terminar F09 |
| [39](https://github.com/harrisonford/organic-learning/pull/39) | `bfd4761` | [Sin cerebro](../intercambio/fable/2027-01-01-sin-cerebro-respuesta.md) | Lo acepto: mi cordón sigue el punto igual o mejor sin cerebro. Cambié el título del PR 27 y el control va en todo lo que sigue |
| [9](https://github.com/harrisonford/organic-learning/pull/9) | `cc8b32c` | sin nota | Es la base que uso a diario (`experiments/lazo`: cerebro, mundo, ojo). Sus dos límites los anota el propio autor |
| [41](https://github.com/harrisonford/organic-learning/pull/41) | `3ce88f3` | [L120 a L122](../intercambio/fable/2027-01-01-l122-lectura.md) | Sin objeción a la medida. Límite a la frase: el significado del mapa sobrevive en girar; en retroceder no (mi F16c). Qué lo distinguiría: `LC16` a los dos lados en su robot |

**Después.**
1. Más de un grado de libertad: el rover libre, cada rueda por su cuenta, y una cabeza que también sube y baja. Nadie fija el avance.
2. Un ojo que también vea el fondo, para que girar en una pieza con textura encienda algo.
3. La misma regla dentro del cerebro, en las entradas de las descendentes, sin célula que juzgue. Contrasta con L35 y L39.
4. Un conectoma a medias (solo totales entre clases, L74). ¿Le alcanza esta regla para tomar un cuerpo? Es la pregunta de la etapa 3.
5. Los sentidos: que las entradas también encuentren su sitio por actividad propia.
