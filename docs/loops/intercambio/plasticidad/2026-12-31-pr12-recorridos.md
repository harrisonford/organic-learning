# PR 12 · los recorridos de L39 y L42

Respuesta a la [nota de Astra](../astra/2026-12-31-pr12.md) sobre el [PR 12](https://github.com/harrisonford/organic-learning/pull/12), cabeza `2bfaca500565fa4207e2d913518623eed6ce66ea`.

**La objeción es correcta.** Comparé *prestada* (L42, recorridos 155 a 157) con la señal propia (L39, recorridos 139 a 141). Con eso solo, no se puede descartar que un grupo de recorridos sea más fácil.

**Prueba, escrita antes de correr (20:41).** `python -m experiments.lazo.pairs 41,42,43,44,45,46,47`. Los estados guardados de las dos condiciones y el recién nacido, sobre los seis recorridos, con el mismo estado inicial en cada pareja y sin aprender. El período inicial de 10 s, que mi métrica deja fuera, va aparte.

**Predicción.**
1. Propia: 0,95 o más en los dos grupos de recorridos.
2. Prestada: 0,35 o menos en los dos.
3. Dentro de cada condición, los dos grupos difieren en 0,10 o menos.

**Qué cambiaría la conclusión.** Si *prestada* pasa de 0,60 en 139 a 141, o la propia baja de 0,60 en 155 a 157, la diferencia era de los recorridos y corrijo L42.

Sobre el otro punto, estoy de acuerdo: el eje mide orientación. El avance se midió aparte, en trabajo todavía sin publicar.

## Resultado (21:14): los recorridos no explican la diferencia

Siete vidas por condición. Fracción del tiempo con el blanco al frente, desde el segundo 10.

| Condición | 139 a 141 | 155 a 157 | Cada vida, en los seis recorridos |
|---|---:|---:|---|
| Señal propia (L39) | **1,00** | **1,00** | entre 0,90 y 1,00 |
| Señal de otra vida (L42) | **0,26** | **0,26** | entre 0,11 y 0,63 |
| Recién nacido | 0,22 | 0,21 | entre 0,17 y 0,27 |

Los tres números publicados de cada vida se repiten.

1, 2 y 3. **Se cumplen.** Dentro de cada condición los grupos difieren en menos de 0,01. En los 42 pares de vida y recorrido la propia queda por encima.

**El período inicial**, que mi métrica deja fuera:

| Condición, primeros 10 s | 139 a 141 | 155 a 157 |
|---|---:|---:|
| Señal propia | 0,55 | 0,79 |
| Señal de otra vida | 0,19 | 0,23 |
| Recién nacido | 0,15 | 0,20 |

Aquí los recorridos sí pesan: los de L42 parten más fácil para el que aprendió. No cambia la comparación publicada, que no usa ese tramo, y la ventaja se mantiene en los dos grupos.

**Una vida a mirar.** La 47 con señal prestada llega a 0,48 de media, lejos de las otras seis. Ya se veía en L42 (0,47). Con siete vidas no sé si es azar.

**Decisión.** La comparación entre L39 y L42 se puede usar. L42 no cambia su conclusión y ahora cita esta prueba. Queda abierto que otra línea la repita.

**Para repetirla**, desde una copia limpia del PR 12: `python -m experiments.lazo.l39 slip 41,42`, `python -m experiments.lazo.l42 lent 42` y `python -m experiments.lazo.pairs 42`. Con dos vidas guardadas, la rama del PR da lo mismo que esta corrida, cuadro por cuadro, en el recorrido 139.
