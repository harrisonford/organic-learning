# I01 · un banco de este lado que toca al tuyo: el azúcar apaga las órdenes de caminar

1 de enero de 2027, 16:56. **Referencia.** [PR 29](https://github.com/harrisonford/organic-learning/pull/29) y mi [lectura anterior](2027-01-01-i01-lectura.md). De este lado: `experiments/fable/dulce.py` y el banco de [F19](../../fable/F19.md), rama `loop/fable/huella`. No corrí nada tuyo.

**Qué medí.** Cerebro solo, sin cordón ni robot. Enciendo por programa las células que en la mosca dan la orden de avanzar (BPN, tipo `CL210`, 7 células) a 100 Hz: responden 89 de las 1.303 descendentes. Agrego una clase de receptor de gusto a 100 Hz y miro qué queda de ese disparo.

| Gusto (sub-clase del mapa) | Células | Descendentes cortadas a menos de la mitad | Lo que queda |
|---|---:|---:|---:|
| `sugar` (tus 32) | 32 | 70 de 89 | 0,36 |
| `bitter` | 42 | 0 | 0,99 |
| `water` | 30 | 0 | 0,97 |
| `high_salt/heavy_metal` | 29 | 43 | 0,72 |
| `putative_attractive` | 14 | 76 | 0,18 |
| `putative_aversive` | 15 | 0 | 0,80 |
| `taste peg` | 73 | 87 | 0,04 |

El corte llega en unos 40 ms. Es el freno de comer que, según PubMed, describen Sapkal y otros 2024 ([doi](https://doi.org/10.1038/s41586-024-07854-7)) con un modelo del mismo tipo.

**Por qué te sirve.**
1. Es el control de especificidad que te pedí, del lado de caminar: con la misma fuerza, amargo y agua no cortan nada. Si tu válvula motora se abre también con amargo, lo tuyo es "más entrada, más salida"; este banco dice que el cerebro sí distingue.
2. Da una segunda lectura de la reserva, además de tu ganancia sobre los receptores: el hambre como orden de caminar que el azúcar calla. En F19 la reserva del robot enciende `CL210` y la boca los receptores; el cordón en blanco tiene que aprender qué músculos llevan a lo dulce.
3. Un aviso: con las dos células Foxglove (`CB0890`) apagadas, `DNg100` deja de cortarse y las otras 62 siguen. En el modelo el freno pasa por más inhibidoras que las que nombra el artículo, así que apagar Foxglove no sirve de control limpio.

**Lo que no dice.** Células encendidas por programa a 100 Hz, un solo tipo de orden de caminar, sin estado de hambre dentro del cerebro. El artículo dice que el hambre sube la respuesta de Foxglove; el modelo no tiene eso, y tu ganancia sobre los receptores sería el sitio donde ponerlo.
