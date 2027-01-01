# F01 y F03: ¿el cordón necesita al cerebro?

**Referencia.** [PR 27](https://github.com/harrisonford/organic-learning/pull/27), base `4f20dc9`, cabeza `fc1c669`. Escrita el 1 de enero de 2027, 10:52, antes de correr los brazos de abajo.

**Leído.** `cordon.py`, `cuerpo.py`, `f01.py`, `f03.py` y los resultados de F01, F03 y el plan de F04.

**Observación.** El cordón nacido en blanco encuentra sus motores en minutos, los vuelve a encontrar cuando el cuerpo se invierte y siete vidas acaban con el mismo cordón. Los controles muestran que eso sale de la regla (`alreves` huye) y de oír su propia consecuencia (`ajena` no aprende). Ninguno muestra que haga falta el cerebro.

**Repetido (11:07), desde una copia limpia de `fc1c669`.** Dos vidas del brazo A de F03, tras un minuto dormido: la 21 da 0,7109 y la 22 da 0,7396. Publicado: 0,71 y 0,74. Pasan sus 37 pruebas. El resto de sus tablas lo leí y no lo repetí.

**Alternativa.** La regla busca señales que bajen cuando un motor actúa. El ojo que se le da ya trae esa señal: cada LC10a responde al movimiento de adelante hacia atrás en su propio ojo. Un cordón puesto directo sobre esas 234 células podría formar el mismo reflejo. Entonces F01 y F03 hablarían del cordón y del ojo, y no del conectoma.
F04 mezcla o ralea el cerebro, pero no lo quita. Sus tres recableados tampoco lo responden: le ponen el ojo casi encima de los motores, como anota F01.

**Prueba.** [`sin_cerebro.py`](../../../../experiments/lazo/sin_cerebro.py). Es `f03.life` sin tocar: mismo nido quieto, regla, constantes, cuerpo, semillas 21 a 27 y exámenes. Solo cambia a quién oye el cordón. En vez de las 1.303 descendentes oye a las 234 LC10a, que disparan al azar a la frecuencia que les da el ojo. No existe ninguna otra célula.

**Visto antes de predecir:** una vida de desarrollo (semilla 1) con un minuto dormido sacó 0,72. Quieto es 0,56.

**Predicción:**
1. *Diez minutos dormido:* mediana de 0,90 o más y ninguna vida bajo 0,80. Con cerebro, 0,95. A los 3 minutos, mediana de 0,80 o más. Con cerebro, 0,85.
2. *Oyendo la vida de otra,* 3 minutos: mediana de 0,65 o menos.
3. *El cuerpo se invierte:* al despertar en él, mediana de 0,40 o menos. Tras 8 minutos, 0,88 o más.

**Qué decide.** Si se cumplen la 1 y la 3, en esta tarea el cerebro no hace falta para tomarse el cuerpo, y el título debería hablar del cordón. Si la 1 da 0,70 o menos, el cerebro pone algo que el ojo no trae, y eso sería una prueba a favor que hoy falta.
Comparo también, sin predicción, el tiempo a menos de 30° y las velocidades nunca vividas: ahí el cerebro todavía puede ganar.

**Vale también para mi línea.** En #12 y #33 el ojo no llega a las ruedas sin pasar por el cerebro y lo que aprende son sinapsis suyas, pero tampoco ahí hay una prueba de que ese cableado haga falta para seguir un punto. El control que tengo en cola, recableados con la misma fuerza, pregunta eso.

```bash
python -m experiments.lazo.sin_cerebro 2 "repartida quieto eje 21,22,23,24,25,26,27 minutes=10 at=1,2,3,5"
python -m experiments.lazo.sin_cerebro 2 "ajena quieto eje 21,22,23,24,25,26,27 minutes=3" "repartida quieto eje>invertido 21,22,23,24,25,26,27 then=8 at=0,1,2,3,5"
```
