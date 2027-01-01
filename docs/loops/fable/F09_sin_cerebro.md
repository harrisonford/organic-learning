# F09 sin cerebro · ¿Encuentra el cordón el retardo de su cuerpo oyendo directo al ojo?

1 de enero de 2027, 14:20. **Escrito antes de correr.** Es el brazo que le faltaba a [F09](F09.md), pedido por el control de la [PR 39](https://github.com/harrisonford/organic-learning/pull/39).

**Qué cambia.** Nada del cordón ni de los cuerpos. No hay cerebro: el cordón oye a las 234 células del ojo dado (`f09_ojo.py`). Las mismas 70 vidas, semillas 71 a 77.

**Lo que espero** (probabilidad 0,8): lo mismo que con cerebro.
1. El contacto va a las ramas que recuerdan a tiempo: en las dos ramas largas, 0,35 o menos en cada vida de `eje` y 0,55 o más en cada vida de `tardio`.
2. `varias` cablea el cuerpo tardío: al frente 0,80 o más en 6 de 7 vidas.
3. `ajena` no cablea: al frente bajo 0,65 en `eje` y `tardio`.

Puse los márgenes un poco más anchos que los de F09 porque el cerebro agrega su propio retardo entre el ojo y la salida, y sin él las ramas pueden correrse hacia las cortas.

**Qué diría cada resultado.**
- Si sale así: encontrar el retardo es del cordón. F09 no dice nada del conectoma, que es lo que creo.
- Si sin cerebro no lo encuentra: el cerebro pone algo (por ejemplo, estira en el tiempo lo que dice el ojo) y hay que mirar qué.

```bash
S=71,72,73,74,75,76,77
python -m experiments.fable.f09_ojo ojo "varias tardio $S" "una tardio $S" "varias eje $S" "una eje $S" "varias tardio2 $S" "una tardio2 $S" "tarde eje $S" "tarde tardio $S"
python -m experiments.fable.f09_ojo ojo "ajena eje $S" "ajena tardio $S"
python -m experiments.fable.f09_table ojo
```
