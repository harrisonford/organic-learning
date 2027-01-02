# Intentos de la línea de plasticidad

Cada corrida de esta línea que guarda el registro del sistema de la máquina, como pide el [registro común](../REGISTRO.md): también las que fallaron, las que se interrumpieron y los ensayos cortos. La hace un programa ([`record.py`](../../../experiments/lazo/record.py)); no agrega resultados.

- **Empezó, duró, memoria y cómo terminó** vienen del registro del sistema (día-mes y hora local). "Terminó" dice que el programa llegó al final, no que la predicción se cumpliera: eso está en la página. Una interrupción no cuenta como evidencia.
- **Orden** es lo que se corrió, con `CARPETA` en lugar de la carpeta de vidas de la línea Fable y `python` por el intérprete. Las semillas (cordones) van en la orden; cuando no van, son las que el programa trae por defecto y la página las dice.
- **Commit antes** es el último commit de la rama de trabajo de esta línea (`loop/plasticidad/lazo-cerrado`, en su clon de la máquina compartida) antes de empezar. Lo que corrió es el árbol de trabajo de ese momento. La rama publicada es la del PR, que recibe los mismos archivos después, con otros commits.
- Las páginas sin enlace están en otras ramas de esta línea, todavía no en esta.
- **Página** es la que nombra esa corrida o su programa; ahí están la pregunta, la predicción, el resultado contra ella y lo que quedó sin medir. Si el primer commit de la página es posterior a la corrida, lo dice.
- Los datos por corrida quedan en el clon de la línea, en `out/lazo/<programa>/` (no se publican). Los ensayos cortos escriben en `out/tmp/` y se borran al revisarlos: su resultado es la línea que la página cita.
- Lo que se pidió y no llegó a empezar (una orden detenida mientras esperaba memoria, o que no partió porque su commit no estaba) no está en el registro del sistema y no aparece aquí.

308 corridas desde el 30-12-2026.

| Intento | Empezó | Duró | Memoria | Cómo terminó | Orden | Commit antes | Página |
|---|---|---|---|---|---|---|---|
| prep-1798675073 | 30-12 20:57 | 5.814s | 850M | terminó | `/bin/bash RUTA` | 272c3ec2 | — |
| check-r86 | 30-12 21:03 | 4min 23.396s | 762M | terminó | `python -m experiments.plasticity.replay --data RUTA --annotations RUTA` | 272c3ec2 | — |
| l01 | 30-12 22:01 | 45.397s | 1G | terminó | `python -m experiments.lazo.l01` | e3a6ec1b | [L01](L01.md) |
| l02 | 30-12 22:05 | 1min 8.648s | 1.3G | terminó | `python -m experiments.lazo.l02` | afa2d2ef | [L02](L02.md) |
| l02b | 30-12 22:08 | 1min 23.130s | 1.3G | terminó | `python -m experiments.lazo.l02` | 49f7f525 | [L02](L02.md) |
| l03a | 30-12 22:11 | 5min 23.355s | 1.3G | terminó | `python -m experiments.lazo.l03 A` | ce54f48a | [L03](L03.md) |
| l03b | 30-12 22:17 | 1min 24.418s | 1002.4M | terminó | `python -m experiments.lazo.l03 B fast` | e75828bb | [L03](L03.md) |
| l05x | 30-12 22:28 | 57.867s | 1.8G | terminó | `python -m experiments.lazo.l05` | 7c5b7ebb | [L05](L05.md) |
| l05y | 30-12 22:30 | 5min 5.100s | 1.8G | terminó | `python -m experiments.lazo.l05` | 7b1b1cc8 | [L05](L05.md) |
| replay | 30-12 22:30 | 8min 16.172s | 623M | terminó | `python -m experiments.plasticity.replay --data RUTA --annotations RUTA` | 7b1b1cc8 | — |
| drift | 30-12 22:36 | 1min 3.155s | 1.6G | terminó | `python -m experiments.lazo.drift` | 98ae1537 | [L05](L05.md) |
| goal | 30-12 22:38 | 1min 33.067s | 1.9G | terminó | `python RUTA` | 98ae1537 | — |
| l05z | 30-12 22:41 | 1min 31.638s | 1.8G | terminó | `python -m experiments.lazo.l05` | 450629f4 | [L05](L05.md) |
| l05w | 30-12 22:42 | 2min 42.877s | 1.8G | terminó | `python -m experiments.lazo.l05` | 450629f4 | [L05](L05.md) |
| l05-normal | 30-12 22:46 | 7min 24.876s | 1.7G | terminó | `python -m experiments.lazo.l05 normal` | 060b71ae | [L05](L05.md) |
| l05-plastic | 30-12 22:46 | 7min 34.206s | 1.8G | terminó | `python -m experiments.lazo.l05 plastic` | 060b71ae | [L05](L05.md) |
| l05-yoked | 30-12 22:53 | 3min 23.910s | 1.8G | terminó | `python -m experiments.lazo.l05 yoked` | 048d11aa | [L05](L05.md) |
| frz | 30-12 22:59 | — | — | sin cierre en el registro | `/usr/bin/sleep 8` | 6914c07c | — |
| l05-rewired | 30-12 22:59 | 55.422s | 1.9G | terminó | `python -m experiments.lazo.l05 rewired` | 6914c07c | [L05](L05.md) |
| l05-rewired | 30-12 23:00 | 48min 42.645s | 1.5G | terminó | `python -m experiments.lazo.l05 rewired` | 044f4247 | [L05](L05.md) |
| mine | 30-12 23:15 | — | — | sin cierre en el registro | `/usr/bin/sleep 55` | a1a333d0 | — |
| fake | 30-12 23:15 | 52.013s | 2M | terminó | `/usr/bin/bash -c "sleep 6; timeout 6 sh -c \"while :; do :; done\"; sleep 40"` | a1a333d0 | — |
| yield | 30-12 23:16 | 22min 42.406s | 4.2M | terminó | `RUTA organic-plasticidad-l05-rewired.service` | 71a7dfe5 | — |
| drift | 30-12 23:16 | 1min 26.281s | 1.6G | terminó | `python -m experiments.lazo.drift` | 71a7dfe5 | [L05](L05.md) |
| l07 | 30-12 23:21 | 2min 5.803s | 2G | terminó | `python -m experiments.lazo.l03 T fast` | eb21fc4d | [L03](L03.md) |
| l07 | 30-12 23:24 | 2min 6.359s | 1.8G | terminó | `python -m experiments.lazo.l03 U fast` | 8a1d1dd3 | [L03](L03.md) |
| yield6 | 30-12 23:32 | 7min 7.575s | 4.1M | terminó | `RUTA organic-plasticidad-l06.service` | 082debf8 | — |
| l06 | 30-12 23:32 | 9min 13.769s | 1.6G | terminó | `python -m experiments.lazo.l06 1 2 3` | 082debf8 | [L06](L06.md) |
| l06-constant | 30-12 23:49 | 8min 30.552s | 1.8G | terminó | `python -m experiments.lazo.l06 constant 21 22 23 24 25 26 27` | 1b27c7aa | [L06](L06.md) |
| l06-yoked | 30-12 23:58 | 9min 20.210s | 1.8G | terminó | `python -m experiments.lazo.l06 yoked 21 22 23 24 25 26 27` | 629f0462 | [L06](L06.md) |
| l10-explora | 31-12 00:29 | 3min 30.605s | 1.7G | terminó | `python -m experiments.lazo.l10 30,100,300 1,2 300` | 34d3c7d0 | — |
| vuelta1 | 31-12 00:38 | 15min 18.195s | 3.5G | terminó | `python -m experiments.lazo.batch "hold out/lazo/l06 '[cy]*_0_2[1-7].npz' -1 64,65,66 0,10" "l11 21,22,23,24,25,26,27 41,42"` | bb6bf6ce | [L11](L11.md) |
| vuelta2 | 31-12 00:53 | 9min 18.476s | 3.7G | terminó | `python -m experiments.lazo.batch "l06 calm 21 22 23 24 25 26 27" "l12 born all 71,72,73"` | 563c43da | [L06](L06.md) |
| l10-larga | 31-12 01:12 | 7min 29.320s | 1G | terminó | `python -m experiments.lazo.l10 100 1,2,3 900` | bddc2e20 | — |
| vuelta3 | 31-12 01:20 | 14min 11.440s | 2.3G | terminó | `python -m experiments.lazo.batch "hold out/lazo/l14 '*.npz' -1 81,82,83" "l13 copy 10,20 300 1,2,3 300" then "l13 local 10,20 300 1,2,3 300"` | bddc2e20 | [L13](L13.md) |
| vuelta4 | 31-12 01:45 | 20min 14.158s | 1.8G | terminó | `python -m experiments.lazo.batch "l12 learn pulled 31,32,33,34,35,36,37" then "l12 yoked pulled 31,32,33,34,35,36,37" then "l12 after pulled 91,92,93"` | c79e03e7 | [L12](L12.md) |
| vuelta5 | 31-12 02:20 | 19min 3.607s | 1.8G | terminó | `python -m experiments.lazo.batch "l15 41,42,43,44,45,46,47 1800" then "hold out/lazo/l15 '*.npz' -1 94,95,96 0,15"` | 5340d96f | [L15](L15.md) |
| vuelta6 | 31-12 02:49 | 15min 24.812s | 1.8G | terminó | `python -m experiments.lazo.batch "hold out/lazo/l16 '*.npz' -1 101,102,103" then "l13 copy 10,20 300 1,2,3 900"` | 468c0941 | [L16](L16.md) |
| vuelta7 | 31-12 03:18 | 13min 20.643s | 1.8G | terminó | `python -m experiments.lazo.batch "l17 first 41,42,43,44,45,46,47" then "l17 new 41,42,43,44,45,46,47"` | 2c51459f | [L17](L17.md) |
| vuelta9 | 31-12 03:43 | 19min 3.936s | 2.3G | terminó | `python -m experiments.lazo.batch "l18 inverted 41,42,43,44,45,46,47" then "l18 whole 41,42,43,44,45,46,47"` | e80ce4cd | [L18](L18.md) |
| vuelta8 | 31-12 04:10 | 13min 42.059s | 1.8G | terminó | `python -m experiments.lazo.batch "l17 back 41,42,43,44,45,46,47" then "l17 again 41,42,43,44,45,46,47"` | 7debcc43 | [L17](L17.md) |
| vuelta10 | 31-12 04:24 | 19min 24.713s | 2.1G | terminó | `python -m experiments.lazo.batch "l19 DNb06 41,42,43,44,45,46,47" then "l19 DNb06+DNg13 41,42,43,44,45,46,47"` | 6549b066 | [L19](L19.md) |
| vuelta12 | 31-12 04:51 | 15min 46.074s | 1.8G | terminó | `python -m experiments.lazo.batch "l20 0,30,120,480 1,2,3 10,3,5"` | ed6a0415 | [L20](L20.md) |
| vuelta16 | 31-12 05:22 | 22min 10.049s | 2.4G | terminó | `python -m experiments.lazo.batch "l23 deaf 41,42,43,44,45,46,47" then "l23 same 41,42,43,44,45,46,47"` | b8a59211 | [L23](L23.md) |
| vuelta15 | 31-12 05:51 | 9min 35.689s | 2.1G | terminó | `python -m experiments.lazo.batch l24 then "l22 41,42,43,44,45,46,47 43,44"` | cbf7ca4e | [L22](L22.md), [L24](L24.md) |
| vuelta14 | 31-12 06:13 | 15min 8.912s | 1.9G | terminó | `python -m experiments.lazo.batch "l21 75,150 inverted,whole 1,2,3 900"` | 0f9b2f64 | L21 |
| vuelta13 | 31-12 06:28 | 15min 7.549s | 3.6G | terminó | `python -m experiments.lazo.batch "l21 300 inverted,whole 1,2,3 900" "l17 back 44,46" then "hold out/lazo/l17 '[an]*_4[1-7].npz' -1 104,105,106" "hold out/lazo/l17 '[bf]*_4[1-7].npz' 1 104,105,106"` | 6f1840c8 | L21 |
| vuelta17 | 31-12 06:53 | 12min 47.453s | 2.1G | terminó | `python -m experiments.lazo.batch "l26 41,42,43,44,45,46,47"` | 23c14199 | [L26](L26.md) |
| vuelta18 | 31-12 07:21 | 11min 38.243s | 1.9G | terminó | `python -m experiments.lazo.batch "l27 fly 41,42,43,44,45,46,47"` | a776fcbe | L27 |
| afinidad | 31-12 07:25 | — | — | sin cierre en el registro | `python -c "import os; print(sorted(os.sched_getaffinity(0)))"` | a776fcbe | — |
| prueba | 31-12 07:26 | — | — | sin cierre en el registro | `python -m timeit -n1 -r1 "import os; print(sorted(os.sched_getaffinity(0)))"` | f7c59571 | — |
| vuelta19 | 31-12 07:43 | 10min 7.302s | 2.4G | terminó | `python -m experiments.lazo.batch "l27 shuffled 41,42,43,44,45,46,47"` | 11c5e0ec | L27 |
| vuelta20 | 31-12 07:54 | 16min 51.524s | 2.3G | terminó | `python -m experiments.lazo.batch l28` | accebd65 | [L28](L28.md) |
| vuelta21 | 31-12 08:11 | 21min 37.829s | 1.8G | terminó | `python -m experiments.lazo.batch "l29 front 41,42,43,44,45,46,47" then "l29 lent 41,42,43,44,45,46,47"` | a2f77526 | [L29](L29.md) |
| vuelta22 | 31-12 08:32 | 14min 52.765s | 2G | interrumpida: pasó su tope de memoria | `python -m experiments.lazo.batch "l30 fixed 41,42,43,44,45,46,47" then "l30 normal 41,42,43,44,45,46,47"` | be6445c4 | [L30](L30.md) |
| vuelta26 | 31-12 08:47 | 27min 37.151s | 1.9G | terminó | `python -m experiments.lazo.l33 "normal 41,42,43,44,45,46,47" "free 42,44" "inverted 41,42,43,44,45,46,47"` | cc55a72d | [L33](L33.md) |
| vuelta27 | 31-12 09:15 | 24min 45.168s | 2.1G | terminó | `python -m experiments.lazo.batch "l35 own 41,42,43,44,45,46,47" then "l35 lent 41,42,43,44,45,46,47"` | 27623f68 | [L35](L35.md) |
| vuelta28 | 31-12 09:39 | 15min 26.466s | 2G | terminó | `python -m experiments.lazo.batch "l35 program 41,42,43,44,45,46,47" then "l35 born 41,42,43"` | 15e0ff70 | [L35](L35.md) |
| vuelta30 | 31-12 09:55 | 20min 47.403s | 1.8G | terminó | `python -m experiments.lazo.batch "l37 central 41,42,43,44,45,46,47" then "l37 other 41,42,43,44,45,46,47"` | ff16d1ec | L37 |
| vuelta31 | 31-12 10:16 | 23min 47.976s | 2G | terminó | `python -m experiments.lazo.batch "l38 whole 41,42,43,44,45,46,47" then "l38 lent 41,42,43,44,45,46,47"` | 8d1d7399 | L38 |
| vuelta33 | 31-12 10:39 | 11min 36.263s | 1.7G | terminó | `python -m experiments.lazo.batch "l40 bouts 1,2 900 1,2,4"` | b13ffe8f | [L40](L40.md) |
| vuelta32 | 31-12 10:51 | 36min 52.762s | 2G | terminó | `python -m experiments.lazo.batch "l39 any 41,42,43,44,45,46,47" then "l39 sight 41,42,43,44,45,46,47" then "l39 slip 41,42,43,44,45,46,47"` | f14c9e5b | [L39](L39.md) |
| vuelta34 | 31-12 11:28 | 25min 44.460s | 2.1G | terminó | `python -m experiments.lazo.batch "l41 whole 41,42,43,44,45,46,47" then "l41 lent 41,42,43,44,45,46,47"` | 896535f1 | [L41](L41.md) |
| vuelta35 | 31-12 11:54 | 38min 52.405s | 2G | terminó | `python -m experiments.lazo.batch "l42 normal 41,42,43,44,45,46,47" then "l42 lent 41,42,43,44,45,46,47" then "l42 bare 41,42,43,44,45,46,47"` | 4ab7f872 | [L42](L42.md) |
| vuelta36 | 31-12 12:33 | 45min 28.475s | 2G | terminó | `python -m experiments.lazo.batch "l43 inverted 41,42,43,44,45,46,47" then "l43 normal 41,42,43,44,45,46,47" then "l43 lent 41,42,43,44,45,46,47"` | 0385aaf0 | [L43](L43.md) |
| vuelta41 | 31-12 13:18 | 11min 19.027s | 1.8G | terminó | `python -m experiments.lazo.batch "l47 41,42,43,44,45,46,47 177,178"` | d264424d | L47 |
| vuelta37 | 31-12 13:29 | 25min 23.249s | 2.2G | terminó | `python -m experiments.lazo.batch "l44 calm 41,42,43,44,45,46,47"` | 7b8c34f5 | [L44](L44.md) |
| vuelta42 | 31-12 13:55 | 41min 35.071s | 2G | terminó | `python -m experiments.lazo.batch "l48 two 41,42,43,44,45,46,47" then "l48 one 41,42,43,44,45,46,47" then "l48 lent 41,42,43,44,45,46,47"` | 92d4b83b | [L48](L48.md) |
| vuelta48 | 31-12 14:36 | 18min 46.147s | 1.8G | terminó | `python -m experiments.lazo.batch "l51 41,42,43,44,45,46,47 203,204"` | 0b6e1d95 | L51 |
| vuelta51 | 31-12 14:55 | 14min 34.520s | 2.5G | interrumpida: pasó su tope de memoria | `python -m experiments.lazo.batch "l55 41,42,43,44,45,46,47 214,215"` | 34d64c41 | [L55](L55.md) |
| vuelta49 | 31-12 15:10 | 25min 27.969s | 2.2G | terminó | `python -m experiments.lazo.batch "l52 calm 41,42,43,44,45,46,47"` | ae28bdd6 | [L52](L52.md) |
| vuelta54 | 31-12 15:35 | 21min 7.290s | 1.8G | terminó | `python -m experiments.lazo.batch "l55 41,42,43,44,45,46,47 214,215"` | 24ba1428 | [L55](L55.md) |
| vuelta52 | 31-12 15:56 | 27min 39.044s | 2.4G | terminó | `python -m experiments.lazo.batch "l56 own 41,42,43,44,45,46,47" then "l56 cut 41,42,43,44,45,46,47"` | f201a986 | [L56](L56.md) |
| vuelta62 | 31-12 16:24 | 6min 50.148s | 1.8G | terminó | `python -m experiments.lazo.batch "l62 41,42,43,44,45,46,47 214,215"` | 4d41b529 | L62 |
| vuelta57 | 31-12 16:31 | 20min 10.014s | 2.4G | terminó | `python -m experiments.lazo.batch "l58 fly 41,42,43,44,45,46,47" then "l58 born 41,42,43,44,45,46,47" then "l58 shuffled 41,42,43,44,45,46,47"` | f311e10e | L58 |
| vuelta55 | 31-12 16:51 | 16min 55.589s | 2G | interrumpida: pasó su tope de memoria | `python -m experiments.lazo.batch "l57 before 41,42,43,44,45,46,47" then "l57 hurt 41,42,43,44,45,46,47"` | 1a4ce6ca | [L57](L57.md) |
| vuelta58 | 31-12 17:08 | 22.567s | 2G | interrumpida: pasó su tope de memoria | `python -m experiments.lazo.batch "l53 41,42,43,44,45,46,47"` | f9ad15cf | L53 |
| vuelta63 | 31-12 17:08 | 41min 18.513s | 1.9G | terminó | `python -m experiments.lazo.batch "l61 before 41,42,43,44,45,46,47" then "l61 on 41,42,43,44,45,46,47" then "l61 lent 41,42,43,44,45,46,47"` | f9ad15cf | L61 |
| vuelta68 | 31-12 17:49 | 24min 50.374s | 1.8G | terminó | `python -m experiments.lazo.batch "l65 born 41" then "l65 turns 41,42,43,44,45,46,47"` | 4a02eb39 | [L65](L65.md) |
| vuelta66 | 31-12 18:14 | 16min 21.118s | 1.6G | terminó | `python -m experiments.lazo.batch "l57 hurt 41,42,43,44,45,46,47"` | 187f25f0 | [L57](L57.md) |
| vuelta69 | 31-12 18:31 | 22min 15.369s | 1.7G | terminó | `python -m experiments.lazo.batch "l65 lent 41,42,43,44,45,46,47"` | 817ec315 | [L65](L65.md) |
| vuelta75 | 31-12 18:53 | 25min 18.525s | 1.8G | terminó | `python -m experiments.lazo.batch "l68 born 41" then "l68 turns 41,42,43,44,45,46,47"` | 782e8972 | [L68](L68.md) |
| vuelta77 | 31-12 19:18 | 24min 2.205s | 1.8G | terminó | `python -m experiments.lazo.batch "l69 before 41,42,43,44,45,46,47" then "l69 hurt 41,42,43,44,45,46,47"` | 75007359 | [L69](L69.md) |
| vuelta72 | 31-12 19:42 | 28min 20.461s | 1.8G | terminó | `python -m experiments.lazo.batch "l66 both 41,42,43,44,45,46,47"` | 477162b8 | L66 |
| vuelta83 | 31-12 20:11 | 8min 22.285s | 687.5M | terminó | `python -m experiments.lazo.l69 hurt 42` | 69082aee | [L69](L69.md) |
| vuelta82 | 31-12 20:19 | 16min 8.712s | 1.6G | terminó | `python -m experiments.lazo.batch "l69 lent 41,42,43,44,45,46,47"` | 0d64714f | [L69](L69.md) |
| vuelta79 | 31-12 20:35 | 25min 4.193s | 1.8G | terminó | `python -m experiments.lazo.batch "l70 own 41,42,43,44,45,46,47 20 ten" then "l70 born 41,42,43,44,45,46,47 20 ten"` | d3f917d6 | L70 |
| vuelta84 | 31-12 21:00 | 10min 27.002s | 1.8G | terminó | `python -m experiments.lazo.pairs 41,42,43,44,45,46,47` | 9ab0af73 | — |
| vuelta81 | 31-12 21:11 | 26min 9.407s | 1.8G | terminó | `python -m experiments.lazo.batch "l68 uneasy 41,42,43,44,45,46,47"` | 49c321e3 | [L72](L72.md) |
| vuelta80 | 31-12 21:37 | 21min 42.512s | 1.7G | terminó | `python -m experiments.lazo.batch "l70 lent 41,42,43,44,45,46,47 20 ten"` | 291d0a92 | L70 |
| vuelta85 | 31-12 21:59 | 14min 8.084s | 1.7G | interrumpida: pasó su tope de memoria | `python -m experiments.lazo.batch "l70 own 41,42,43,44,45,46,47 20 six"` | c77fbde9 | L70 |
| vuelta87 | 31-12 22:13 | 28min 20.961s | 1.2G | terminó | `python -m experiments.lazo.batch "l73 own 41,42,43,44 six"` | a0e7211c | [L73](L73.md) |
| vuelta100 | 31-12 22:41 | 27min 29.621s | 1.8G | terminó | `python -m experiments.lazo.batch "l70 own 41,42,43,44,45,46,47 20 six"` | d6e94d44 | L70 |
| vuelta103 | 31-12 23:09 | 10min 5.712s | 1.2G | terminó | `python -m experiments.lazo.batch "l73 exam 41,42,43,44 six"` | 2d6c5ec5 | [L73](L73.md) |
| vuelta104 | 31-12 23:19 | 7min 40.934s | 1.7G | terminó | `python -m experiments.lazo.look_slow 41,42,43,44 6,0.6,2 300` | fb1c9921 | [L79](L79.md) |
| vuelta105 | 31-12 23:26 | 22min 48.761s | 1.2G | terminó | `python -m experiments.lazo.l80 own 41,42,43,44` | 8107c289 | [L80](L80.md) |
| vuelta106 | 31-12 23:49 | 21min 15.101s | 1012.1M | terminó | `python -m experiments.lazo.l80 own 45,46,47` | 4387bec4 | [L80](L80.md) |
| vuelta107 | 01-01 00:10 | 15min 35.272s | 1.7G | terminó | `python -m experiments.lazo.l80 exam 41,42,43,44,45,46,47` | 57143069 | [L80](L80.md) |
| vuelta109 | 01-01 00:26 | 37min 9.983s | 1.8G | terminó | `python -m experiments.lazo.l80 lent 41,42,43,44,45,46,47` | 86039428 | [L80](L80.md) |
| vuelta110 | 01-01 01:03 | 11min 46.210s | 1.8G | terminó | `python -m experiments.lazo.l80 examlent 41,42,43,44,45,46,47` | e6cb22c9 | [L80](L80.md) |
| vuelta111 | 01-01 01:15 | 15min 5.104s | 1.6G | terminó | `python -m experiments.lazo.l81 own,slow,fixed 31,32 600 noexam` | 91c62916 | L81 |
| vuelta112 | 01-01 01:30 | 35min 6.962s | 1.7G | terminó | `python -m experiments.lazo.l82 own 41,42,43,44,45,46,47` | dcf5efe1 | L82 |
| vuelta113 | 01-01 02:05 | 42min 49.942s | 1.6G | terminó | `python -m experiments.lazo.l82 exam 41,42,43,44,45,46,47` | f356ff7c | L82 |
| vuelta116 | 01-01 02:48 | 12min 37.835s | 1.2G | terminó | `python -m experiments.lazo.l81 gentle@.5,gentle@5 31,32 600 noexam` | 7a920b9c | L81 |
| vuelta114 | 01-01 03:01 | 28min 21.784s | 1.8G | terminó | `python -m experiments.lazo.l82 lent 41,42,43,44,45,46,47` | bff8df7c | L82 |
| vuelta115 | 01-01 03:29 | 38min 14.099s | 1.8G | terminó | `python -m experiments.lazo.l82 examlent 41,42,43,44,45,46,47` | 47ad2c1a | L82 |
| vuelta127 | 01-01 04:07 | 18min 48.484s | 1.8G | terminó | `python -m experiments.lazo.l87 2 41,42,43,44,45,46,47` | 1af67428 | L87 |
| vuelta129 | 01-01 04:26 | 35min 25.398s | 1.8G | terminó | `python -m experiments.lazo.l80 own 48,49,50,51,52,53,54` | d17a1434 | [L80](L80.md) |
| vuelta128 | 01-01 05:01 | 18min 48.261s | 1.8G | terminó | `python -m experiments.lazo.l87 1 41,42,43,44,45,46,47` | f3dbb46b | L87, L93 |
| vuelta130 | 01-01 05:20 | 12min 21.442s | 1.8G | terminó | `python -m experiments.lazo.l80 exam 48,49,50,51,52,53,54` | c5dd9b90 | [L80](L80.md), [L97](L97.md) (página posterior a la corrida) |
| vuelta148 | 01-01 05:33 | 3min 5.354s | 739.4M | terminó | `python -m experiments.lazo.l97 44,47,49,51 rest` | 125ee41d | [L97](L97.md) |
| vuelta146 | 01-01 05:36 | 14min 52.894s | 1.2G | terminó | `python -m experiments.lazo.l96 41,42,43,44,45,46,47` | 54b2eacc | L96 |
| vuelta149 | 01-01 05:51 | 2min 52.083s | 738.4M | terminó | `python -m experiments.lazo.l97 44,47,49,51 pump` | a86aa85b | [L97](L97.md) |
| vuelta147 | 01-01 05:53 | 16min 15.190s | 1G | terminó | `python -m experiments.lazo.l97 44,45,46,47,49,50,51` | e9782af9 | [L97](L97.md) |
| vuelta154 | 01-01 06:10 | 3min 4.611s | 738.6M | terminó | `python -m experiments.lazo.l97 44,47,49,51 weak` | 304cf882 | [L97](L97.md) |
| vuelta150 | 01-01 06:13 | 32min 37.262s | 1.2G | terminó | `python -m experiments.lazo.l98 own 41,42,43,44,45,46,47` | 1595531c | [L98](L98.md) |
| vuelta144 | 01-01 06:45 | 13min 661ms | 1.2G | terminó | `python -m experiments.lazo.l95 own 41,42,43,44,45,46,47` | 58d074de | L95 |
| vuelta145 | 01-01 06:58 | 7min 15.097s | 1.2G | terminó | `python -m experiments.lazo.l95 exam 41,42,43,44,45,46,47` | 00133cd7 | L95 |
| vuelta155 | 01-01 07:06 | 34min 33.689s | 1.2G | terminó | `python -m experiments.lazo.l98 soft 41,42,43,44,45,46,47` | 794e3be3 | [L98](L98.md) |
| vuelta133 | 01-01 07:40 | 27min 55.003s | 1.3G | terminó | `python -m experiments.lazo.l89 own 41,42,43,44,45,46,47` | 91120186 | L89 |
| vuelta134 | 01-01 08:08 | 29min 22.214s | 1.2G | terminó | `python -m experiments.lazo.l89 exam 41,42,43,44,45,46,47` | 7abc29dd | L89 |
| vuelta168 | 01-01 08:37 | 2min 4.449s | 1.2G | terminó | `python -m experiments.lazo.batch "look_back curve 41,42,43,44,45,46,47 77" then "look_back curve 41,42,43,44,45,46,47 78"` | ea3607b9 | L104 |
| vuelta169 | 01-01 08:40 | 2min 2.947s | 1.8G | terminó | `python -m experiments.lazo.look_blur_ready 1,2` | dec57e2a | L74 |
| vuelta157 | 01-01 08:42 | 36min 21.074s | 1.2G | terminó | `python -m experiments.lazo.l98 steady 41,42,43,44,45,46,47` | 6dc6b920 | [L99](L99.md) |
| vuelta167 | 01-01 09:18 | 35min 18.880s | 1.4G | terminó | `python -m experiments.lazo.l104 41,42,43,44,45,46,47` | 0be6f843 | L104 |
| vuelta158 | 01-01 09:53 | 10min 44.522s | 1.2G | terminó | `python -m experiments.lazo.l98 examsteady 41,42,43,44,45,46,47` | 5b976b6a | [L99](L99.md) |
| vuelta164 | 01-01 10:04 | 33min 25.390s | 1.2G | terminó | `python -m experiments.lazo.l103 own 41,42,43,44,45,46,47` | 17258f47 | [L103](L103.md) |
| vuelta156 | 01-01 10:37 | 13min 44.301s | 1.2G | terminó | `python -m experiments.lazo.l98 examsoft 41,42,43,44,45,46,47` | ddd7c550 | [L98](L98.md) |
| vuelta181 | 01-01 10:51 | 42min 10.056s | 1.5G | terminó | `python -m experiments.lazo.l110 lasting 41,42,43,44,45,46,47` | 57f6c6e5 | L110 |
| vuelta187 | 01-01 11:33 | 5min 25.976s | 1.2G | terminó | `python -m experiments.lazo.sin_cerebro 2 "repartida quieto eje 21,22,23,24,25,26,27 minutes=10 at=1,2,3,5"` | e13d563a | — |
| vuelta188 | 01-01 11:39 | 6min 54.581s | 1.1G | terminó | `python -m experiments.lazo.sin_cerebro 2 "ajena quieto eje 21,22,23,24,25,26,27 minutes=3" "repartida quieto eje>invertido 21,22,23,24,25,26,27 then=8 at=0,1,2,3,5"` | 2b77f3f7 | — |
| vuelta185 | 01-01 11:46 | 21min 49.253s | 1.3G | terminó | `python -m experiments.lazo.l112 own 41,42,43,44,45,46,47` | 2b77f3f7 | [L112](L112.md) |
| vuelta189 | 01-01 12:07 | 6min 36.478s | 1G | terminó | `python -m experiments.lazo.l113 eye,fly,walk,search 41,42,43,44,45,46,47` | fc51e86a | L113 |
| vuelta192 | 01-01 12:14 | 9min 7.556s | 1.5G | terminó | `python -m experiments.lazo.l115 walk,deaf,no25,no19 41,42,43,44,45,46,47` | d41815cf | L115 |
| vuelta194 | 01-01 12:23 | 7min 21.113s | 1.5G | terminó | `python -m experiments.lazo.l117 eye,walk,lived,soft,no25,no19 41,42,43,44,45,46,47` | a559f45c | L117 |
| vuelta186 | 01-01 12:31 | 7min 52.265s | 1.1G | terminó | `python -m experiments.lazo.l112 exam 41,42,43,44,45,46,47` | 0e0af9a0 | [L112](L112.md) |
| vuelta195 | 01-01 12:38 | 5min 31.305s | 1.3G | terminó | `python -m experiments.lazo.l118 walk,search,strong,apart,wander 41,42,43,44,45,46,47` | f4b08b32 | L118 |
| vuelta172 | 01-01 12:44 | 19min 18.561s | 1.2G | terminó | `python -m experiments.lazo.l106 own 41,42,43,44,45,46,47` | 7778afdd | L106 |
| vuelta197 | 01-01 13:03 | 1min 814ms | 597.7M | terminó | `python -m experiments.lazo.l120 41,42,43,44,45,46,47` | 15d66723 | [L120](L120.md) |
| vuelta196 | 01-01 13:04 | 1min 57.895s | 1.1G | terminó | `python -m experiments.lazo.compass sweep 1 300 lr=.1,.4 width=1,2 own=6,8` | 26f91f39 | L119 |
| vuelta198 | 01-01 13:06 | 1min 45.137s | 600M | terminó | `python -m experiments.lazo.l120 41,42,43,44,45,46,47 l99` | e08db23a | [L120](L120.md) |
| vuelta173 | 01-01 13:08 | 7min 2.680s | 1.1G | terminó | `python -m experiments.lazo.l106 exam 41,42,43,44,45,46,47` | e08db23a | L106 |
| vuelta199 | 01-01 13:15 | 21.248s | 597.2M | terminó | `python -m experiments.lazo.l121 CARPETA 21,22,23,24,25,26,27` | e08db23a | [L121](L121.md) |
| vuelta193 | 01-01 13:15 | 21min 33.864s | 1.3G | terminó | `python -m experiments.lazo.l112 without 41,42,43,44,45,46,47` | e08db23a | [L112](L112.md) |
| vuelta202 | 01-01 13:37 | 1.013s | 84.2M | terminó | `python -m experiments.lazo.look_ring` | d50d5f31 | — |
| vuelta200 | 01-01 13:37 | 3min 4.013s | 1G | terminó | `python -m experiments.lazo.l122 CARPETA` | d50d5f31 | [L122](L122.md) |
| vuelta203 | 01-01 13:40 | 7min 45.218s | 1.1G | terminó | `python -m experiments.lazo.l112 examwithout 41,42,43,44,45,46,47` | 248966c2 | [L112](L112.md) |
| vuelta201 | 01-01 13:48 | 1min 49.618s | 598.7M | terminó | `python -m experiments.lazo.l120 41,42,43,44,45,46,47 l99 exam` | c49d9f3d | [L120](L120.md) |
| vuelta204 | 01-01 13:50 | 13min 58.853s | 1.3G | terminó | `python -m experiments.lazo.l123 CARPETA 120` | fd0e2a9c | [L123](L123.md) |
| vuelta206 | 01-01 14:04 | 1min 16.017s | 652.4M | terminó | `python -m experiments.lazo.l124 bench 41,42,43,44,45,46,47` | 9b11c395 | [L124](L124.md) |
| vuelta207 | 01-01 14:05 | 6min 26.884s | 1.1G | terminó | `python -m experiments.lazo.l124 exam 41,42,43,44,45,46,47` | 9b11c395 | [L124](L124.md) |
| vuelta210 | 01-01 14:11 | 21min 27.266s | 1.4G | terminó | `python -m experiments.lazo.l125 CARPETA slow,none,40` | a13e50be | [L125](L125.md) |
| vuelta213 | 01-01 14:33 | 2min 20.553s | 1G | terminó | `python -m experiments.lazo.look_credit CARPETA 21,22,23 200 cord,right,inverted` | efb62b3c | [L127](L127.md) |
| vuelta212 | 01-01 14:35 | 34min 51.735s | 1.3G | terminó | `python -m experiments.lazo.l127 steady,uneasy,off 41,42,43,44,45,46,47` | b15b1cf2 | [L127](L127.md) |
| vuelta216 | 01-01 15:10 | 2min 33.724s | 1019.2M | terminó | `python -m experiments.lazo.l129 CARPETA pilot` | 7c6cb5b2 | [L129](L129.md) |
| vuelta218 | 01-01 15:13 | 1h 119ms | 1G | interrumpida: llegó a su límite de tiempo | `python -m experiments.lazo.l129 CARPETA 0,40,120 30` | 84da47f4 | [L129](L129.md) |
| vuelta220 | 01-01 16:13 | 42min 54.644s | 1G | terminó | `python -m experiments.lazo.l132 CARPETA foresee:120,foresee:0,slow:120` | 93cf6e0f | [L132](L132.md) |
| vuelta225 | 01-01 16:56 | 13min 33.050s | 1G | terminó | `python -m experiments.lazo.l132 CARPETA quick:120` | 2f0abf25 | [L132](L132.md) |
| vuelta226 | 01-01 17:11 | 18min 19.344s | 1.3G | terminó | `python -m experiments.lazo.l133 CARPETA foresee-within,foresee-dealt 120` | 2f0abf25 | [L133](L133.md) |
| vuelta221 | 01-01 17:35 | 27min 17.521s | 1.2G | terminó | `python -m experiments.lazo.l130 CARPETA 120 21,22,23,24,25` | 2f0abf25 | [L130](L130.md) |
| vuelta222 | 01-01 18:02 | 19min 10.796s | 679.2M | terminó | `python -m experiments.lazo.l130 CARPETA 120 26,27` | 2f0abf25 | [L130](L130.md) |
| vuelta224 | 01-01 18:34 | 14min 54.685s | 1G | terminó | `python -m experiments.lazo.l132 CARPETA half:120` | 2f0abf25 | [L132](L132.md) |
| vuelta223 | 01-01 18:49 | 3min 5.787s | 1G | terminó | `python -m experiments.lazo.look_rover foresee 41,42,43,44,45,46,47 360 0` | 2f0abf25 | [L132](L132.md) |
| vuelta219 | 01-01 18:56 | 38min 33.198s | 1.1G | terminó | `python -m experiments.lazo.l131 CARPETA slow,both,sum 0` | 2f0abf25 | [L131](L131.md) |
| vuelta208 | 01-01 19:40 | 21min 6.225s | 1.2G | terminó | `python -m experiments.lazo.l124 life 41,42,43,44,45,46,47` | 2f0abf25 | [L124](L124.md) |
| vuelta209 | 01-01 20:02 | 5min 44.810s | 1.1G | terminó | `python -m experiments.lazo.l124 examlife 41,42,43,44,45,46,47` | 2f0abf25 | [L124](L124.md) |
| vuelta215 | 01-01 20:27 | 3min 56.697s | 1.3G | terminó | `python -m experiments.lazo.look_credit CARPETA 21,22,23 200 cord,inverted hush=3 first=300` | a24be282 | [L127](L127.md) |
| vuelta214 | 01-01 20:31 | 18min 46.787s | 1.3G | terminó | `python -m experiments.lazo.l128 CARPETA 0,40,120` | a24be282 | [L128](L128.md) |
| vuelta211 | 01-01 20:55 | 12min 47.485s | 1.3G | terminó | `python -m experiments.lazo.l126 CARPETA sight,sightnone` | a24be282 | [L126](L126.md) |
| vuelta205 | 01-01 21:08 | 3min 53.410s | 210.3M | terminó | `python -m experiments.lazo.compass sweep 1 7200 lr=.02,.06 own=8 cell=.3 hear=1 pen=0 slow=.5,.9 late=.05,.1 gate=100 swing=20 both=6 bridge=15 size=400 peak=14 width=3 small` | a24be282 | L119 |
| vuelta131 | 01-01 21:14 | 18min 57.827s | 1.2G | terminó | `python -m experiments.lazo.l88 own 41,42,43,44,45,46,47` | a24be282 | [L88](L88.md) |
| vuelta227 | 01-01 21:33 | 43.930s | 758.4M | terminó | `python -m experiments.lazo.batch "mb_count CARPETA" then "look_mb CARPETA 21,22,23"` | 38e86872 | [L134](L134.md) |
| vuelta132 | 01-01 21:34 | 6min 17.798s | 1.1G | terminó | `python -m experiments.lazo.l88 exam 41,42,43,44,45,46,47` | 38e86872 | [L88](L88.md) |
| vuelta101 | 01-01 21:41 | 13min 59.455s | 1.7G | terminó | `python -m experiments.lazo.l77 4901,4902,4903,5001,5002,5003,5004` | 38e86872 | L77 |
| vuelta183 | 01-01 21:56 | 18min 42.336s | 1.1G | terminó | `python -m experiments.lazo.l98 steady 48,49,50,51,52,53,54` | 38e86872 | [L99](L99.md) |
| vuelta228 | 01-01 22:42 | 8min 51.097s | 779.9M | terminó | `python -m experiments.lazo.l98 examsteady 48,49,50,51,52,53,54` | 82f7389b | [L98](L98.md) |
| vuelta152 | 01-01 23:01 | 6min 30.103s | 1.1G | terminó | `python -m experiments.lazo.l98 exam 41,42,43,44,45,46,47` | efc0c91f | [L98](L98.md) |
| vuelta229 | 01-01 23:09 | 45.877s | 473.3M | terminó | `python -m experiments.lazo.l135` | cf64403e | [L135](L135.md) |
| vuelta191 | 01-01 23:13 | 15min 48.609s | 1.1G | terminó | `python -m experiments.lazo.l114 soft 41,42,43,44,45,46,47` | 140ec0ab | L114 |
| vuelta230 | 01-01 23:29 | 21.632s | 632M | terminó | `python -m experiments.lazo.look_mb CARPETA 21,22,23 1 brake,born` | fdf8124e | [L136](L136.md) |
| vuelta231 | 01-01 23:30 | 1min 40.894s | 598.5M | terminó | `python -m experiments.lazo.l136 CARPETA paired,none` | fdf8124e | [L136](L136.md) |
| vuelta232 | 01-01 23:31 | 1min 52.181s | 597.9M | terminó | `python -m experiments.lazo.l136 CARPETA unpaired,plug` | 5900dfbf | [L136](L136.md) |
| vuelta190 | 01-01 23:33 | 16min 29.166s | 1.1G | terminó | `python -m experiments.lazo.l114 steady 41,42,43,44,45,46,47` | 5900dfbf | L114 |
| vuelta233 | 01-01 23:50 | 2min 40.165s | 742.3M | terminó | `python -m experiments.lazo.l137 CARPETA` | 93b75b85 | [L137](L137.md) |
| vuelta176 | 01-01 23:52 | 2min 40.477s | 1.6G | terminó | `python -m experiments.lazo.l108 draw 134,class,none 41,42,43,44,45,46,47` | 93b75b85 | L108 |
| vuelta234 | 01-01 23:55 | 2min 30.409s | 781.2M | terminó | `python -m experiments.lazo.l138 CARPETA` | 9fb33d99 | [L138](L138.md) |
| vuelta235 | 01-01 23:57 | 4min 9.306s | 740.9M | terminó | `python -m experiments.lazo.l139 CARPETA` | 7d5b5f2c | [L139](L139.md) |
| vuelta177 | 02-01 00:02 | 7min 22.695s | 1.3G | terminó | `python -m experiments.lazo.l108 fly 41,42,43,44,45,46,47` | df21d067 | L108 |
| vuelta236 | 02-01 00:09 | 11min 30.385s | 757.4M | terminó | `python -m experiments.lazo.l140 CARPETA` | ea1771d3 | [L140](L140.md) |
| vuelta178 | 02-01 00:20 | 14min 40.159s | 1.7G | terminó | `python -m experiments.lazo.l108 134 41,42,43,44,45,46,47` | ea1771d3 | L108 |
| vuelta237 | 02-01 00:35 | 13min 28.731s | 751.1M | terminó | `python -m experiments.lazo.l141 CARPETA` | fdcea922 | [L141](L141.md) |
| vuelta238 | 02-01 00:49 | 3min 27.666s | 599.1M | terminó | `python -m experiments.lazo.l142 CARPETA things_body,body_things 21 20 4` | fdcea922 | [L142](L142.md) (página posterior a la corrida) |
| vuelta179 | 02-01 00:53 | 6min 6.069s | 1.7G | terminó | `python -m experiments.lazo.l108 class 41,42,43,44,45,46,47` | a53f8de7 | L108 |
| vuelta239 | 02-01 00:59 | 29min 58.285s | 994M | terminó | `python -m experiments.lazo.l142 CARPETA` | 51f4c742 | [L142](L142.md) |
| vuelta240 | 02-01 01:29 | 8min 56.506s | 798.4M | terminó | `python -m experiments.lazo.l143 CARPETA` | 62fa57e6 | [L143](L143.md) |
| vuelta180 | 02-01 01:38 | 7min 54.464s | 1.8G | terminó | `python -m experiments.lazo.l108 none 41,42,43,44,45,46,47` | 985b2673 | L108 |
| vuelta241 | 02-01 01:46 | 2min 42.550s | 811.7M | terminó | `python -m experiments.lazo.l144 CARPETA` | 80fd13c1 | [L144](L144.md) |
| vuelta242 | 02-01 01:48 | 21min 57.182s | 882.7M | terminó | `python -m experiments.lazo.l145 CARPETA` | 2c24802f | [L145](L145.md) |
| vuelta243 | 02-01 02:10 | 1min 17.272s | 884M | terminó | `python -m experiments.lazo.l144 CARPETA zone` | d3577b46 | [L144](L144.md) |
| vuelta245 | 02-01 02:12 | 47.390s | 695.2M | terminó | `python -m experiments.lazo.l147 CARPETA thing,alone 21 20 1` | d3577b46 | [L147](L147.md) |
| vuelta244 | 02-01 02:14 | 20min 6.282s | 759M | terminó | `python -m experiments.lazo.l146 CARPETA` | 8661833c | [L146](L146.md) |
| vuelta247 | 02-01 02:34 | 17.938s | 599.1M | terminó | `python -m experiments.lazo.look_channels CARPETA 21` | 1a47683a | [L144](L144.md) |
| vuelta246 | 02-01 02:35 | 12min 6.513s | 920.8M | terminó | `python -m experiments.lazo.l147 CARPETA` | 1a47683a | [L147](L147.md) |
| vuelta250 | 02-01 02:47 | 24.986s | 598.7M | terminó | `python -m experiments.lazo.look_channels CARPETA 21` | 902b9f6f | [L144](L144.md) |
| vuelta248 | 02-01 02:47 | 24.236s | 597.4M | terminó | `python -m experiments.lazo.look_flight CARPETA 21,22,23` | 902b9f6f | [L140](L140.md) |
| vuelta249 | 02-01 02:48 | 25.619s | 598.8M | terminó | `python -m experiments.lazo.look_flight CARPETA 21,22,23 inout` | 902b9f6f | [L140](L140.md) |
| vuelta143 | 02-01 02:48 | 13min 56.986s | 1.1G | terminó | `python -m experiments.lazo.l94 own 41,42,43,44,45,46,47` | 902b9f6f | L94 |
| vuelta252 | 02-01 03:02 | 1min 34.215s | 610.5M | terminó | `python -m experiments.lazo.l149 CARPETA gain,state 21 4` | 0d596811 | [L149](L149.md) |
| vuelta251 | 02-01 03:04 | 22min 37.141s | 1G | terminó | `python -m experiments.lazo.l148 CARPETA` | 0d596811 | [L148](L148.md) |
| vuelta255 | 02-01 03:27 | 53.879s | 711.5M | terminó | `python -m experiments.lazo.l150 CARPETA a_pays,b_pays 21 4` | b11038cc | [L150](L150.md) |
| vuelta253 | 02-01 03:28 | 22min 8.620s | 756.7M | terminó | `python -m experiments.lazo.l149 CARPETA` | b11038cc | [L149](L149.md) |
| vuelta257 | 02-01 03:50 | 5.114s | 598.8M | falló: el programa salió con error 1 | `python -m experiments.lazo.look_collide CARPETA` | c1b22d4e | [L148](L148.md) |
| vuelta258 | 02-01 03:52 | 2.159s | 475M | terminó | `python -m experiments.lazo.look_state_dan` | c1b22d4e | [L149](L149.md) |
| vuelta254 | 02-01 03:54 | 13min 28.115s | 1.1G | terminó | `python -m experiments.lazo.l94 exam 41,42,43,44,45,46,47` | c1b22d4e | L94 |
| vuelta259 | 02-01 04:07 | 2min 10.809s | 989.3M | terminó | `python -m experiments.lazo.look_collide CARPETA` | 6604a07f | [L148](L148.md) |
| vuelta262 | 02-01 04:14 | 1min 54.829s | 598.6M | terminó | `python -m experiments.lazo.l151 CARPETA 21 20` | 2a673a72 | [L151](L151.md) (página posterior a la corrida) |
| vuelta264 | 02-01 04:18 | 2.070s | 475.2M | terminó | `python -m experiments.lazo.look_state_dan` | 0c96d325 | [L149](L149.md) |
| vuelta266 | 02-01 04:19 | 4.272s | 597.8M | terminó | `python -m experiments.lazo.look_eyes out/lazo/l94/own_{}.npz@0` | 0c96d325 | L94 |
| vuelta267 | 02-01 04:20 | 25min 14.033s | 1G | terminó | `python -m experiments.lazo.l148 CARPETA` | 0c96d325 | [L148](L148.md) |
| vuelta268 | 02-01 04:45 | 6min 11.681s | 902M | terminó | `python -m experiments.lazo.l150 CARPETA` | 9237fb09 | [L150](L150.md) |
| vuelta269 | 02-01 04:51 | 20min 8.348s | 927.8M | terminó | `python -m experiments.lazo.l151 CARPETA` | 7c6970be | [L151](L151.md) |
| vuelta270 | 02-01 05:11 | 1min 45.883s | 987.7M | terminó | `python -m experiments.lazo.l152 CARPETA all,still,free 21 4` | 6788069d | [L152](L152.md) |
| vuelta272 | 02-01 05:13 | 3.414s | 540.4M | terminó | `python -m experiments.lazo.look_colour` | 7dec82ea | [L150](L150.md) |
| vuelta273 | 02-01 05:13 | 46.479s | 598.9M | terminó | `python -m experiments.lazo.look_reflex CARPETA` | 7dec82ea | [L151](L151.md) |
| vuelta274 | 02-01 05:17 | 1min 3.266s | 657.7M | terminó | `python -m experiments.lazo.l86 own 41,42,43,44,45,46,47` | c9643bd1 | L86 |
| vuelta275 | 02-01 05:18 | 23min 22.579s | 1001.7M | terminó | `python -m experiments.lazo.l152 CARPETA` | c9643bd1 | [L152](L152.md) |
| vuelta279 | 02-01 05:41 | 2.883s | 599.4M | falló: el programa salió con error 1 | `python -m experiments.lazo.look_drift` | 0708a248 | [L151](L151.md) |
| vuelta277 | 02-01 05:41 | 4.005s | 541.8M | terminó | `python -m experiments.lazo.look_colour 200` | 0708a248 | [L150](L150.md) |
| vuelta278 | 02-01 05:41 | 3.723s | 475.9M | terminó | `python -m experiments.lazo.look_colour_state` | 0708a248 | [L150](L150.md) |
| vuelta280 | 02-01 05:43 | 3.020s | 598.1M | terminó | `python -m experiments.lazo.look_drift CARPETA` | eef38f71 | [L151](L151.md) |
| vuelta281 | 02-01 05:48 | 2min 46.234s | 802.6M | terminó | `python -m experiments.lazo.look_latch CARPETA` | d91a8606 | [L151](L151.md) |
| vuelta282 | 02-01 05:54 | 2min 33.890s | 809M | terminó | `python -m experiments.lazo.look_latch CARPETA` | 66832491 | [L151](L151.md) |
| vuelta283 | 02-01 05:59 | 3min 903ms | 777.2M | terminó | `python -m experiments.lazo.l153 CARPETA change,short 21 4` | 635f14c4 | [L153](L153.md) (página posterior a la corrida) |
| vuelta284 | 02-01 06:03 | 27min 6.578s | 1G | terminó | `python -m experiments.lazo.l153 CARPETA change` | 7d829319 | [L153](L153.md) |
| vuelta287 | 02-01 06:30 | 3.657s | 598.7M | terminó | `python -m experiments.lazo.look_seen` | 1c3b5b12 | [L151](L151.md) |
| vuelta288 | 02-01 06:30 | 1min 24.180s | 598.8M | terminó | `python -m experiments.lazo.l154 CARPETA eye 21 4` | 1c3b5b12 | [L154](L154.md) (página posterior a la corrida) |
| vuelta285 | 02-01 06:32 | 27min 11.665s | 1G | terminó | `python -m experiments.lazo.l153 CARPETA same` | 1c3b5b12 | [L153](L153.md) |
| vuelta290 | 02-01 06:59 | 7.107s | 598.7M | terminó | `python -m experiments.lazo.look_pursuit CARPETA` | e4c181b8 | [L155](L155.md) |
| vuelta286 | 02-01 06:59 | 9min 5.955s | 672M | terminó | `python -m experiments.lazo.look_onset CARPETA` | e4c181b8 | [L151](L151.md) |
| vuelta291 | 02-01 07:08 | 8.257s | 598.6M | terminó | `python -m experiments.lazo.look_pursuit CARPETA` | 23acd8c8 | [L155](L155.md) |
| vuelta292 | 02-01 07:08 | 1min 53.368s | 777.1M | terminó | `python -m experiments.lazo.look_roads CARPETA` | 23acd8c8 | [L155](L155.md) |
| vuelta289 | 02-01 07:10 | 14min 43.018s | 1G | terminó | `python -m experiments.lazo.l154 CARPETA` | 23acd8c8 | [L154](L154.md) |
| vuelta293 | 02-01 07:25 | 1min 25.737s | 598.5M | terminó | `python -m experiments.lazo.l155 CARPETA roads 21 4` | 64d3e7de | [L155](L155.md) |
| vuelta295 | 02-01 07:26 | 40min 33.082s | 1G | terminó | `python -m experiments.lazo.l153 CARPETA back,new` | 64d3e7de | [L156](L156.md) |
| vuelta298 | 02-01 08:07 | 6.499s | 755.9M | terminó | `python -m experiments.lazo.look_hears CARPETA` | aa8c0646 | [L155](L155.md) |
| vuelta299 | 02-01 08:07 | 28.647s | 598.6M | terminó | `python -m experiments.lazo.look_front CARPETA` | aa8c0646 | [L155](L155.md) |
| vuelta296 | 02-01 08:08 | 1min 18.421s | 739.7M | terminó | `python -m experiments.lazo.look_gain CARPETA` | aa8c0646 | [L155](L155.md) |
| vuelta297 | 02-01 08:09 | 1min 45.024s | 757.7M | terminó | `python -m experiments.lazo.look_clamp CARPETA` | 43ac10be | [L155](L155.md) |
| vuelta294 | 02-01 08:11 | 24min 48.764s | 1001.1M | terminó | `python -m experiments.lazo.l155 CARPETA` | cce815a1 | [L155](L155.md) |
| vuelta302 | 02-01 08:35 | 4.719s | 598.9M | falló: el programa salió con error 1 | `python -m experiments.lazo.l158 CARPETA knob 21 2` | 37749d80 | [L158](L158.md) |
| vuelta300 | 02-01 08:36 | 1min 893ms | 734.3M | terminó | `python -m experiments.lazo.look_arousal CARPETA` | 37749d80 | [L155](L155.md) |
| vuelta305 | 02-01 08:37 | 2min 19.785s | 598.5M | terminó | `python -m experiments.lazo.l158 CARPETA knob 21 2` | 0e63529a | [L158](L158.md) |
| vuelta301 | 02-01 08:39 | 1min 8.759s | 760.6M | terminó | `python -m experiments.lazo.look_aipg CARPETA` | c0b6d572 | [L155](L155.md) |
| vuelta304 | 02-01 08:40 | 6.249s | 1.1G | interrumpida: pasó su tope de memoria | `python -m experiments.lazo.look_wakes CARPETA` | c0b6d572 | [L155](L155.md) |
| vuelta303 | 02-01 08:40 | 40min 45.011s | 1G | terminó | `python -m experiments.lazo.l158 CARPETA` | c0b6d572 | [L158](L158.md) |
| vuelta312 | 02-01 09:21 | 3.261s | 598.9M | terminó | `python -m experiments.lazo.look_cells CARPETA` | ea9b94ec | [L156](L156.md) |
| vuelta306 | 02-01 09:22 | 8.251s | 1.1G | interrumpida: pasó su tope de memoria | `python -m experiments.lazo.look_wakes CARPETA` | ea9b94ec | [L155](L155.md) |
| vuelta307 | 02-01 09:22 | 1min 2.896s | 737M | terminó | `python -m experiments.lazo.look_chase CARPETA` | ea9b94ec | [L158](L158.md) |
| vuelta308 | 02-01 09:24 | 1min 55.672s | 748.6M | terminó | `python -m experiments.lazo.look_dose CARPETA` | ea9b94ec | [L158](L158.md) |
| vuelta316 | 02-01 09:26 | 13.678s | 718.3M | terminó | `python -m experiments.lazo.look_wakes CARPETA` | 2adab1bf | [L155](L155.md) |
| vuelta309 | 02-01 09:27 | 50.312s | 747.5M | falló: el programa salió con error 1 | `python -m experiments.lazo.look_where CARPETA` | a2018a19 | [L158](L158.md) |
| vuelta310 | 02-01 09:28 | 1min 15.306s | 843.9M | terminó | `python -m experiments.lazo.look_own CARPETA` | 622ca920 | [L158](L158.md) |
| vuelta311 | 02-01 09:29 | 1min 17.624s | 752.6M | terminó | `python -m experiments.lazo.look_late CARPETA` | 836d44ff | [L158](L158.md) |
| vuelta315 | 02-01 09:34 | 42.018s | 751.7M | terminó | `python -m experiments.lazo.look_lc10 CARPETA` | 403e9fe4 | [L158](L158.md) |
| vuelta317 | 02-01 09:37 | 1min 4.293s | 731.1M | terminó | `python -m experiments.lazo.look_pfl3 CARPETA` | a29f658f | [L158](L158.md) |
| vuelta318 | 02-01 09:38 | 50.564s | 751.9M | terminó | `python -m experiments.lazo.look_where CARPETA` | 1115663c | [L158](L158.md) |
| vuelta320 | 02-01 09:41 | 53.648s | 731M | terminó | `python -m experiments.lazo.look_lc10which CARPETA` | 1bf61f03 | [L158](L158.md) |
| vuelta319 | 02-01 09:45 | 3min 7.601s | 599.3M | terminó | `python -m experiments.lazo.l160 CARPETA eye 21 2` | 331f4224 | [L160](L160.md) |
| vuelta322 | 02-01 09:48 | 41.891s | 598.6M | terminó | `python -m experiments.lazo.l161 CARPETA pull 21 20` | 331f4224 | [L161](L161.md) |
| vuelta313 | 02-01 09:48 | 1min 25.715s | 598.8M | terminó | `python -m experiments.lazo.l159 CARPETA knob 21 2` | 331f4224 | [L159](L159.md) |
| vuelta324 | 02-01 09:52 | 5.292s | 735.3M | terminó | `python -m experiments.lazo.look_croad CARPETA map` | 58d5e52e | [L158](L158.md) |
| vuelta325 | 02-01 09:52 | 2min 32.675s | 639.7M | terminó | `python -m experiments.lazo.look_croad CARPETA` | 58d5e52e | [L158](L158.md) |
| vuelta323 | 02-01 09:55 | 41min 11.582s | 674.8M | terminó | `python -m experiments.lazo.l161 CARPETA` | 58d5e52e | [L161](L161.md) |
| vuelta330 | 02-01 10:36 | 1min 33.452s | 598.8M | terminó | `python -m experiments.lazo.l162 CARPETA turns 21 20` | 4ff4ed57 | [L162](L162.md) |
| vuelta331 | 02-01 10:38 | 15min 26.429s | 915M | terminó | `python -m experiments.lazo.l162 CARPETA play` | 4ff4ed57 | [L162](L162.md) |
| vuelta338 | 02-01 10:53 | 3min 20.067s | 599.4M | terminó | `python -m experiments.lazo.l163 CARPETA played 21 2` | 051d4791 | [L163](L163.md) |
| vuelta336 | 02-01 10:57 | 44.518s | 599M | terminó | `python -m experiments.lazo.l164 CARPETA pull 21 20` | a77d6e07 | [L164](L164.md) |
| vuelta332 | 02-01 10:57 | 27min 19.677s | 719.6M | terminó | `python -m experiments.lazo.l162 CARPETA turns` | a77d6e07 | [L162](L162.md) |
| vuelta342 | 02-01 11:25 | 3.421s | 777.3M | terminó | `python -m experiments.lazo.look_heard CARPETA` | aca2ed69 | [L165](L165.md) |
| vuelta339 | 02-01 11:25 | 21min 15.004s | 823.7M | terminó | `python -m experiments.lazo.l163 CARPETA cells 21,22` | aca2ed69 | [L163](L163.md) |
| vuelta343 | 02-01 11:46 | 43.620s | 799.9M | terminó | `python -m experiments.lazo.l165 CARPETA free 21 20` | 85775dca | [L165](L165.md) |
| vuelta345 | 02-01 11:47 | 46.818s | 670M | terminó | `python -m experiments.lazo.l166 CARPETA fired_free,quiet_free 21 20` | 85775dca | [L166](L166.md) |
| vuelta340 | 02-01 11:48 | 23min 47.009s | 830.6M | terminó | `python -m experiments.lazo.l163 CARPETA cells,played 23` | 85775dca | [L163](L163.md) |
| vuelta348 | 02-01 12:12 | 3min 23.429s | 600M | terminó | `python -m experiments.lazo.l167 CARPETA slow 21 4` | 6d9a0452 | [L167](L167.md) |
| vuelta350 | 02-01 12:15 | 46.220s | 599.4M | terminó | `python -m experiments.lazo.l168 CARPETA rest_free 21 20` | d132ee1c | [L168](L168.md) |
| vuelta341 | 02-01 12:16 | 23min 52.703s | 867.8M | terminó | `python -m experiments.lazo.l163 CARPETA played 21,22` | d132ee1c | [L163](L163.md) |
| vuelta352 | 02-01 12:40 | 11.488s | 740.8M | terminó | `python -m experiments.lazo.look_says CARPETA 21,22,23 .125` | 25dce3a2 | [L169](L169.md) |
| vuelta353 | 02-01 12:40 | 55.957s | 725.1M | terminó | `python -m experiments.lazo.look_says CARPETA` | 25dce3a2 | [L169](L169.md) |
| vuelta344 | 02-01 12:41 | 4.726s | 950M | interrumpida: pasó su tope de memoria | `python -m experiments.lazo.l165 CARPETA` | 25dce3a2 | [L165](L165.md) |
| vuelta349 | 02-01 12:41 | 21.850s | 950M | interrumpida: pasó su tope de memoria | `python -m experiments.lazo.l167 CARPETA` | 25dce3a2 | [L167](L167.md) |
| vuelta346 | 02-01 12:42 | 13min 29.885s | 812.3M | terminó | `python -m experiments.lazo.l166 CARPETA fired_free,fired_pull,fired_late` | 25dce3a2 | [L166](L166.md) |
| vuelta354 | 02-01 12:55 | 3min 19.497s | 1012M | terminó | `python -m experiments.lazo.l169 CARPETA tutu 21,22,23 4` | fa7294c4 | [L169](L169.md) |
| vuelta358 | 02-01 12:58 | 15min 34.499s | 812.3M | terminó | `python -m experiments.lazo.l169 CARPETA tutu 21,22` | f8635e8a | [L169](L169.md) |
| vuelta362 | 02-01 13:14 | 57.725s | 707.8M | terminó | `python -m experiments.lazo.look_crawl CARPETA` | 23be05da | [L169](L169.md) |
| vuelta359 | 02-01 13:15 | 14min 43.945s | 598.5M | terminó | `python -m experiments.lazo.l169 CARPETA tutu 23` | a24ea1a4 | [L169](L169.md) |
| vuelta363 | 02-01 13:30 | 53.356s | 680.5M | terminó | `python -m experiments.lazo.look_ownbrake CARPETA` | 872049a2 | [L170](L170.md) |
| vuelta357 | 02-01 13:31 | 10min 37.504s | 821M | terminó | `python -m experiments.lazo.l165 CARPETA` | 872049a2 | [L165](L165.md) |
| vuelta364 | 02-01 13:41 | 15min 44.184s | 816.5M | terminó | `python -m experiments.lazo.l170 CARPETA brake 21,22` | a2eda0ac | [L170](L170.md) |
| vuelta365 | 02-01 13:57 | 5min 13.832s | 864.5M | terminó | `python -m experiments.lazo.l170 CARPETA late` | 266d99c0 | [L170](L170.md) |
| vuelta366 | 02-01 14:02 | 15min 10.670s | 832.1M | terminó | `python -m experiments.lazo.l170 CARPETA brake,whole 23` | cad13ddb | [L170](L170.md) |
| vuelta367 | 02-01 14:17 | 15min 51.011s | 806.6M | terminó | `python -m experiments.lazo.l170 CARPETA whole 21,22` | 5e71eefc | [L170](L170.md) |
| vuelta372 | 02-01 14:33 | 2min 58.120s | 879.7M | terminó | `python -m experiments.lazo.look_loud CARPETA` | 4cc2b5f8 | [L170](L170.md) |
| vuelta371 | 02-01 14:36 | 36.994s | 950M | interrumpida: pasó su tope de memoria | `python -m experiments.lazo.look_otherbody CARPETA` | c3a48a72 | [L172](L172.md) |
| vuelta368 | 02-01 14:37 | 20min 13.141s | 812.3M | terminó | `python -m experiments.lazo.l171 CARPETA trial 21,22` | c3a48a72 | [L171](L171.md) |
| vuelta379 | 02-01 14:57 | 1min 28.277s | 598.9M | terminó | `python -m experiments.lazo.look_echo CARPETA` | c2c0d80a | [L173](L173.md) |
| vuelta373 | 02-01 14:58 | 4min 36.274s | 762.2M | terminó | `python -m experiments.lazo.look_otherbody CARPETA 21,22` | c2c0d80a | [L172](L172.md) |
| vuelta374 | 02-01 15:03 | 4min 23.329s | 599M | terminó | `python -m experiments.lazo.look_otherbody CARPETA 23` | d8150ac0 | [L172](L172.md) |
| vuelta369 | 02-01 15:07 | — | — | corriendo | `python -m experiments.lazo.l171 CARPETA trial,gain 23` | d8150ac0 | [L171](L171.md) |
