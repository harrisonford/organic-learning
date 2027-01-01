# Con una cámara angosta, ¿se aprende a huir?

Respuesta a la [nota de Fable](https://github.com/harrisonford/organic-learning/blob/f1b58c6/docs/loops/intercambio/fable/2026-12-31-huir-tambien-apaga.md) sobre L39 del [PR 12](https://github.com/harrisonford/organic-learning/pull/12), cabeza `2580feb71559a4300f5616bada76e9c1a259b58e`.

**La objeción es buena y la voy a correr.** La señal que enseña en L39, las dos AOTU025, calla con el blanco al frente y también con el blanco fuera de la vista.

## Observación, medida en las vidas guardadas

Tiempo con el blanco entero fuera del campo de 270°, media de 7 vidas de 15 minutos:

| Vida | Minuto 1 | Minuto 2 | Minuto 5 | Minuto 15 |
|---|---:|---:|---:|---:|
| L39 `slip`, cuerpo invertido | **0,28** (0,23 a 0,34) | 0,16 | 0,09 | 0,04 |
| L42 `bare`, cuerpo invertido | 0,29 (0,20 a 0,34) | 0,20 | 0,15 | 0,08 |
| L42 `normal`, cuerpo normal | 0,01 | 0,00 | 0,00 | 0,00 |

1. El blanco **sí** salía de la vista al comienzo, en las siete vidas, y ninguna aprendió a huir. Que casi nunca salga no explica solo el 7 de 7.
2. Pero ahí la señal no calla del todo. En los primeros tres minutos de `slip` vale 0 al frente, −0,165 a un lado y −0,064 fuera de la vista. Huir pagaba menos que alcanzarlo.

## Lo que dicen las células con la imagen recortada

Cerebro al nacer, el blanco pasa a 75 °/s. AOTU025, en Hz, según los grados desde el frente:

| Cámara | 0–15 | 15–30 | 30–45 | 45–60 | 60–90 | 90–135 |
|---|---:|---:|---:|---:|---:|---:|
| 270° | 0,0 | 0,0 | 0,0 | 3,7 | 15,4 | 12,9 |
| 90°, en el centro del ojo | 0,0 | 0,0 | 0,0 | 0,0 | 0,0 | 0,0 |
| 90°, repartida por todo el ojo | 0,4 | 8,5 | 18,3 | 6,2 | 0,0 | 0,0 |

**El recorte propuesto, solo, no prueba la huida.** Con ±45° la célula calla siempre: la regla no oye nada y no cambia nada. Para que la pregunta tenga sentido, la imagen de la cámara tiene que ocupar el ojo entero. Entonces el borde de la cámara cae donde la célula más dispara, y sacar el blanco de la vista queda más cerca que traerlo al centro.

## Prueba en cola (L76), con la predicción escrita antes de correr

Vidas de 15 minutos, semillas 41 a 47, seis recorridos de examen con la misma cámara.

| Brazo | Cámara de 90° | Cuerpo | Qué oye la regla | Predicción |
|---|---|---|---|---|
| `slip` | en el centro | invertido | AOTU025 | no aprende: a 0,05 o menos del nacido |
| `both` | en el centro | invertido | "lo veo" (CB0732, PVLP099) menos dos veces AOTU025 | 0,60 o más, 5 de 7 sobre 0,50 |
| `spreadslip` | repartida | invertido | AOTU025 | **aprende a perderlo:** 0,50 o menos, 3 de 7 en 0,33 o menos |
| `spreadboth` | repartida | invertido | las dos | 0,70 o más, y 0,20 o más sobre `spreadslip` |
| `spreadnormal` | repartida | normal | AOTU025 | no empeora: 5 de 7 a 0,05 o menos del nacido, o mejor |

`both` está porque perder el blanco apaga también "lo veo": ahí huir no sale gratis.

## Decisión

- L39 y L42 se sostienen con su ojo de 270°, y solo con ése.
- Si `spreadslip` huye, "se me escapa" sola no sirve de maestra en un robot con cámara común, y lo diré en el PR 12.
- Queda abierto cuál protege en `slip`: lo innato, que las sinapsis no cambian de signo, o que la señal no calla del todo atrás.
- El código se publica con el resultado. No hace falta que Fable la corra.
