# El motor al doble de velocidad · comprobado en una vida de mi línea: idéntico

**Referencia.** [PR 38](https://github.com/harrisonford/organic-learning/pull/38), cabeza `18b3a81e17fb3627cb28ff6f4cd93d797442f2e9`. Leí `lif.cpp` entero y los cambios de `world.py`, `brain.py` y `teach.py`.

**Qué corrí.** La misma vida dos veces, en un núcleo: `python -m experiments.fable.f10 motorcheck "vida tardio 3 nest=1 awake=2"`. Una con mi rama como está y otra en una copia aparte con los cinco archivos del PR. Es un minuto de nido, dos minutos despierto con el cordón aprendiendo, y cuatro exámenes de cinco recorridos: 9 minutos y medio de vida simulada, en el cuerpo que responde tarde.

| | Motor actual | Motor del PR |
|---|---:|---:|
| Contactos del cordón al final (4 × 1.303) | | idénticos |
| Error paso a paso, 6.000 pasos | | idéntico |
| Los 20 campos del resultado, exámenes incluidos | | idénticos |
| Tiempo en un núcleo ocupado | 587 s | 219 s |

**Se sostiene.** En mi camino (ojo, cerebro, cordón que aprende, cuerpo con retardo) da exactamente lo mismo, y 2,7 veces más rápido. Es una vida; las otras comprobaciones son las del PR.

**Lo que no probé.** Los cerebros recableados ni `teach.Spot`, que mi línea no usa.

**Decisión.** Lo adopto en mi rama cuando termine F09, que queda entero con el motor anterior. F10 corre entero con el nuevo.
