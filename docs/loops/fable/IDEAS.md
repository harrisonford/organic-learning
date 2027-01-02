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

### Ensayo largo: lo que la regla 2 da es empuje, no orden (1 de enero, 04:40)

Vidas de 10 minutos dormidas en el nido, cuerpo `eje`, semillas de ensayo 1 y 2. "Revuelto": cada célula que no es descendente conserva
cuántos contactos hace sobre descendentes y con qué fuerza, y se sortea a cuáles. Examen: las tres rutas de siempre. Error: mediana del
ángulo entre la mirada y el punto. Empuje: lo que los contactos traen al final sobre lo que traerían los de nacimiento, con cada célula
disparando como disparó en la vida; la segunda cifra cuenta solo las descendentes que el cordón usa.

| Cerebro | Regla adentro | Semilla | Al frente (60°) | A menos de 30° | Error | Empuje, todas · las del cordón |
|---|---|---|---|---|---|---|
| revuelto | ninguna (solo el cordón) | 1 · 2 | 0,92 · 0,89 | 0,53 · 0,47 | 29° · 32° | 1 · 1 |
| revuelto | Hebb | 1 · 2 | 0,98 · 0,98 | 0,86 · 0,72 | 12° · 15° | 1,45 · 5,0 y 1,60 · 5,9 |
| revuelto | Hebb sin más empuje (`parejo`) | 1 · 2 | 0,93 · 0,88 | 0,56 · 0,48 | 27° · 31° | 0,84 · 0,99 y 0,82 · 1,00 |
| revuelto | ninguna, contactos 1,3 y 1,7 veces más fuertes | 1 · 2 | 0,95 · 0,92 | 0,56 · 0,57 | 27° · 26° | |
| entero | Hebb | 1 | 0,99 | 0,82 | 18° | 1,67 · 5,4 |
| entero | Hebb sin más empuje | 1 | 0,95 | 0,61 | 21° | 0,72 · 0,98 |

`parejo` es la misma regla con un tope: una descendente nunca recibe más empuje que el que le traerían sus contactos de nacimiento. Ordena
igual (los contactos de cada descendente pasan de venir de los dos lados de la cabeza a venir de uno: 0,13 a 0,49), y no sirve de nada: queda
como el cordón solo.

**Lectura.** En este cuerpo la mosca sigue la velocidad del punto y se queda atrás unos 30°. Lo que Hebb arregla es eso, y lo arregla
empujando cinco veces más a las descendentes que el cordón usa. No es que el cerebro revuelto se ordene. Subir todos los contactos por igual
1,7 veces ayuda poco: el empuje tiene que caer en esas células. Dos cosas en contra de la regla tal como está: no tiene freno (con el cerebro
entero las descendentes pasan de 0,02 a 0,6 Hz dormidas en 10 minutos) y el freno que probé antes, que cada célula vuelva a cuánto disparaba
en su primer minuto, apaga las células que casi no disparaban y deja peor que sin regla (0,53 a 0,64 al frente contra 0,83, semilla 1).

**Lo que cambia.** La pregunta ya no es cómo se ordena el mapa, es qué fija cuánto empuja el lazo en cada cuerpo. Hoy es un número mío
(lo que cabe en una unidad motora, 2). Un cuerpo débil pide más y uno fuerte o lento pide menos. La mosca lo mide: en vuelo sujeto compara
sus pulsos de giro con lo que ve moverse y "adjusts its internal gain so as to keep the total gain constant" (Wolf y Heisenberg 1990,
[J Comp Physiol A](https://doi.org/10.1007/BF00188119), según PubMed, resumen). En la larva de pez cebra hay células que llevan esa
cuenta: las de serotonina del rafe responden "phasically to swim-induced visual motion, but little to motion that is not self-generated" y
su actividad sostenida "stores the learned efficacy of motor commands and adapts future locomotor drive for tens of seconds" (Kawashima y
otros 2016, [Cell](https://doi.org/10.1016/j.cell.2016.09.055), según PubMed, resumen; antes Ahrens y otros 2012,
[Nature](https://doi.org/10.1038/nature11057)). Lo contrario no sirve aquí: una motoneurona de mosca que recibe más se vuelve menos
excitable (Baines y otros 2001, [J Neurosci](https://doi.org/10.1523/JNEUROSCI.21-05-01523.2001); Mee y otros 2004,
[J Neurosci](https://doi.org/10.1523/JNEUROSCI.2282-04.2004), según PubMed, resúmenes), y en un cuerpo débil el error dura más, llega más
empuje y esa regla bajaría la fuerza justo donde falta.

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

**Primer piloto con cerebro** (semillas de ensayo, 5 minutos de nido y 5 despierto, 04:50). Con la vista andando el punto queda al frente
casi todo el tiempo (0,93 a 1,00 por minuto) y cada oído toma las unidades que giran hacia su lado: 0,14 y 0,16 contra 0,03 y 0,01 al otro
(semilla 1); 0,11 y 0,13 contra 0,01 y 0,01 (semilla 2). Son contactos chicos: llegan cuando las unidades ya están llenas de descendentes.
Con eso encara un sonido quieto en 4 y 5 lugares de 10 (este ojo no ve un punto quieto) y con el ojo cortado sigue el punto 0,65 del tiempo
(0,54 a 0,59 antes de despertar; quieto da 0,56).

**El control no sirvió.** La vida ciega también cableó los oídos hacia su lado (0,14 y 0,18 contra 0,06 y 0,02), aunque encara mal (1 de 10,
los dos lados le quedaron disparejos). En esa vida el sonido estuvo en la mitad de adelante 0,65 del tiempo: la ruta del punto pasa más por
el frente del mundo y un robot ciego casi no gira. No es "sonido de todas partes". Antes de preregistrar, el control tiene que ser un sonido
repartido parejo alrededor de la cabeza, y las vidas despiertas más largas. Queda detrás de la pregunta de la ganancia.

## Por qué un acto empujado por el cerebro no sirve de evidencia (1 de enero, 05:00, sin correr nada)

Pensé en una regla que aprendiera despierta de lo que el cordón hace por sí mismo, por el orden en el tiempo: si la célula dispara, la
unidad actúa y la célula se calla, el contacto se guarda. No la voy a probar, por esto. Con un ojo que solo ve movimiento, darle la espalda
al punto calla a las células igual que encararlo. Las vidas de G8 lo muestran: con el cuerpo invertido y el cordón viejo el robot gira en
contra hasta dejar el punto atrás (error 88° a 126° en las tres vidas) y ahí se queda quieto 0,66 a 0,73 del tiempo, sin nada que ver y sin nada que
aprender. Para la célula, ese giro también "actuó contra lo que la hacía disparar". Una regla que premie eso fija la huida.

Lo que rompe el empate es la sacudida: un pulso que el estímulo no causó. Girar un poco en contra mueve el punto hacia atrás en el ojo y
las células disparan; girar un poco a favor no. Por eso la evidencia limpia sale de pulsos propios y no de actos empujados, y por eso
despierto cuesta: el punto pasa poco rato a la vista. La mosca hace lo mismo en vuelo: mide con sus pulsos de giro (Wolf y Heisenberg 1990,
arriba). Y hay moscas que huyen de la raya en vez de fijarla (Ilius, Wolf y Heisenberg 1994,
[J Neurogenet](https://doi.org/10.3109/01677069409167279), según PubMed, resumen: "some even trying to fly away from it (antifixation)").

## Cuánto empujar: la ganancia del lazo, cuerpo por cuerpo (1 de enero, 05:25)

**Lo medido** (`f06`, brazo `cordon` con `scale`; semilla de ensayo 1, cerebro entero, 10 minutos de nido sin tope de lo que cabe en una
unidad). Después examino el mismo cordón con todos sus contactos multiplicados. Error: mediana del ángulo entre la mirada y el punto.
`flojo`: las dos ruedas a un tercio de su fuerza. `tardio`: las órdenes llegan 100 ms tarde.

| Cuerpo | Contacto por unidad tras 10 min | ×0,5 | ×1 | ×2 | ×4 | ×8 | ×16 |
|---|---|---|---|---|---|---|---|
| `eje` | 3,3 a 3,7 | 34° | 30° | 24° | 17° | **14°** | 15° (esfuerzo 0,47 contra 0,31) |
| `flojo` | 2,3 a 3,0 | 42° | 38° | 34° | 30° | 24° | 20° |
| `tardio` | 0,4 a 1,0 | 51° | 49° | 46° | 39° | 33° | 24° |

Al frente (a menos de 60°) con ×1: `eje` 0,99, `flojo` 0,80, `tardio` 0,61. Con ×16: 0,99, 0,99 y 0,93.

**Lectura.**
- El contacto crece parejo con el tiempo dormido (2,1 a los 5 minutos, 3,4 a los 10 en `eje`) y nada lo para salvo mi número (2).
- En los tres cuerpos, más empuje es mejor seguimiento hasta muy arriba. En `eje` el codo está cerca de ×8, unos 27 de contacto por
  unidad: trece veces mi número. Pasado el codo gasta más y no sigue mejor.
- El cuerpo débil necesita más contacto que el normal para lo mismo, y con la regla de hoy recibe menos: sus sacudidas mueven menos la
  imagen y dan menos evidencia. La regla va al revés de lo que el cuerpo pide.
- El cuerpo lento casi no cablea. La marca que deja una sacudida dura 50 ms y lo que ella causa le llega después de 100. No es un asunto
  de empuje: es que la ventana de la regla es más corta que el retardo del cuerpo. Queda anotado aparte.
- Dejar el reflejo encendido en el nido (que el cordón empuje mientras duerme) no cambia nada a esta ganancia: 2,8 a 3,0 de contacto
  contra 3,3 a 3,7, y el mismo examen.

**Una regla sin ese número** (`experiments/fable/f08.py`, ensayo). Las sacudidas siguen siendo lo único que crea contacto. Despierto, una
unidad actúa porque hay células que la empujan. Si justo después de ese acto dispara una célula que no tiene contacto en la unidad (la que
dispararía su propia sacudida: el acto se pasó de largo), lo que la regla de la sacudida le habría quitado a esa célula se lo quita a los
contactos que acababan de empujar, a cada uno según su parte. Una sacudida no la empujó nadie y no la paga nadie. No hay constante nueva:
la cuenta es la misma de la regla de siempre.

Es lo que hace la mosca en vuelo sujeto (Wolf y Heisenberg 1990, arriba): mide sus pulsos contra lo que ve y ajusta su ganancia para que
el total quede igual. Y es la forma conocida del aprendizaje del cerebelo de los vertebrados: lo que acaba de estar activo se debilita
cuando llega la señal de error. Aquí la señal de error no es una célula aparte: son las células que el propio acto hizo disparar.

**En un juguete** (una mirada que gira, un punto, dos células que solo ven el punto alejarse del frente, dos unidades;
40 minutos despierto con sacudidas). Contacto donde queda, naciendo con 0,5 y con 64:

| Cuerpo del juguete | Codo medido (contacto) | Nace con 0,5 | Nace con 64 |
|---|---|---|---|
| normal | cerca de 4 | 2,7 | bajando, 4,4 a los 40 min |
| tres veces más fuerte | 1 a 2 | 1,4 | 1,5 |
| 100 ms de retardo | 2 a 4 | 2,0 | bajando lento, 36 a los 40 min |
| a un tercio de fuerza | no alcanza al punto ni con 64 | sube lento, 2,8 | 61,5: nunca se pasa, nadie cobra |

Cada cuerpo queda cerca de su codo sin que nadie se lo diga, y fuerza por contacto queda parecida (3 × 1,4 y 1 × 2,7). Dos límites ya
a la vista: un cuerpo que no puede pasarse de largo no tiene freno, y bajar desde muy arriba es lento. Piloto en la mosca, en cola.

### Primer piloto en la mosca (06:05): no fija un nivel en 20 minutos, pero poda, y lo que poda importa

Semilla de ensayo 1. Cinco minutos de nido, todos los contactos multiplicados por un factor (hace las veces de una infancia más larga,
y no es lo mismo), y 20 minutos despierto siguiendo el punto, con sacudidas. Contacto: media por unidad motora.

| Cuerpo | Nace con | Cobro | Contacto al despertar → a los 20 min | Pagado por minuto, al inicio → al final | Examen: error, esfuerzo, giro |
|---|---|---|---|---|---|
| `eje` | ×4 | sí | 8,4 → 9,1 | 0,23 → 0,13 | 24°, 0,19, 54 °/s |
| `eje` | ×64 | sí | 132 → 115 | 2,7 → 0,6 | **15°, 0,30, 77 °/s** |
| `eje` | ×64 | no | 135 → 136 | nada | **14°, 0,70, 123 °/s** |
| `flojo` | ×4 | sí | 6,3 → 8,0 | 0,24 → 0,11 | 35°, 0,10, 30 °/s |
| `flojo` | ×64 | sí | 101 → 91 | 1,05 → 0,47 | 25°, 0,17, 55 °/s |
| `torre` | ×16 | sí | 55 → 49 | 1,21 → 0,36 | 16°, 0,28, 69 °/s |

**Lo que no pasa.** El contacto no llega a un nivel en 20 minutos. Desde abajo sube muy lento (las sacudidas crean unos 0,2 por minuto
despierto) y desde arriba baja lento (lo que se paga no depende de cuánto contacto hay). A esta velocidad el encuentro, si existe, toma
horas. Y sin cobro, con mucha ganancia, las sacudidas casi no crean nada: el reflejo anula lo que la sacudida causa.

**Lo que sí pasa, y no lo esperaba.** Con el mismo punto de partida, el cordón que pagó sigue igual de bien (15° contra 14°) con menos de
la mitad del esfuerzo (0,30 contra 0,70) y girando 77 °/s en vez de 123 para un punto que va a 75. Perdió solo el 15 % del contacto. El
que no pagó oscila. Y al doble de fuerza el que pagó baja a 11° con esfuerzo 0,36; el que no pagó, a cualquier fuerza, queda en 14° a 15°
con esfuerzo 0,50 a 0,84.

**Qué podó.** No bajó todo parejo. Comparado célula por célula con su gemelo sin cobro:

| Tipo de descendente | Contacto que conserva |
|---|---|
| DNp31, las dos | 0,04 y 0,06 |
| DNae002, derecha e izquierda | 0,16 y 0,40 |
| DNa02 izquierda · derecha | 0,77 · 0,98 |
| DNa16 | 0,81 y 0,91 |
| DNa06, DNa15, DNa03, DNa13, DNa11, DNa04, DNge033, DNg75 | 1,00 |

Las que cobran y las que pagan son las mismas: las cuentas de una unidad vienen todas de células cableadas para girar al otro lado
(1,00 en las cuatro unidades; nada de células sin contacto), y sobre todo de DNp31, DNae002 y aSP22. Son dos grupos que se contestan uno
al otro: el acto que empuja uno hace disparar al otro. El cobro apaga ese vaivén y deja intactas a las que siguen al punto. La DNa02, que
en la mosca es la que gira hacia un lado, es la que más contacto tiene y casi no paga.
De lo cobrado, 0,69 a 0,77 ocurre sin ninguna sacudida cerca: no es un efecto de que una unidad se sacuda mientras la empujan.

**En otros cuerpos poda otras células** (comparando la vida que pagó poco con la que pagó mucho, que es más débil que un gemelo): en
`flojo` bajan DNg111 (0,031 → 0,006 del contacto) y DNg97 (0,058 → 0,032), y DNae002 queda igual. Una vida por cuerpo.

**Cómo queda la idea.** Empezó como "quién fija la ganancia" y lo que muestra es otra cosa: despierto, el cordón se poda con lo que sus
propios actos causan. La sacudida dice hacia dónde debe girar cada célula; el uso despierto saca a las que empujan de más en ese cuerpo.
Falta ver el curso natural, sin multiplicar contactos (en cola, con la regla ocho veces más rápida), gemelos sin cobro en cada cuerpo, y
un control donde se cobre lo mismo pero repartido a todos.

### Segundo piloto (06:40): cerca del punto bueno el cobro cuesta precisión, y sin cobro la vigilia sola mejora el cordón

Misma semilla. La regla ocho veces más rápida (η = 4 en vez de 0,5) hace las veces de una vida ocho veces más larga; no se multiplican
contactos. Cinco minutos de nido y 20 despierto.

| Cuerpo | Cobro | Contacto: tras el nido → a los 20 min | Examen tras el nido | Examen al final: error, esfuerzo, giro | El mismo cordón ×0,5 · ×2 (error, esfuerzo) |
|---|---|---|---|---|---|
| `eje` | no | 16,9 → 27,5 | 17°, 0,25, 66 °/s | **8°**, 0,60, 97 °/s | 9°, 0,33 · 8°, 0,78 |
| `eje` | forma 1 | 16,9 → 19,0 | igual | 18°, 0,20, 56 °/s | 26°, 0,16 · 11°, 0,25 |
| `eje` | forma 2 | 16,9 → 18,8 | igual | 18°, 0,21, 57 °/s | 25°, 0,16 · 12°, 0,25 |
| `flojo` | forma 1 | 12,7 → 10,2 | 31°, al frente 0,96 | **53°, al frente 0,55** | 50° · 50° |
| `flojo` | forma 2 | 12,7 → 22,0 | igual | 32°, al frente 0,97 | 35° · 29° |
| `torre` | forma 2 | 28,1 → 33,3 | 11°, 0,29 | 12°, 0,24 | 23°, 0,19 · 9°, 0,28 |

Forma 1: cobran las células que no tienen contacto en la unidad. Forma 2: cobran las que las sacudidas de esa unidad hacen disparar.

1. **El cobro no fija un nivel.** Con cobro el contacto sigue subiendo en todas las vidas menos la que se rompe. Lo que se paga por
   minuto queda constante (cerca de 1) y las sacudidas crean más que eso.
2. **Cerca del punto bueno el cobro cuesta precisión.** En `eje`, 18° con cobro contra 8° sin él, con un tercio del esfuerzo. El resultado
   del primer piloto (mismo error con la mitad del esfuerzo) vale muy por encima del punto bueno, no aquí. A igual esfuerzo (0,25) el
   cordón que pagó sigue mejor que el del nido (11° a 12° contra 17°), así que no es solo pérdida; falta la curva completa de error contra
   esfuerzo para compararlos bien.
3. **La forma 1 se desboca en el cuerpo débil.** Una unidad que pierde contacto pasa a contar a sus propias células como ajenas, ellas le
   cobran, y pierde más. La unidad 1 cae de 12 a 6 entre los minutos 7 y 9 y después caen otras dos. Es un defecto de esa forma de decidir
   quién cobra; la forma 2 no lo tiene. Queda descartada.
4. **Lo que no esperaba: sin cobro, seguir sacudiéndose despierto baja el error de 17° a 8°.** Y no es solo más contacto: el mismo cordón a
   la mitad de fuerza (contacto 13,8, menos que tras el nido) da 9° con esfuerzo 0,33 y gira a 74 °/s para un punto que va a 75. Lo que se
   aprende siguiendo al punto sirve más, por unidad de contacto, que lo que se aprende en el nido.
5. **Ese crecimiento se frena solo.** En la vida sin cobro lo que se gana por minuto baja de 0,8 a 0,35 mientras el contacto sube de 18 a
   27. Con contacto 135 (primer piloto, regla lenta) quedaba en 0,03 por minuto, que a esta velocidad serían 0,24. Cuando el reflejo
   cancela lo que la sacudida causa, la sacudida deja de enseñar. No llega a cero: el reflejo no puede cancelar el primer instante.

**Cómo queda.** La regla candidata del cobro no hace lo que se le pedía. Lo más simple que queda por probar no agrega nada: la regla de
siempre durante toda la vida, sin tope de contacto, y el reflejo como su propio freno. Es además lo que Wolf y Heisenberg describen: la
mosca ajusta su ganancia comparando sus propios pulsos de giro con lo que ve. Predice que un cuerpo débil, cuyas sacudidas tardan más en
ser canceladas, termina con más contacto que uno normal. El freno que falta contra el vaivén puede salir de la misma regla si hay células
que miran más atrás: cuando el lazo se pasa de largo, un rato después de la sacudida la célula dispara más, y eso le quita contacto.
Piloto en cola (`vigilia`): `eje`, `flojo` y `tardio`, 40 minutos despiertos sin cobro, con una y con cuatro formas de mirar atrás.

### Tercer piloto (07:17): la regla de siempre, toda la vida y sin tope, acomoda tres cuerpos en tres niveles

Misma semilla, η = 4, cinco minutos de nido y 40 despierto. Sin cobro, sin tope de contacto, una sola forma de mirar atrás. Es el cordón de
F03 sin su límite.

| Cuerpo | Examen tras el nido | Examen a los 40 min | Contacto: nido → 40 min | Crece por minuto: primeros 5 → últimos 5 | El mismo cordón ×0,5 · ×2 |
|---|---|---|---|---|---|
| `eje` | 17°, al frente 0,99 | **8°**, esfuerzo 0,69, gira 104 °/s | 16,9 → 32,8 | 0,8 → 0,2 | 8°, 0,44 · 8°, 0,83 |
| `flojo` | 31°, al frente 0,96 | **14°**, esfuerzo 0,19, gira 60 °/s | 12,7 → 39,3 | 1,1 → 0,45 | 17° · 13° |
| `tardio` | 41°, al frente 0,62 | **10°**, al frente 0,99, gira 85 °/s | 3,3 → 19,2 | 1,0 → 0,12 | 21° · 16°, gira 152 °/s |

1. **Tres cuerpos, tres niveles, y los tres siguen bien.** El débil termina con más contacto que el normal y es el que más sigue
   creciendo. El tardío termina con menos y casi se detiene. Es el orden que pide la idea de que el reflejo frena a la regla cuando
   cancela sus propias sacudidas: al débil le cuesta más cancelarlas; el tardío empieza a oscilar antes.
2. **El tardío queda justo bajo su límite.** Con la mitad del contacto se queda atrás (21°) y con el doble oscila (152 °/s). Nadie le dijo
   dónde parar.
3. **El normal se pasa.** Sigue igual de bien (8°) con un cuarto a la mitad del contacto y mucho menos esfuerzo: ×0,25 da 11° con esfuerzo
   0,26. A los 40 minutos gira a 104 °/s para un punto que va a 75. El freno existe pero llega tarde para este cuerpo.
4. **El tardío no llega derecho.** Pasa 13 minutos peor que quieto (al frente 0,22 a 0,6), llega a 1,00 en el minuto 17, recae diez
   minutos y se asienta desde el 33. Ocho minutos estables al final no alcanzan para decir que se queda ahí.
5. **Lo aprendido despierto vale más que lo del nido.** En `eje`, un cuarto del cordón final (contacto 8,2) da 11° con el mismo esfuerzo
   con que el del nido (contacto 16,9) daba 17°.

Es una semilla y la regla acelerada ocho veces. Falta una segunda semilla, el control donde la regla oye a otra vida, el cordón con el
tope de F03 durante toda la vida, y una vida a la velocidad normal para ver que acelerar no cambia el curso.

### Segunda semilla y una cautela (09:04): se repite, pero el porqué no está probado

Semilla 2, mismo diseño, con el código de F10 (`vida`): error final 7°, 15° y 13° en `eje`, `flojo` y `tardio`; contacto 32,4 · 39,3 · 18,3
(la semilla 1 dio 32,8 · 39,2 · 19,2). El tardío esta vez sale del nido bien (al frente 0,98), pasa diez minutos en 0,57 a 0,62 y se
asienta. Termina algo pasado de su punto: gira a 110 °/s y con la mitad del contacto da el mismo error a 75 °/s.

**Lo que una sacudida causa**, medido en las vidas grabadas (espigas agregadas de 40 a 300 ms después de la sacudida, en las células
cableadas al giro contrario): `eje` 1,64 → 0,18; `flojo` 1,21 → 0,18; `tardio` 2,12 → 2,31. En dos cuerpos el reflejo cancela la sacudida
al final. En el tardío no, y aun así su contacto deja de crecer (0,92 → 0,19 por minuto). La cancelación no puede ser toda la historia.

**Puede ser ruido.** Repetí la regla sobre la grabación. Despierto, la evidencia a favor y en contra de cada contacto son grandes y casi
iguales (en `tardio`, 4,2 contra 4,6 por minuto; en `eje`, 1,5 contra 1,0), porque las células disparan por el punto que se mueve y no solo
por las sacudidas. Una cuenta que sube y baja al azar y no puede pasar de cero crece igual, y crece cada vez más lento. En la prueba de
humo, una vida que oía a otra ganó tanto contacto en un minuto como una que se oía a sí misma. Así que "el contacto crece y se frena" no
distingue un freno de un paseo al azar.

**Lo que sí distingue**, en cola antes de escribir predicciones: `ajena` (la regla oye a otra vida: solo ruido) y `suelta` (despierto sin
reflejo: señal sin nada que la cancele). Si `ajena` crece como `vida`, el nivel no es algo que el cuerpo encuentre. Si `suelta` crece más
que `vida`, el reflejo frena. Otra posibilidad que no había considerado: el cordón que sigue mejor hace que las células disparen menos, y
con eso cambia menos.

### Los controles, una semilla (10:00): lo que el cuerpo fija es el orden, no la cantidad

Semilla 1, misma vida de 5 + 40 minutos. Los números y las predicciones están en [F10](F10.md).

| Cuerpo | `vida` | `ajena` (oye a otra vida) | `suelta` (sin reflejo despierto) | `tope` (el límite de F03) |
|---|---|---|---|---|
| `eje` | 8°, contacto 33, gira 104 °/s | | 11°, contacto 60, gira 77 °/s | |
| `flojo` | 14°, contacto 39 | | 22°, contacto 46 | 48°, al frente 0,61 |
| `tardio` | 10°, contacto 19, al frente 0,99 | 93°, contacto 16, **al frente 0,29** | 101°, contacto 24, **al frente 0,34** | 52°, al frente 0,56 |

1. **La cantidad de contacto no es lo que el cuerpo encuentra.** Oyendo a otra vida el tardío junta casi el mismo contacto (16 contra 19),
   con la misma forma de frenarse, y termina huyendo. Lo que dije a las 07:17, que cada cuerpo encuentra su nivel, no se sostiene así.
   Lo que cambia con el retorno propio es el orden: contacto de un solo lado 0,94 a 0,97 en `eje` y `flojo`, 0,54 a 0,67 en `tardio`,
   0,41 oyendo a otra vida.
2. **El reflejo sí le quita a la regla parte de lo que aprende.** Sin reflejo el contacto crece más en los tres cuerpos (60, 46 y 24 contra
   33, 39 y 19), y en `eje` y `flojo` lo que una sacudida causa cae 9 y 7 veces al final de una vida con reflejo. Es un freno parcial: no
   detiene el crecimiento.
3. **Al cuerpo lento lo endereza actuar.** Con el reflejo puesto termina en 10° a 13°. Sin reflejo, u oyendo a otra vida, huye. No sé
   todavía qué lo protege: una posibilidad es que los contactos que mantienen el punto a la vista son los que siguen recibiendo señal.
4. **Con el tope, vivir despierto desordena el cordón** (de un solo lado 0,34 a 0,42). El tope achica todo cuando algo crece, y el ruido
   de estar despierto va reemplazando lo ordenado.
5. **Dormir en un mundo que se mueve** (`suelta` en `eje`): 17° → 11° sin oscilar. Si se sostiene, hay una forma de aprender sin actuar
   que sirve al cuerpo normal y no al lento.
6. **Acelerar la regla no es neutro.** La señal se acumula con el tiempo y el azar con su raíz: ocho veces más rápido deja unas 2,8 veces
   más ruido por parte de señal. F10 lo mide con una vida cuatro veces más lenta.

### El cuerpo libre: la regla haría un estabilizador, no un perseguidor (idea; medido solo el ojo)

Con el rover suelto en el piso, una sacudida también avanza o retrocede. La regla deja cada célula sobre los motores que la callan.
¿Qué pasa con avanzar? Medido solo con el ojo dado, sin cerebro (Hz sumados que entran a las LC10a, punto a 0,55 m):

| El punto | Al frente | A 20° | A 45° |
|---|---:|---:|---:|
| Se acerca a 0,3 m/s | 1.520 (los dos ojos) | 1.224 | 496 |
| Se aleja a 0,3 m/s | 592 | 658 | 650 |
| Se escapa del frente a 75 °/s | 1.289 (un ojo) | 1.145 | 1.102 |

El ojo dado responde a un punto que se acerca de frente casi tanto como a uno que se escapa de lado, y en los dos ojos a la vez.

**Lo que predice la regla.** Si las descendentes que hoy cablea heredan eso, en el cuerpo libre quedarán también sobre las unidades que
retroceden: el robot encararía al punto y **se alejaría cuando crece**. Mantener distancia, no perseguir. Nadie se lo pediría.

**Lo que dice de fondo.** La regla no tiene propósito propio: cablea cada célula a lo que la calla. Seguir un punto sale porque las
células que oye disparan cuando el punto se escapa. Para que un cuerpo se acerque a algo hace falta una célula que dispare mientras eso
falta y calle al alcanzarlo (hambre, olor que sube, presa chica y lejana). El propósito estaría en qué células llegan al cordón, y la
regla sería la misma. Calza con la escalera de presa y hambre. Sin correr nada todavía: primero F09 y F10.

**Lo que dice la mosca, y un límite de la regla.** Según PubMed:

| Fuente | Qué muestra | Qué le dice a esta línea |
|---|---|---|
| Bidaye y otros 2020 ([doi](https://doi.org/10.1016/j.neuron.2020.07.032)) | La descendente P9 "drives forward walking with ipsilateral turning", recibe de neuronas visuales y de las que promueven el cortejo, y hace falta para perseguir a la hembra | En la mosca acercarse lo hace una célula que dispara **con** el objetivo a la vista. Avanzar no la calla: la enciende más. Ese contacto mi regla no lo puede formar nunca |
| Hindmarsh Sten y otros 2021 ([doi](https://doi.org/10.1038/s41586-021-03714-w)) | El estado interno sube la ganancia de LC10a: "once amplified by P1-mediated arousal, almost fully specifies a male's tracking" | La ganancia del seguimiento la pone un estado del cerebro, momento a momento, y no solo el tamaño de los contactos del cordón. Toca a F10 |
| Kim, Fitzgerald y Maimon 2015 ([doi](https://doi.org/10.1038/nn.4083)) | En vuelo, las neuronas visuales reciben en cada giro propio una señal motora "with a sign and latency appropriate for suppressing each targeted cell's visual response to the turn" | La mosca borra lo que vuelve de sus giros voluntarios. Una regla que aprende de lo que vuelve solo tendría las sacudidas, que nadie anuncia |

**El límite.** "Queda lo que calla a la célula" solo forma reflejos que estabilizan. El cordón de la mosca también tiene contactos en que
el acto aumenta lo que enciende a la célula (perseguir, acercarse, comer). Para esos hace falta otro principio. Dos candidatos con
biología: que quien se calle sea una célula de necesidad (hambre) y no la que ve el objetivo; o una tercera señal que diga "esto fue
bueno". Ninguno probado aquí.

### Cuánto se lee una sacudida (10:40, vidas guardadas del ensayo, semilla 2)

Lo que una sacudida causa en las células que la corregirían, en desviaciones de lo que pasa en un momento cualquiera sin sacudida.
Primeros 10 minutos despierto, separando las sacudidas por cuánto disparaban esas células en los 260 ms de antes (tercios).

| Cuerpo | Tras un rato en calma | Tercio medio | Con las células ya disparando |
|---|---:|---:|---:|
| `eje` | 0,36 | 0,42 | 0,31 |
| `flojo` | 0,10 | 0,09 | 0,17 |
| `tardio` | **0,20** | 0,11 | **0,04** |

1. **Una sacudida sola casi no se lee.** Ninguna pasa de media desviación. La regla aprende porque suma cientos.
2. **En el cuerpo tardío se lee cinco veces mejor en calma.** Sería la razón de que actuar lo enderece: cuando ya sigue al punto, la imagen
   está quieta y sus sacudidas se leen; cuando lo pierde, se dejan de leer y el azar manda. Un círculo que sirve en las dos direcciones.
   Es una vida y la separación es indirecta. F10 guarda dónde está el punto en cada paso para medirlo de verdad.
3. **Trampa que casi dejo en una predicción.** Si se eligen las sacudidas por lo que pasaba antes (calma, o el punto al frente), las células
   disparan más después aunque no haya sacudida: tras la calma vuelve el ruido. Sin restar sacudidas simuladas, eso se lee como efecto
   (+2 a +9 espigas de pura vuelta a la media). P5 de F10 quedó enmendada por esto antes de correr.
4. **Idea, sin correr.** En la cría de rata lo que vuelve de una sacudida dormida enciende el cerebro y lo que vuelve de un movimiento
   despierto no (Tiriac y otros 2014, abajo). Aquí equivaldría a que una sacudida dada mientras la unidad ya empuja por orden del cerebro no
   deje marca. Lo miraría después de F10, junto con el ciclo de dormir.

### Qué podría detener el contacto: dormir (idea, nada corrido)

Con la regla de F03 el contacto de una célula, sumado sobre sus unidades, nunca baja: lo que pierde en una unidad lo gana en otras, y lo
que llega a cero se queda en cero. Lo único que achicaba era el tope, que era mío y que despierto desordena. Sin tope, el contacto solo
puede subir. Si F10 confirma que no hay nivel (P6), falta algo que achique.

La mosca lo tiene, y es dormir. Según PubMed:

| Fuente | Qué muestra |
|---|---|
| Bushey, Tononi y Cirelli 2011 ([doi](https://doi.org/10.1126/science.1202839)) | En tres circuitos de la mosca "synapse size or number increases after a few hours of wake and decreases only if flies are allowed to sleep" |
| Gilestro, Tononi y Cirelli 2009 ([doi](https://doi.org/10.1126/science.1166673)) | Proteínas de la sinapsis altas tras la vigilia y bajas tras el sueño, en todo el cerebro de la mosca; "sleep was necessary for their decline" |
| de Vivo y otros 2017 ([doi](https://doi.org/10.1126/science.aah5982)) | Ratón: la sinapsis se achica cerca de 18 % tras dormir, en proporción a su tamaño, "sparing synapses that were large" |
| Tiriac, Del Rio-Bermudez y Blumberg 2014 ([doi](https://doi.org/10.1016/j.cub.2014.07.053)) | Cría de rata: lo que vuelve de una sacudida dormida enciende el cerebro; lo que vuelve de un movimiento despierto, no |

**La idea.** Un ciclo: despierto el contacto crece como en F10; dormido, en el nido quieto, todo contacto se achica en una proporción fija
y las sacudidas reordenan sin el ruido de la vigilia. El nivel sería donde lo que se gana en un día iguala lo que se pierde en una noche.
Como lo que se gana depende del cuerpo (el reflejo le quita a la regla parte de lo que aprende, y más cuanto más fuerte es), el nivel
saldría distinto en cada cuerpo con una sola proporción para todos. Esa proporción sería un número nuevo; el 18 % del ratón es el único
medido que conozco.

**Lo que hay que mirar antes de gastarse en esto.** Si el contacto desordenado del cuerpo tardío está en contactos chicos (entonces achicar
en proporción, perdonando a los grandes, lo limpia) o repartido igual. Y la cuarta fuente calza con algo que ya vimos: el nido enseña
limpio porque está quieto, y despierto el retorno de los propios actos llega mezclado con todo lo demás.

### Lo mismo con cuatro formas de mirar atrás (07:47): mirar más atrás no frena, quita el freno

Misma vida, y cada célula con una de cuatro formas de mirar atrás al azar (50 a 200 ms).

| Cuerpo | Examen tras el nido | A los 40 min | Contacto: nido → 40 min | Crece por minuto: primeros 5 → últimos 5 | El mismo cordón ×0,25 |
|---|---|---|---|---|---|
| `eje` | 22° | 12°, esfuerzo 0,40, gira 79 °/s | 11,9 → 27,4 | 0,5 → 0,35 | 22° |
| `flojo` | 34° | 28°, gira 46 °/s | 8,6 → 28,5 | 0,8 → 0,37 | 32° |
| `tardio` | **19°, al frente 0,98** | 20°, esfuerzo 0,64, **gira 167 °/s** | 8,8 → 29,6 | 0,7 → 0,45 | **13°**, gira 89 °/s |

1. **En el nido sirve:** el cuerpo tardío despierta siguiendo bien (0,98 al frente, contra 0,62 con una sola forma) y no pasa la media hora
   mala.
2. **Despierto no frena.** Yo esperaba que mirar más atrás viera el rebote del lazo y quitara contacto. Pasa lo contrario: el contacto
   crece casi sin frenarse, el tardío pasa su límite y termina oscilando (167 °/s), peor que con un cuarto de su contacto (13°).
   Con una sola forma se detenía en 19 y quedaba en 10°.
3. **En el débil cuesta caro:** 28° contra 14° con una sola forma.

Una lectura, sin probar: el freno funciona cuando el reflejo alcanza a cancelar lo que la sacudida causa *dentro* del tiempo que el
contacto la recuerda. Un recuerdo largo en un cuerpo lento siempre ve la consecuencia antes de que el reflejo llegue. Para probarla hay que
medir lo que una sacudida causa al inicio y al final de la vida; F10 guarda las sacudidas para eso.

### El retardo, en el nido: ramas que recuerdan la sacudida por distinto tiempo (`tiempo`, 06:43)

Diez minutos de nido, η = 0,5, sin tope, semilla 1. En este ensayo cada célula tenía una sola forma de mirar atrás, al azar entre cuatro:
una cadena de 1 a 4 etapas de 50 ms.

| Cuerpo | Formas | Contacto | Al frente · error | Con los contactos ×4 | Reparto del contacto, de la forma corta a la larga |
|---|---|---|---|---|---|
| `tardio` | una | 0,55 | 0,57 · 54° | 0,47 · 64° | |
| `tardio` | cuatro | 1,71 | **0,78** · 36° | **0,99** · 17° | 0,07 · 0,21 · 0,43 · 0,29 |
| `eje` | cuatro | 2,33 | 0,98 · 32° | 0,99 · 23° | 0,34 · 0,38 · 0,24 · 0,04 |

El cuerpo que responde tarde se cablea, y el contacto se va solo a las formas largas; en el cuerpo normal, a las cortas. Nadie le dice al
cordón cuánto tarda su cuerpo. La fuente es Suvrathan, Payne y Raymond 2016: en el cerebelo el tiempo de la plasticidad calza con el
retardo de la señal, y las células difieren en el intervalo.

Dos cosas cambian para el experimento ([F09](F09.md), en preparación). Repartir las formas al azar por célula deja tipos con una sola
célula por lado cojos de un lado; ahora cada contacto tiene las cuatro ramas y aprende en cada una a un cuarto de la velocidad. Y el juguete
de una célula avisa de un costo: en un cuerpo normal, una rama larga sola llega cuando la célula ya rebotó y cablea al revés.

### Cuánto cuerpo alcanza un nido, y dos maneras de alcanzar más (13:26, ideas; nada corrido)

Después de [F13](F13.md) y [F14](F14.md). El nido con un ojo deja con cuerpo a 50 de las 1.303 células de salida. Lo no vivido pasa solo por esas 50. [F15](F15.md) prueba la manera obvia de alcanzar más: otro sentido dado y un nido que ejercite otro eje. Hay dos maneras más, y ninguna está probada.

**1. Que el sentido del propio cuerpo haga el trabajo.** En un animal cada sacudida vuelve al cerebro por los sensores del músculo, no por el ojo. El cerebro de la mosca tiene esas entradas: las células que suben desde el cordón, muchas directo sobre las descendentes. El robot tiene sensores en cada rueda y en el cuello. Si entraran por ahí, cada célula de salida tendría algo propio que apagar y no haría falta un sentido externo por eje. El problema es el espejo del que ya resolví: a qué células que suben va cada sensor. También nace en blanco. Una regla posible, del mismo espíritu: se queda el contacto de entrada que cierra un lazo que se frena a sí mismo. Con los dos extremos en blanco cualquier par coherente sirve; lo que rompe el empate es el mapa de adentro, que ya une ciertas células que suben con ciertas que bajan. Fuente por buscar antes de nada: qué se sabe de las ascendentes de la mosca y la marcha.

**2. Que lo ya cableado se extienda a lo que dispara con ello.** Dormido y sin sentidos, con el cerebro movido al azar, una célula de salida sin contacto que dispara junto con las que ya empujan una unidad se suma a ese empuje. No abre un eje nuevo: agranda los que hay. Podría arreglar `LC9`, que el cableado a mano gira bien y el cordón aprendido no. Riesgo conocido de esta línea: "dispara junto, cablea junto" sin freno hace crecer la ganancia (ensayo F06, más arriba).

Lo que mediría en las dos: cuántas de las 1.303 salidas quedan con cuerpo, y si lo no vivido que pasa por las nuevas sale con el signo de la mosca.

## Sacudidas de a pares (1 de enero, no tomada todavía)

[F15](F15.md) falló porque una rueda sola gira: acercarse o alejarse lo mueve el par. En las crías de rata las sacudidas vienen en grupos de articulaciones (Blumberg y otros 2013). Se podría dejar que dos unidades se sacudan juntas a veces, cualquier par, sin elegir cuál. No la tomé primero porque [F16](F16.md) llega al mismo eje por el camino que usa la mosca (el tacto) y sin tocar las sacudidas. Si F16 sale, esta queda para ejes que ningún tacto enseña.

## Cuántas células de salida alcanzan los sentidos del propio cuerpo (1 de enero, 14:57; banco, sin predicción)

`suben.py` dispara, de a una, cada línea por la que un cuerpo le avisa al cerebro de la mosca: los 649 tipos de células que suben del cordón y de células de tacto de la cabeza, los dos lados a 100 Hz. Cuenta qué células de salida responden sobre 5 Hz.

- 285 líneas hacen responder al menos a una célula de salida; 83, a diez o más.
- Entre todas alcanzan **600 de las 1.303** células de salida. Los quince tipos visuales del banco, juntos, 340. El ojo del nido (`LC10a`), 55.
- Solo tres líneas encienden las células de caminar hacia atrás (MDN) sobre 5 Hz: `AN_LAL_1` (44), `AN_multi_63` (9, el par del tacto de la mosca) y `AN_multi_52` (7). La cuenta de las tres es de la línea de ideas, sobre este mismo archivo.

**Lo que sugiere.** Con el ojo solo, el robot le da cuerpo a una célula de salida de cada veinticuatro. La mosca tiene casi la mitad de su salida al alcance de lo que su cuerpo siente. Darle al robot sentidos de su propio cuerpo (tacto, y lo que sus ruedas hacen) puede valer más que darle más ojos: [F15](F15.md) agregó un ojo y no ganó nada; [F16](F16.md) agregó un parachoques y ganó un eje.

**La puerta** (palabra de la línea de ideas). En F16 lo que ordenó cuánto retrocedía cada tipo visual fue cuánto enciende las MDN (+0,74), no cuánto comparte con todo lo que el tacto enciende (+0,17). Un eje no sería el conjunto de salidas que el nido alcanzó sino unas pocas células, y lo no vivido entra si llega a esas. [F16c](F16c.md) lo pone a prueba.

**Un límite del ojo dado.** Puse mi ojo de crecimiento sobre `LC16` y `LC6` y acerqué cosas de verdad: la pelota, una pelota grande, una pared, hasta 1 m/s. Lo mejor enciende unas 60 de 276 células sobre 20 Hz (11 Hz de media). La luz por programa enciende las 276 a 100 Hz. Con este ojo, lo que se viene encima llega diez veces más débil y las MDN no disparan. Es un límite del ojo que puse, no del cordón ni del mapa; hace falta un ojo de crecimiento más fiel para ver la conducta sin luz por programa.

## ¿Le dice el cerebro a un sensor dónde enchufarse? (1 de enero, 15:39; banco, negativo)

El parachoques lo enchufé yo en un par de células que suben. Busqué si el cerebro podía decirlo: si al ver algo que se viene hace disparar alguna de sus propias líneas del cuerpo, un sensor que dispare a la vez encontraría su línea solo. Antes de correr esperaba pocas líneas, y el par del tacto entre las diez primeras con probabilidad 0,15.

Con cada tipo visual encendido a los dos lados (100 Hz), de las 649 líneas disparan 0 a 3 (`AN_SPS_IPS_6`, `AN_SPS_IPS_3`, `AN_GNG_40`, `AN_multi_27`). El par del tacto, nunca. En este mapa las células que suben reciben en el cordón del cuerpo, que no tenemos. **Por este camino, no.** Qué sentido va en qué línea sigue dado a mano.

## Cuánto hay que encender para que las MDN disparen (1 de enero, 15:19; banco)

`LC16` y `LC6` a los dos lados: 276 células a 50 Hz dan 25 Hz en las MDN; 138 a 100 Hz, 27; 83 a 100 Hz, cero; 28 a 200 Hz, cero. Es un umbral duro. Mi ojo de crecimiento, con una pelota o una pared que se vienen de verdad, enciende unas 60 células sobre 20 Hz: cinco veces por debajo. Con el ojo puesto sobre `LC17`, `LPLC1` y `LC6`, los cordones de F16c piden retroceder un octavo de lo que piden con la luz por programa (6 a 9 contra 47 a 76; los cordones sin tacto, 2 a 3), y lo que más dispara es la fibra gigante (40 a 50 Hz): en este modelo lo que se viene encima pide salto antes que retroceso.

## Dónde vive la mano del hambre (2 de enero, 01:33; mirada al mapa, sin predicción)

`mano_mapa.py` dispara las `CL210` por lado a 100 Hz, sin ojo, y lee por los siete cordones de F22 qué células de salida llevan el giro. Después cuenta contactos directos.

- Las siete juntas piden derecha (−59, en unidades de esta cuenta). Las tres izquierdas solas, −41. Las cuatro derechas solas, −4.
- Contactos directos sobre células de salida: las tres izquierdas ponen 19 en su lado y 99 en el otro. Las cuatro derechas, 74 en su lado y 126 en el otro. Las izquierdas cruzan casi todo; las derechas no. Si las derechas fueran el espejo de las izquierdas sobrarían unos 55 contactos de 318.
- La mano va repartida en muchas parejas. En varias dispara un solo lado: `DNge007` (3 Hz izquierda, 45 derecha), `DNge006` (0 y 16), `DNge026` (0 y 13). En otras disparan los dos y más el derecho: `DNg75` (26 y 48), `DNg13` (24 y 39), `DNa06` (23 y 34). Estas últimas están en el camino del ojo: el cordón les enseñó bien "la derecha gira a la derecha", y el hambre enciende más a la derecha.
- En dos parejas las dos células piden derecha (`DNge033`, `DNg100`): ahí la mano es del cordón, no del disparo.

**Lo que sugiere.** Una diferencia chica entre los dos lados del mapa se vuelve una mano grande porque el modelo es de todo o nada: una célula bajo el umbral no dispara nada y su gemela dispara 45 Hz. No sé si esos contactos de más son de esta mosca o del armado. Las moscas de verdad tienen mano propia, la conservan de por vida y no se hereda; el complejo central la modera (Buchanan, Kain y de Bivort 2015, en [FUENTES](FUENTES.md), revisado a las 01:42). En este modelo el complejo central casi no llega al cuerpo ([F39](F39.md)).

**Lo que no hago.** Emparejar los lados a mano. Es un arreglo del mapa, no una regla del cordón, y [F42](F42.md) ya mostró que con las cuatro derechas solas el robot sigue a los dos lados en 5 de 7.

## ¿Trae el cerebro su propia señal de lo bueno y lo malo? (2 de enero, 01:45; banco, negativo)

La regla del cordón solo premia lo que apaga a la célula: centra y aparta, no acerca. En la mosca lo bueno y lo malo lo enseñan células de dopamina (las PAM el premio, las PPL1 el castigo). Si el azúcar las encendiera en el modelo, un cordón podría usar esas células como la señal de que algo estuvo bien, sin que nadie se lo diga. Antes de correr esperaba que el azúcar subiera alguna PAM con probabilidad 0,3.

`valor.py`: azúcar (32 células del gusto) y amargo (42) a 100 Hz, con y sin hambre, dos sorteos.

- **Las 307 PAM y las 16 PPL1 no disparan nunca**: 0 Hz con azúcar, con amargo, con hambre o sin ella. Las 216 de octopamina tampoco responden al azúcar. **Por este camino, no**: en este modelo el gusto no llega a las células que en la mosca enseñan.
- De las células de salida con transmisor modulador (12 de dopamina, 10 de octopamina, 65 de serotonina) responden dos tipos. `DNg34` (octopamina, la derecha) cae de 17 a 1 Hz con azúcar si hay hambre: es el freno de siempre. `DNpe007` (serotonina) sube de 0 a 47 Hz (derecha) y a 15 (izquierda) con amargo y no con azúcar, con hambre o sin ella.

**Lo que deja.** Una célula que baja al cordón y dispara solo con lo amargo. No sé qué hace en la mosca ni si su transmisor está bien puesto (el de las descendentes a veces es una conjetura del mapa). No la uso hasta saberlo.

## El signo de avanzar hacia lo que se ve (2 de enero, 03:38; abierto)

Lo que dejó el día ([F47](F47.md) a [F51](F51.md)): la fuerza del ojo es una constante puesta a mano y de ella colgaba "el estado abre el seguimiento"; más ojo hace mirar mejor y cazar peor; el ojo dado responde más que a nada a una presa grande y cercana, y por ahí la regla aprende a apartarse.

Tres caminos con animal detrás, ninguno corrido:

- **La vista de la comida calla el hambre.** Según PubMed, en el ratón "the sensory detection of food is sufficient to rapidly reverse the activation state of these neurons... before any food is consumed" ([Chen et al. 2015](https://doi.org/10.1016/j.cell.2015.01.033), resumen). En [F18](F18.md) escribí "doy menos que eso": el hambre solo calla en la boca. Con la regla de siempre, un hambre que baja cuando la presa se ve más le daría contacto a avanzar en cada acercamiento, no solo en cada comida. Riesgo que veo: el hambre también es lo que empuja; si calla entera al ver la presa cerca, el robot se para antes de llegar. En el ratón otra cosa sostiene el comer.
  Aviso de la línea de plasticidad (2 de enero, su `look_seen`): lo que el ojo dice ver (`world.Motion.seen`) tiene el máximo al frente, es plano de 27° a 45° y vuelve a subir pasados los 70° a 80°. Un alivio atado a ese número premiaría también girar alejándose. Mi regla no oye ese número; esta idea sí lo usaría.
- **El ojo sube con el propio movimiento** (propuesta de la línea de ideas, su H24). Según PubMed, la ganancia de las células de movimiento de la mosca cambia con el estado de marcha (Maimon et al. 2010; Chiappe et al. 2010, citados por esa línea; no los leí yo). Medido en las de campo entero, no en las `LC10a`.
- **Un ojo más fino.** El entorno de F51 no separó lejos de cerca con 13 filas de 5°. La preferencia de tamaño de las `LC10a` (15° a 30°) pide un ojo con más filas. El ojo es de la base común; lo propondría a la línea que la mantiene.

**Lo que no hago.** Poner el signo del avance a mano, ni subir o bajar constantes hasta que cace.

## Que cada sentido ajuste su propia fuerza (2 de enero, 04:29; abierto, nada corrido)

La fuerza del ojo es una constante puesta a mano y de ella cuelga mucho ([F49](F49.md) a [F52](F52.md)). En la mosca esa fuerza no es fija. Según PubMed (búsqueda hecha por un agente; las citas textuales son suyas, yo no abrí los artículos):

- **Rápido, en la vía del movimiento.** La ganancia de Mi1 cambia "by a factor of ~4", "on the scale of 100–200 ms", según el contraste reciente de la propia célula ([Matulis et al. 2020](https://doi.org/10.1016/j.cub.2019.11.077)). Otra parte la divide la actividad de las vecinas, en unos 30° a 40° ([Drews et al. 2020](https://doi.org/10.1016/j.cub.2019.10.035)).
- **En células columnares de la lóbula.** Las `LC11` se adaptan rápido y por posición; su modelo divide la entrada por su propia copia lenta, con 300 ms ([Tanaka y Clark 2020](https://doi.org/10.1016/j.cub.2020.04.068)). El movimiento de campo entero baja la ganancia de varias `LC` ([Turner et al. 2022](https://doi.org/10.7554/eLife.82587)). De las `LC10a`, nada encontrado.
- **Lento, en la sinapsis** (propuesta de la línea de ideas, su H27). En el lóbulo antenal la corriente de una sinapsis "is matched to the size of its dendritic arbor" ([Kazama y Wilson 2008](https://doi.org/10.1016/j.neuron.2008.02.030)); en el músculo, la neurona suelta más "within minutes" si le bloquean los receptores ([Frank et al. 2006](https://doi.org/10.1016/j.neuron.2006.09.029)).

- **Dónde pone la mosca la ganancia que cambia con el estado** (aviso de la línea de plasticidad, su L155; según PubMed, leído por esa línea y no por mí): de `LC10a` a las células de giro hay dos caminos, uno grueso por `AOTU025` y uno fino por `AOTU019`, una célula inhibidora por lado que oye el frente y cuya ganancia sube con la excitación y la velocidad ([Collie et al. 2025](https://doi.org/10.1101/2025.04.23.650240)). Los dos están en el mapa. Si algo ha de subir el ojo con el estado, el animal lo hace ahí y no en el ojo entero.

**Lo que me frena.** Un ajuste lento hacia un ritmo fijo devuelve cualquier ojo al de siempre por construcción: cambia una constante por otra (el ritmo al que apunta), aunque sea una sola para todos los sentidos. El rápido sí predice algo: menos ganancia ante la presa cercana, que enciende mucho y sostenido, y más ante la bola lejana. Pero pide elegir dónde va, con qué tiempo y con qué piso, y no hay dato de las `LC10a`. No lo corro hasta poder fijar eso de antemano.

## Un cordón que nace de a poco (2 de enero, 06:41; abierto, nada corrido)

[F53](F53.md): lo último que se aprende queda, y la cría hace lo contrario. Algo guarda lo que aprende primero. La línea de ideas propone (su H30) que sean los nacimientos: lo primero queda en células que maduraron y lo nuevo lo aprenden células nacidas después. Sus fuentes, según PubMed (resúmenes leídos por esa línea, no por mí): en la médula del pez cebra las neuronas nacen en orden y quedan en capas ([McLean y Fetcho 2009](https://doi.org/10.1523/JNEUROSCI.3277-09.2009)); en la larva de mosca la conexión va con cuándo nació la célula ([Mark et al. 2021](https://doi.org/10.7554/eLife.67510)); las neuronas recién nacidas son blandas y el circuito maduro es estable ([Ge et al. 2007](https://doi.org/10.1016/j.neuron.2007.05.002)).

Calza con lo que Kris pide para todo el proyecto: que el nacimiento de neuronas sea parte del modelo, con reglas locales y sin calendario dado. Hoy el cordón de esta línea nace entero: todas las ramas de todos los contactos existen desde el primer paso y ninguna madura.

**Cómo lo haría, y qué falta leer antes.** Células entre las de salida y las unidades, que nacen donde llega una señal que ninguna célula blanda puede tomar, aprenden con la regla de siempre mientras son jóvenes y dejan de cambiar al madurar por uso. Sin calendario: nace donde hace falta. Antes de construir: qué dice la biología sobre cuándo madura una célula de la médula (ventana por edad o por uso) y sobre qué llama a un nacimiento.

**Lo que predice la cuenta de la línea de ideas:** protegería la mitad (el avance que el ojo quita) y no la otra (el retroceso que agrega), salvo que la lección nueva vaya a células distintas.

## Un cuerpo que tira, despierto (2 de enero, 07:37; propuesta de la línea de plasticidad, nada corrido)

La línea de plasticidad le enseña a su cerebro un cuerpo que tira a 120°/s y ve que esa lección es lenta, es un solo empuje que se corre y no guarda dos cuerpos (su L153). Me avisa de dónde lo aprende la mosca. Según PubMed (resúmenes leídos por esa línea, no por mí): una mosca sujeta aprende a girar a un lado solo por lo que le pasa al girar, y ese aprendizaje necesita una proteína en las motoneuronas del ala, no en el cerebro ([Ehweiner, Duch y Brembs 2024](https://doi.org/10.12688/f1000research.146347.2)). O sea, del lado del cordón.

Lo que ya tengo cerca: cuerpos con una rueda débil o que responden tarde, con la regla puesta despierto ([F03](F03.md), [F10](F10.md)). Lo que no tengo: un tirón que gira el cuerpo todo el tiempo, y un sentido del propio giro (las propuestas H25 y H28 de la línea de ideas).

**La prueba sería:** el robot libre despierto, con la regla puesta, y el cuerpo tirando a un lado; medir a cuántos grados queda la bola y si al quitar el tirón queda sobrante. Va después del cordón que nace de a poco, porque los dos tocan lo mismo: qué guarda el cordón cuando el cuerpo o los sentidos cambian.

### Lo que dice la biología (leído por un agente el 2 de enero, 07:40; según PubMed; yo no abrí los artículos)

**Cuándo deja de cambiar.**
- El reflejo de retirada de la rata se afina por uso entre los días 10 y 21 ("completely blocked by anesthetizing the tail") y queda "adult-like at P20-25"; quitarle el tacto a un adulto "failed to affect" el reflejo ([Waldenström et al. 2003](https://doi.org/10.1523/JNEUROSCI.23-20-07719.2003); [Holmberg y Schouenborg 1996](https://doi.org/10.1113/jphysiol.1996.sp021379)). Es el mismo sistema de donde sale la regla del cordón: **se afina con uso y después se cierra**.
- En las motoneuronas de la larva de mosca el cambio de dendritas se acaba a las 8 horas ("no remodeling occurring at 8 h ALH or beyond"), y lo cierra una vecina: quitar los astrocitos lo alarga ([Ackerman et al. 2021](https://doi.org/10.1038/s41586-021-03441-2)). La señal del cierre es local.
- Una neurona nacida en el adulto tiene su ventana blanda por edad de la célula: "a critical period between 1 and 1.5 months of the cell age" ([Ge et al. 2007](https://doi.org/10.1016/j.neuron.2007.05.002)).

**Quién nace primero.** En la médula del pez cebra "neurons driving the fastest, most powerful swimming in larvae develop first" y las del nado lento aparecen después ([McLean y Fetcho 2009](https://doi.org/10.1523/JNEUROSCI.3277-09.2009)).

**Qué llama a un nacimiento y quién sobrevive.**
- En la médula del pez cebra adulto, dos semanas de ejercicio triplican las células nuevas; la acetilcolina de las neuronas que mueven activa a las progenitoras y el GABA las tiene quietas ([Chang et al. 2021](https://doi.org/10.1038/s41467-021-25052-1)). **El nacimiento lo llama el uso del lugar.** Nacimientos llamados por una señal sin dueño: no se encontró.
- Nacen de más y mueren las que no encuentran blanco: en el pollo sobreviven 6 de cada 10 motoneuronas y una pata extra salva más ([Hamburger 1975](https://doi.org/10.1002/cne.901600408); [Hollyday y Hamburger 1976](https://doi.org/10.1002/cne.901700304)). En las nacidas en el adulto la mitad muere dentro de una ventana, y sobrevivir depende de su propia actividad en esa ventana ([Petreanu y Alvarez-Buylla 2002](https://doi.org/10.1523/JNEUROSCI.22-14-06106.2002); [Tashiro et al. 2006](https://doi.org/10.1038/nature05028)).

**El diseño que sale de ahí, sin calendario.** Células entre las de salida y las unidades, en camadas:
1. nacen donde las unidades se mueven (el uso llama);
2. cada una es blanda un tiempo de su propia edad y después no cambia;
3. la que no se usó en su ventana muere.

**Lo que hay que decir como dado:** el largo de la ventana contra el largo de la vida (en el animal, días o semanas; aquí, minutos) y cuánto uso llama a una camada. **La prueba:** las vidas de [F53](F53.md). Si con camadas el orden de la cría (ojos cerrados primero) conserva el empuje, los nacimientos son lo que guarda. Por la cuenta de la línea de ideas, esperaría que guarde la mitad.

## Un ojo graduado delante del cerebro de disparos (09:39 del 2 de enero; abierto, nada corrido)

[F59](F59.md): el lóbulo óptico del modelo de disparos no lleva un objeto hasta la salida. La línea de ideas mostró que en tasas graduadas el mismo cableado sí lo lleva hasta las `LC10a`, con su lugar, aunque muy chico.

**La idea.** Dejar el lóbulo óptico en tasas (como son esas células en la mosca) y el resto del cerebro en disparos: lo que el lóbulo graduado dice en las células que salen de él (todas las `LC`, `LPLC` y demás, no solo las `LC10a`) entra como tasa de disparo a esas mismas células del cerebro. Sería un ojo hecho del cableado de la mosca y no de una cuenta mía, con todo el repertorio visual de una vez y viendo también lo quieto.

**Lo que habría que poner a mano, y es mucho:** cuánto se amplifica lo que llega (entra 1 y llega 0,003 a 0,010) y los tiempos de cada célula, sin los cuales no hay movimiento. Una red afinada para eso existe en la literatura, pero afinada con descenso de gradiente, que este proyecto no usa. Por eso no es el paso siguiente.

## Los frenos de la primera estación del olfato (13:02 del 2 de enero; abierto, nada corrido)

[F60](F60.md): con el olfato a su tasa de reposo el modelo queda unas diez veces más activo que la mosca. Según PubMed, la mosca tiene ahí dos frenos que el modelo no tiene: inhibición sobre las terminales del olfato que crece con la entrada total ([Olsen y Wilson 2008](https://doi.org/10.1038/nature06864)) y sinapsis que se agotan con el uso ([Kazama y Wilson 2008](https://doi.org/10.1016/j.neuron.2008.02.030)).

**Por qué el modelo no puede frenar.** Las neuronas del olfato se disparan por programa (`hz=`) y nada del cerebro las toca. Lo mismo vio la línea de plasticidad en el ojo: `TuTuAa` le devuelve un freno a las `LC10a` en la mosca y aquí no actúa.

**Dos formas, de menos a más trabajo.**
1. **Un número medido.** Bajar por igual lo que las neuronas del olfato mandan, hasta que las que siguen queden en lo medido en reposo (1 a 5 Hz). Es un solo número y sale de una medida, no de un puntaje. Solo vale para el reposo: con un olor, los dos frenos cambian con la entrada. Lo que se probaría sin haberlo ajustado: la tasa de reposo de las células de salida (medido, 3,1 ± 1,9 Hz).
2. **El freno del mapa.** Las neuronas locales ya tocan a las del olfato en el conectoma. Para que actúen, una célula de sentido tendría que recibir su estímulo como entrada ruidosa bajo el umbral y no como disparo forzado. El motor no lo hace: hay que agregárselo. Serviría igual para el ojo.

No es el paso siguiente: primero el cordón que nace y muere ([F61](F61.md)).

## Una señal del mapa de "se me va" (13:02; de la línea de plasticidad, su L169; abierto)

`TuTuAa` (una célula por lado) dispara más cuando la cosa se aleja del frente que cuando viene, en todo el campo y en los 14 tramos medidos: a 30°/s, 56 a 120 Hz al alejarse y 0 a 21 al venir; a 90°/s, 100 a 166 y 0 a 37 (rango corregido por esa línea a las 13:05; el primero que anoté era solo de 30°/s). Es una señal de cómo va la persecución que el mapa ya trae. Para esta línea: podría decirle al cordón despierto si lo que hizo sirvió, sin un número puesto por el programa. Su medida, no la mía.
