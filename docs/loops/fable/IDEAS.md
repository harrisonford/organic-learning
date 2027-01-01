# Loop de Fable · ensayos que no son experimentos

Pruebas cortas con semillas de ensayo (1 a 3) y juguetes sin mosca. No son resultados: dicen qué vale la pena preregistrar y qué no.

## La regla, un paso más adentro (1 de enero de 2027)

**La pregunta.** Hasta aquí el cerebro no cambia: solo se forma el cordón. ¿Puede un mapa incompleto completarse solo con el cuerpo?
El caso que pruebo: se sabe quién le habla a las descendentes y con qué fuerza, pero no a cuál. Es lo que da un mapa por regiones.

**Dos reglas posibles para los contactos que llegan a las descendentes.**

1. *La del cordón, una capa más adentro.* La descendente dispara una ráfaga por sí sola; el contacto de la célula que dispara más después
   se debilita. En un juguete de 20 células de ojo y 12 de relevo arma el lazo desde un mapa revuelto: 0,83 al frente contra 0,32 con los
   motores apagados, también con el cuerpo invertido. En un juguete más parecido a la mosca (100 de relevo, ráfagas según lo cableado) casi
   no cambia nada en 10 minutos: cada ráfaga enseña solo los contactos de una célula. Pediría vidas de horas. Queda para después.
2. *Lo que dispara junto se conecta* (Hebb), con cada descendente llena desde que nace y cada célula que envía repartiendo sus cambios.
   En el nido quieto lo único que hace disparar juntas a las células es lo que vuelve de las sacudidas. Cada sacudida enseña todos los
   contactos a la vez. En el juguete grande el mapa revuelto se ordena (0,61 a 0,80) y recupera casi todo en 10 minutos.

**Lo que falló, y por qué.** Con la regla 2 sobre todos los contactos, dos de tres vidas de ensayo se encendieron en menos de un minuto:
descendentes a 180 Hz sin parar. Los contactos que crecieron son entre descendentes (uno pasó de 0,001 a 0,455 de lo que cabe en la célula):
dos células que disparan juntas se conectan, eso las hace disparar más juntas, y el lazo se sostiene solo. Este modelo de neurona no tiene
nada que lo frene. Sin los contactos entre descendentes no pasó en tres vidas de dos minutos (media 0,02 a 0,05 Hz, como sin la regla).

**Qué queda.** La regla 2 solo sobre contactos que vienen de células que no son descendentes. Es una restricción mía, no de la mosca, y así
se dirá. Primera vista, una vida de ensayo con el cerebro entero: 0,98 al frente a los dos minutos (sin la regla, F03 iba en 0,79). Es una vida.

**Fuentes** (según PubMed, leídos los resúmenes):
- Las neuronas del núcleo rojo de la rata recién nacida "fired phasically before twitching" y una parte responde después del movimiento:
  la sacudida "provides an opportunity for sensorimotor integration and activity-dependent development of topography"
  (Del Rio-Bermudez, Sokoloff y Blumberg 2015, [J Neurosci](https://doi.org/10.1523/JNEUROSCI.0564-15.2015)). Cortar el puente baja las
  sacudidas 76 % y deja las lentas, "thought to be contributed by local spinal circuits" (Kreider y Blumberg 2000,
  [Brain Res](https://doi.org/10.1016/s0006-8993(00)02518-x)). De ahí la regla 1: hay sacudidas que nacen arriba.
- En la pupa de la mosca hay actividad espontánea en todo el sistema visual mientras se forman las sinapsis, y "the activity of neurons that
  are synaptic partners in the adult was highly correlated during development" (Akin y otros 2019,
  [Neuron](https://doi.org/10.1016/j.neuron.2019.01.008)). De ahí la regla 2. No muestra que esa actividad ordene los contactos.
- Que una célula regule la suma de lo que recibe, cada sinapsis en proporción a su tamaño: Turrigiano y otros 1998,
  [Nature](https://doi.org/10.1038/36103). Allá la suma sigue a cuánto dispara la célula; aquí queda fija desde que nace, que es menos.

## Un sentido que la mosca no tiene cableado: oír (idea, 1 de enero, sin correr nada)

El robot puede tener oídos y el conectoma no trae nada para ellos. F05 muestra en ensayos que dos células que sienten el cuello entran al
cordón con la regla de siempre. ¿Entraría igual un oído?

**Una cuenta antes de probar.** Una célula que dispara según de dónde viene el sonido (más fuerte a su lado) sube y baja al dar la vuelta
entera: vuelve al mismo valor. Entonces, para un giro pequeño de la cabeza, lo que esa célula cambia promediado sobre todas las direcciones
de la fuente es cero: con la fuente adelante a la izquierda, girar a la izquierda la apaga; con la fuente atrás a la izquierda, la enciende.
Si en el nido el sonido viene de cualquier parte, la sacudida le da a la regla evidencia en los dos sentidos y no debería formarse nada.
Vale para cualquier sentido que diga *dónde* está algo. El ojo de esta línea se salva porque no dice dónde: dice *hacia dónde se mueve* en
el ojo, y un giro mueve todo el campo en el mismo sentido. El cuello de F05 se salva porque no da la vuelta entera.

**Lo que predice.** Con el sonido viniendo de todas partes, el cordón no toma el oído. Con el sonido viniendo sobre todo de adelante (un
nido con una sola entrada), sí, y despierto gira hacia el lado más fuerte, que lleva también al frente una fuente que está atrás.
Lo que el cuerpo puede aprender sacudiéndose depende de cómo es su nido. Sería F07, después de F05.

**En un juguete** (dos oídos, dos unidades, solo la regla del cordón, 5 minutos, 7 semillas): con el sonido en la mitad de adelante cada
oído toma la unidad que gira hacia su lado (0,61 a 0,90 de contacto, y 0,00 en la otra) en 7 de 7. Con el sonido alrededor entero, los
contactos quedan chicos y sin sentido fijo (0,00 a 0,19 en una, 0,00 a 0,29 en la otra). Con ±60° salen más grandes y con ±120° más chicos,
como dice la cuenta. Falta verlo en el robot, con el cerebro al lado.

**Biología** (según PubMed, leídos los resúmenes). Hay una mosca que caza por el oído: *Ormia ochracea* "localizes sound sources to within 2
degrees azimuth" (Mason, Oshinsky y Hoy 2001, [Nature](https://doi.org/10.1038/35070564)), y en el campo "flies preferred phonotaxis to a
forward source" (Lee, Elias y Mason 2009, [PNAS](https://doi.org/10.1073/pnas.0809886106)). En el grillo "auditory orientation emerges from
reactive motor responses to individual sound pulses" (Hedwig y Poulet 2004, [Nature](https://doi.org/10.1038/nature02787)): un reflejo, como
el que formaría el cordón. Ninguna dice cómo se forma ese reflejo.

**En el robot, sin cerebro** (dos oídos y el cordón, 5 minutos dormido, semillas de desarrollo, 02:48). Con el sonido en la mitad de
adelante *del mundo*: una vida cablea bien cada oído (0,37 a su lado, 0,05 al otro) y con eso solo sigue el punto 0,89 del tiempo y encara
un sonido quieto en 2,1 s, 10 de 10. La otra no cablea nada (0,10 y 0,11) y queda en 0,29, peor que quieto. La diferencia: dormido el robot
gira con cada sacudida, y "adelante del mundo" deja de ser adelante de la cabeza. Un nido no puede poner los sonidos adelante.

**Entonces, quién los pone adelante: el ojo.** Despierto, el robot gira hacia lo que ve, y lo que ve es lo que suena. El orden sale solo:
primero la vista encuentra los motores, después el oído aprende de dónde viene el sonido porque la vista ya lo dejó al frente. Y el oído
puede hacer algo que este ojo no: encarar algo que suena y no se mueve. En animales la vista calibra al oído (según PubMed): lechuzas criadas
con un oído tapado corrigen su error al destaparlo, pero "did not correct their auditory localization errors when deprived of vision"
(Knudsen y Knudsen 1985, [Science](https://doi.org/10.1126/science.4048948)); en el hurón "development of the auditory map is affected by
visual activity or by information about eye position" (King y otros 1988, [Nature](https://doi.org/10.1038/332073a0)). Son mapas del
cerebro medio de un ave y un mamífero, no un cordón: tomo el orden, no el mecanismo.

**Brazos del piloto** (`experiments/fable/f07.py`, en cola): `oido`; `ciega` (sin ojo toda la vida: nada pone el sonido adelante);
`ajena` (los oídos de otra vida); `sorda`; `suelta` (el sonido viene de otro lugar que el punto).
