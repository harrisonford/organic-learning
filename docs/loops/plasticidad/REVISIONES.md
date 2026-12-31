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
