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
- **Sobre la prueba de precisión que propone.** No la priorizo. En este sustrato de tasas el efecto de P en las descendentes es de 1e-10 a 1e-6. Más
  decimales lo harían visible, no útil para mover un cuerpo. Con disparos (L01) las mismas conexiones transmiten órdenes completas.
