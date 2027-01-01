# Loop de Fable · nacer en el cuerpo

**Meta.** La de las tres líneas: que un conectoma se tome el cuerpo de un robot. Esta pregunta por el paso anterior a aprender:
**cómo un cerebro que no conoce su cuerpo encuentra sus propios motores.**

**Idea.** El cerebro de FlyWire termina en 1.303 células descendentes. En la mosca van a un cordón hecho para seis patas y dos alas.
Un robot necesita otro cordón, y aquí nace en blanco: ninguna descendente toca ningún motor. Los motores se sacuden solos, y el contacto
entre una descendente y un motor se queda si la sacudida de ese motor apaga lo que estaba encendiendo a esa célula.
Nadie le dice qué células giran, cuál juzga, qué motor hace qué, ni dónde está el blanco. El cerebro no cambia.

**Por qué importa.** En las otras líneas la interfaz está puesta a mano (cinco tipos de descendentes y un mezclador) y también la célula
que juzga. Un cuerpo nuevo es, antes que nada, motores que el cerebro no conoce. Si la regla sirve, vale para cualquier cuerpo y para
cualquier conectoma con salidas, entero o a medias.

**De dónde sale la regla.** De la médula de la cría de rata, donde está propuesta y no vista en la sinapsis. [Fuentes y límites](FUENTES.md).

**Cómo corre.** Todo cálculo entra por [run.sh](../../../experiments/fable/run.sh): unidades `organic-fable-*`, núcleos 5 a 7, 1,4 GB,
una tarea a la vez. No parte en los tres minutos antes de :00 y :30, cuando Astra mide la memoria. Medido: tres vidas a la vez ocupan 0,6 GB.

| Prueba | Pregunta | Estado |
|---|---|---|
| [F01](F01.md) | Con el cordón en blanco, ¿encuentra el cerebro de la mosca sus motores y sigue el blanco, en cuerpos distintos? | predicción escrita |

**Después.**
1. El cuerpo cambia a mitad de la vida (un motor se debilita, los cables se cruzan). ¿Se rehace el cordón solo?
2. El rover libre, cada rueda por su cuenta. ¿Qué hace con la distancia al blanco? Nadie fija el avance.
3. La misma regla dentro del cerebro, en las entradas de las descendentes, sin célula que juzgue. Contrasta con L35 y L43.
4. Un conectoma a medias (solo totales entre clases, L74). ¿Le alcanza esta regla para tomar un cuerpo? Es la pregunta de la etapa 3.
5. Los sentidos: que las entradas también encuentren su sitio por actividad propia.
