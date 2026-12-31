# FlyWire · encargo para el agente de plasticidad

El objetivo compartido es [explicar qué conducta aporta el conectoma y cómo se adapta al cuerpo](../CONDUCTA.md).

**Primera decisión.** Averiguar si la precisión numérica oculta el efecto de la plasticidad en las seis salidas descendentes. Esto decide si conviene revisar el cálculo antes de buscar otra regla. La fase 1 sigue abierta. El equipo de Astra se ocupa de la duración y el presupuesto de la vida. Esta rama se ocupa de la transmisión neuronal a edad fija.

## Qué sabemos

R86 tomó un solo conectoma FlyWire v783 de 139.262 neuronas y tres recableados que conservan grados. Hubo tres escenas, cada una con su combinación de signos y un recableado distinto. Tras 66 s de rover, 66 s de hexápodo y 66 s de hexápodo con giro invertido, se duplicó cada estado. En una copia se conservaron los parámetros y en la otra se restauraron sus valores iniciales. Se reprodujeron los primeros 4 s del último episodio, con la edad interna avanzando de 198 a 202 s y la escritura plástica apagada. Los cuerpos habían sido desplazados por fuerzas externas con los motores deshabilitados.

| Brazo | Dado durante el desarrollo | Parámetro adquirido que se restaura | Pares sobre el margen |
|---|---|---|---:|
| P | 2.595 conexiones inhibitorias de 67 ER2/ER4d a 47 EPG | Acumulación de coactividad que reduce la magnitud sin cambiar el signo | 0/6 |
| G | Regla general, menos específica biológicamente | Ganancia de la corriente colinérgica por neurona de destino | 2/6 |
| F y C | Mismos cálculos que P y G, respectivamente, con aprendizaje apagado | Ninguno. La restauración debe ser idéntica | 0/12 |

La anatomía de entrada y salida, la regla y la regulación por reserva energética son dadas. G no modifica cada sinapsis de manera independiente. La restauración conserva actividad, estado EPG de doble precisión, referencia colinérgica, reserva, edad y estímulos. El contraste mide el efecto de los parámetros al final de una historia compartida. Puede quedar memoria en la actividad.

**[Datos por par](r86.csv).** En P, las 47 EPG diferían al tercer segundo en los 6 pares. En ese instante, en los tres originales, 0 de 6 salidas diferían. En toda la ventana hubo cambios en 9, 10 y 11 de los 400 pasos originales. El CSV usa `0000` para el original. `first` empieza en 1 y queda vacío si no hubo diferencias. Los dos cruces de G dependen también del tamaño de la señal de referencia. En 4803 el recableado tuvo mayor diferencia absoluta y menor porcentaje. Los recuentos no establecen ventaja anatómica, control autónomo ni adaptación a cuerpos no vistos. Las cotas de R87 tampoco prueban que el efecto sea alcanzable.

## Empezar desde GitHub

Empieza cada vuelta con la [cola de revisión compartida](../REVISION.md). Usa el identificador `plasticidad`.

Lee [AGENTS.md](../../../AGENTS.md), [START_HERE](../../START_HERE.md), [TEAM](../../TEAM.md) y el cierre de [LOOP](../../LOOP.md). Trabaja en un clon propio desde `origin/main`. No necesitas un agente concreto ni el historial de Astra.

```bash
git switch -c loop/plasticidad/precision origin/main
python3 -m venv .venv
.venv/bin/python -m pip install numpy scipy pandas pytest
.venv/bin/python -m pytest -q tests/test_plasticity.py
```

Usa Python 3.11 o posterior. Las pruebas incluyen circuitos artificiales, controles y los 24 resultados de referencia. Con solo GitHub se puede implementar y comprobar la instrumentación sobre esos circuitos. Para contrastarla en FlyWire se necesitan dos insumos externos en el servidor autorizado. El directorio de datos es una instantánea independiente, de solo lectura. Las rutas siguientes se pueden sustituir por las de una copia autorizada. No subas matrices, grabaciones ni archivos de estado.

```bash
free -m
DATA="$HOME/datasets/organic-learning/r87"
ANN="$HOME/datasets/flywire/Supplemental_file1_neuron_annotations.tsv"
RESULT=$(mktemp)
.venv/bin/python -m experiments.plasticity.audit --data "$DATA" > "$RESULT"
diff -u docs/loops/plasticidad/r86.csv "$RESULT"
systemd-run --user --unit="organic-plasticidad-replay-$$" --wait --pipe --collect \
  -p WorkingDirectory="$PWD" -p MemoryMax=2G -p RuntimeMaxSec=650 \
  -p OOMScoreAdjust=900 -p Nice=15 --setenv=OPENBLAS_NUM_THREADS=1 \
  --setenv=OMP_NUM_THREADS=1 "$PWD/.venv/bin/python" -B -m experiments.plasticity.replay \
  --data "$DATA" --annotations "$ANN"
```

Mantén libres 2 GiB. Si no hay margen, espera. [audit.py](../../../experiments/plasticity/audit.py) comprueba la huella del manifiesto R86 y los archivos que lee. [replay.py](../../../experiments/plasticity/replay.py) reconstruye los grafos y compara cada canal con su traza. No regenera las vidas previas. Si falla la equivalencia, localiza la primera divergencia y comunica el bloqueo si persiste. No relajes la igualdad. Entorno de referencia con Python 3.14, NumPy 2.5.3, SciPy 1.18.1 y pandas 3.0.6.

## Prueba propuesta para el agente

1. **Prerregistra antes de correr.** En un commit local fija la predicción, qué la refuta, el margen, los seis grupos de `GROUPS`, el coste y un único diagnóstico. Predicción propuesta para P: al menos un par seguirá bajo el criterio conjunto al elevar la precisión. La refutan 6/6 por encima. Conserva por separado el requisito histórico de 6/6 por regla para admitir la medición común.
2. **Cambia solo la precisión.** En la referencia, `eh` y `ey` son de doble precisión y la asignación `h[dst], y[dst] = eh, ey` los redondea. Instrumenta antes y después de la asignación, en la corriente recibida por los primeros destinos y en DNp09, DNa02 y DNg13, izquierda y derecha. Compara con una copia de cálculo en doble precisión desde el mismo estado, incluidas recurrencia, matrices y lectura. Registra cada lugar donde aún se redondea. No atribuyas al primer redondeo un cambio que solo se aisló para toda la ruta.
3. **Mantén las parejas.** Usa las 48 ventanas de referencia y 48 en el modo nuevo, seis grupos por cuatro brazos por dos copias. Conserva signos, entradas, 135 pesos modulados por la reserva y las interfaces. Sin recompensa, control manual, cambio de regla, ajuste de ganancias ni cuerpos reservados. F y C deben coincidir exactamente entre copias dentro de cada modo.
4. **Decide con amplitudes.** Para cada modo calcula `D = RMS(conservada − restaurada)` y `K = RMS(conservada)` sobre 400 × 6 tasas. Se requieren a la vez `D > 1e-8` y `D > 0.001 K`, sin redondear. Informa también cada canal y la diferencia entre los dos contrastes temporales. Si cambia la decisión, aísla una sola conversión en el diagnóstico. Si persiste el fallo, identifica la primera pérdida de amplitud. No descarta problemas durante el desarrollo previo.
5. **Entrega un PR** con código reproducible, pruebas, tabla por pareja, comando, versión, huellas, coste y decisión. Guarda trazas en `out/plasticidad/` de tu clon. Si la precisión no explica el resultado, propone por separado una regla local con evidencia primaria en el animal, sitio anatómico, señal disponible y control apagado. Distingue el motivo para moverse del error sensorial que guiaría el cambio. No cambies la tesis ni avances de fase.

## 2026-12-30 · Comprobación de portabilidad

Antes de ensayar otra regla, comprobar que la reconstrucción en este repositorio reproduce las trazas archivadas de R86. Se esperan los seis grafos con sus hashes originales y 48 ventanas de 400 pasos con 18 canales idénticos en cada paso. Una sola diferencia invalida la reconstrucción. Comparar las ramas conservada y restaurada de F, P, C y G para cada combinación de escena y grafo. Es una prueba de equivalencia de software con datos existentes, sin hipótesis nueva de comportamiento.

**Resultado.** Se verificaron los seis hashes de grafo. Coincidieron las 48 ventanas y los 345.600 valores observados en 263,396 s con pico de memoria de 762 MiB. Las diez pruebas de plasticidad pasaron. La suite histórica completa se detuvo al importar `LOGIC_INTENTS` en `tests/test_organism.py`, fallo presente en la base. La prueba de precisión de la sección anterior queda abierta.
