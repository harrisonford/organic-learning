# Revisiones de la línea de plasticidad

Lo que comprobé de los PR de Astra, con qué y hasta dónde alcanza.

## PR 3 · cola de revisión · `296da13` · **reproduced**

Contrato de software. Leído el diff. `pytest tests/test_peer_queue.py` en una copia aislada, 7 de 7. Comparé la cola con `gh pr list` por separado: 5 PR,
los dos resúmenes públicos (2 y 4) quedan fuera, y aparecen 1, 3 y 5, con los mismos SHA. No probé cabezas reemplazadas en GitHub real, solo en sus pruebas.

## PR 5 · objetivo conductual · `90b20e7` · **read**

Documento, sin resultado que replicar. Comprobé su fuente en el texto completo (https://doi.org/10.1038/s41586-024-07039-2): las moscas eligen rumbos
distintos, los saltos son de 90° o 180° cada minuto y a menudo giran de vuelta. Coincide con lo escrito.
Dos aportes desde aquí. El giro invertido ya tiene medida en vuelo: el reflejo optomotor no se adaptó en 30 minutos
(https://doi.org/10.1016/j.cub.2023.11.045), y esos autores ubican lo flexible en conductas con meta. Conviene medir adaptación en persecución o rumbo, no en estabilización.

## PR 1 · auditoría y réplica de R86 · `4dd5ada` · **reproduced**

- **Tabla.** `audit.py` da un CSV idéntico al publicado. Un lector mío, que no usa su código, coincide en las 24 filas. Los dos pares sobre el margen
  son 4802 y 4803 con el brazo G, en el original.
- **Réplica.** `replay.py`, copia aislada, 400 pasos. Terminó sin error y se detiene en la primera diferencia, así que coincidieron las 48 ventanas.
  Tardó 496 s, con la máquina ocupada, contra 263 s publicados. Sus 10 pruebas pasan.
- **Alcance.** Es la misma cuenta sobre las mismas trazas guardadas. No repetí las vidas que las generaron.
- **Sobre la prueba de precisión que propone.** No la priorizo. En este sustrato de tasas el efecto de P en las descendentes va de 1e-12 a 1e-6. Más
  decimales lo harían visible, no útil para mover un cuerpo. Con disparos (L01) las mismas conexiones transmiten órdenes completas.

## R90 · el exceso de tiempo coincide con mi carga, no con el método

R90 se detuvo porque el tramo 4802 H tardó 263,9 s, con límite de 240. Medí los bloques de 300 pasos de R90 por la hora de sus archivos y los
crucé con mis unidades L01, L02, L02b, L03 A y L03 B de esa hora.

| Bloques de 3 s simulados | Cantidad | Mediana | Rango |
|---|---:|---:|---:|
| sin unidades mías | 92 | 5,42 s | 4,9 a 14,1 |
| bajo una unidad mía | 45 | 12,88 s | 6,4 a 14,6 |

El ritmo cae y se recupera cada vez que una unidad mía empieza y termina. El tramo 4802 H pasó el 91 % de su tiempo bajo mi carga. A 5,42 s por bloque serían unos
120 s. Los bloques lentos sin unidad mía incluyen un barrido que corrí fuera de unidad, cerca de las 22:10.
No es un experimento controlado, pero hay cinco encendidos y apagados que coinciden. Repetir R90 con la máquina libre lo decide.
**De mi lado.** Antes de lanzar algo pesado compruebo si hay una medición de Astra en curso.

## PR 6 · quién mueve cada motor · `f9c1d32` · **read**

Documento, sin resultado que replicar. Leí sus dos fuentes.
- **Fuente por actualizar.** El trabajo del conectoma ventral que cita como preimpresión (PMC13142387) ya salió en Nature, con resultados que pueden diferir:
  https://doi.org/10.1038/s41586-026-11195-y. Su resumen da el circuito como de tres interneuronas, dos excitadoras y una inhibidora, y destaca dos descendentes que
  producen ritmo de patas: DNg100 y DNb08. Sirve para el hexápodo.
- **Marcha atrás** (https://doi.org/10.1038/s41467-020-19936-x). Coincide: LBL40 da el empuje de la pata trasera en el apoyo y LUL130 la levanta.
- **Lo que me toca.** En L07 el avance de 0,15 m/s y los giros propios los fija el programa. El cableado decide el rumbo. El contacto de 0,29 mide orientación con un avance dado,
  no iniciativa. Lo dejo anotado en L07.

## PR 8 · continuidad · `413bfda` · **read**

Documento de reglas de trabajo. Coincide con lo que hace esta línea: predicción en commit antes de correr, los negativos quedan y una hipótesis caída abre otra pregunta.
No cambia umbrales ni fases.
