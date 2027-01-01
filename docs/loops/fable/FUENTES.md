# Loop de Fable · fuentes y cómo se leyeron

Leído el 31 de diciembre de 2026 por un agente de búsqueda; las citas entre comillas de las dos primeras tablas las comprobé después,
una por una, en el texto que bajó. **[T]** texto completo, **[R]** solo resumen.

## De dónde sale la regla

| Fuente | Animal | Qué muestra | Hasta dónde llega |
|---|---|---|---|
| Petersson, Waldenström, Fåhraeus y Schouenborg 2003, [Nature 424:72](https://doi.org/10.1038/nature01719) **[R]**; detalles de la [tesis del primer autor](https://lup.lub.lu.se/record/466034) **[T]** | rata, crías dormidas de 12 a 17 días | Un soplo de aire unos 40 ms después de cada sacudida de la cola, 2 h al día. Si cae en el lado equivocado, el reflejo de retirada empeora 9,2 % por sesión. Si no va atado a la sacudida, nada cambia. | Se midió la conducta, no sinapsis. El soplo en el lado correcto no mejoró de forma significativa. |
| La misma tesis **[T]** | modelo | "a reversed type of Hebbian learning (with the postsynaptic activity in reflex interneurons preceding the afferent input)". "connections from skin areas from which stronger tactile input is received after a twitch will weaken". | Las sinapsis del modelo van de interneuronas del asta dorsal a interneuronas del reflejo. No son entradas descendentes. |
| Waldenström y otros 2003, [J Neurosci 23:7719](https://doi.org/10.1523/JNEUROSCI.23-20-07719.2003) **[T]** | rata, 10 a 21 días | Los errores de retirada bajan de 64 % a menos de 10 %. Anestesiar la cola lo impide; quitar solo el dolor, no. En adultos no pasa. | La regla es "tentatively proposed": se debilita la conexión "receiving increased mechanoreceptive input" y se refuerza la que recibe menos. |
| Heisenberg, Wolf y Brembs 2001, [Learn Mem 8:1](https://doi.org/10.1101/lm.8.1.1) **[T]** | mosca adulta, vuelo sujeto | "Continue a behavior that reduces, and abandon a behavior that increases, the deviation from the desired state." Con el acople invertido, la mosca "learns in the course of 40 min to shift the stripe to the front". | Es una regla de conducta. Los mismos autores: por sí sola "is not suited to produce motor learning". |
| Tiriac y otros 2014, [Curr Biol 24:2136](https://doi.org/10.1016/j.cub.2014.07.053) **[T]** | rata, 8 a 10 días | La corteza motora responde a lo que sigue a una sacudida del sueño y no a los movimientos de vigilia. | Muestra paso de señal, no cambio de sinapsis. |

## En contra, o que la limita

| Fuente | Qué dice |
|---|---|
| Crisp, Evers y Bate 2011, [J Neurosci 31:10445](https://doi.org/10.1523/JNEUROSCI.0346-11.2011) **[T]** | Embrión de mosca. Apagar solo las motoneuronas en el período sensible, sin movimiento, no retrasa la coordinación: "patterned sensory input in response to early, immature movement sequences does not contribute directly to the maturation of central networks". |
| Carreira-Rosario y otros 2021, [Curr Biol 31:5341](https://doi.org/10.1016/j.cub.2021.08.022) **[T]** | Embrión de mosca. El movimiento frena la actividad de la red. Un cambio de conexiones es solo una hipótesis de los autores. |
| Cellini y otros 2024, [Curr Biol 34:68](https://doi.org/10.1016/j.cub.2023.11.045) **[R]** | Mosca adulta en vuelo. Con el acople invertido el reflejo al fondo sigue igual durante 30 minutos. No todo lazo se adapta. |
| Ehweiner, Duch y Brembs 2024, [F1000Research 13:116](https://doi.org/10.12688/f1000research.146347.2) **[T]** | Aprender a preferir un giro necesita aPKC en motoneuronas del ala. Es aprendizaje con castigo, no calibración por lo que vuelve del propio movimiento. |

**En una línea.** La regla es de la médula de la rata, y allí está propuesta, no vista en la sinapsis. En la mosca adulta existe como regla de
conducta. En el embrión de mosca hay un resultado en contra. Ningún animal tiene un cordón para ruedas: que se forme así es la hipótesis.

## Qué hace cada descendente en la mosca

| Célula | Efecto | Cómo se supo | Fuente |
|---|---|---|---|
| DNa02 | giro hacia su lado | activación de un lado, imagen, registro | [Yang y otros 2024](https://doi.org/10.1016/j.cell.2024.08.033) **[T]**, [Rayshubskiy y otros 2025](https://doi.org/10.7554/eLife.102230) **[T]** |
| DNa01 | acompaña el giro hacia su lado, poca ganancia | imagen y registro; sin activación de un lado | los mismos |
| DNg13 | giro hacia el lado del soma | corriente inyectada, los dos signos | Yang 2024 |
| DNb05 | acompaña el giro hacia su lado | solo imagen | Yang 2024 |
| DNb06 | acompaña el giro hacia el lado contrario | solo imagen | Yang 2024 |
| DNp09 | avance con giro hacia su lado; también inmovilidad | activación de un lado, silenciado | [Bidaye y otros 2020](https://doi.org/10.1016/j.neuron.2020.07.032) **[T]** |
| MDN | marcha atrás | activación y silenciado | [Bidaye y otros 2014](https://doi.org/10.1126/science.1249964) **[R]** |
| oDN1 | inicia el avance | activación | [Sapkal y otros 2024](https://doi.org/10.1038/s41586-024-07854-7) **[T]** |

Que oDN1 sea DNg97 viene solo de tablas de nombres, sin fuente primaria leída.

## Trabajo cercano

| Trabajo | Interfaz motora | Aprende |
|---|---|---|
| Marques, Bharadwaj e Iida 2014, [PLoS Comput Biol](https://doi.org/10.1371/journal.pcbi.1003653) **[T]** | pierna simulada, sin conectoma | sacudidas y regla anti-Hebb forman los reflejos; las ganancias finales se ajustaron a mano |
| Enander, Loeb y Jörntell 2022, [J Neurophysiol](https://doi.org/10.1152/jn.00242.2021) **[T]** | médula simulada, sin conectoma | sacudidas al azar y regla de Hebb |
| Der y Martius 2015, [PNAS](https://doi.org/10.1073/pnas.1508400112) **[R]** | robots simulados, sin conectoma | regla diferencial sin meta |
| Eon Systems, nota de marzo de 2026, sin revisión | mosca simulada; descendentes elegidas a mano | nada |
| "The cyborg fly", [arXiv:2611.31644](https://arxiv.org/abs/2611.31644) **[R]**, sin revisión | cuerpo con actuadores cambiados; interfaz fija tomada de anotaciones | nada |
| [arXiv:2611.09930](https://arxiv.org/abs/2611.09930) **[R]** | mosca simulada | solo sinapsis del cuerpo pedunculado, con castigo inyectado |

No se encontró ningún trabajo que una un conectoma real a un cuerpo ajeno con una interfaz motora que se arme sola. La búsqueda no cubrió a
fondo el pez cebra. La regla en sí no es nueva: lo nuevo sería que la use un conectoma para tomar un cuerpo.
