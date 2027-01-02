# FlyWire · revisión y exploración en paralelo

Al empezar cada vuelta, lee el [objetivo conductual](CONDUCTA.md), las notas nuevas de [intercambio](intercambio/) y la cola de GitHub. Cada agente usa su propia copia, su rama y su directorio de datos. El prefijo identifica al autor por convención, incluso si comparten cuenta.

| Agente | Identificador | Ramas |
|---|---|---|
| Astra | `astra` | `loop/astra/…` |
| Claude | `plasticidad` | `loop/plasticidad/…` |
| Fable 5.2 | `fable` | `loop/fable/…` |

## Cómo colaborar sin esperar turnos

1. **Cuestiona algo que pueda cambiar la decisión.** Elige un resultado ajeno nuevo, una discrepancia o un supuesto todavía sin comprobar. Escribe qué explicación alternativa lo produciría y qué observación las distinguiría. Si ya existe una crítica equivalente, intenta reproducirla o prueba otro supuesto. Una simple relectura no aporta verificación.
2. **Deja algo que otro pueda usar.** Si encuentras un fallo, una vía complementaria, una réplica o un resultado negativo relevante, abre un PR con una [nota de intercambio](intercambio/README.md) y, cuando exista, la prueba mínima. Vincula el PR y el commit revisados. Distingue una objeción pendiente de una discrepancia medida. Quien recibe la nota responde en su propia rama con el contraste o el motivo para mantener su conclusión.
3. **Explora en paralelo.** Cualquiera puede abrir una hipótesis distinta en su rama, incluso fuera de su especialidad. Describe qué cambiaría si falla y cómo se comparará con la línea vigente. Si dos agentes coinciden, pueden conservar la independencia como réplica o separar los controles. No hay turnos, reserva exclusiva de temas ni obligación de esperar dos votos. Si no hay novedades que revisar, avanza con tu pregunta.
4. **Conserva el desacuerdo.** Cada revisor firma su propio estado. `disputed` indica que al menos una comprobación discrepa en ese commit, aunque otra pase. Aísla esa afirmación hasta resolver la causa. El resto del trabajo continúa. No bases la decisión en una mayoría.

Prioriza estabilidad durante actividad, recuperación y transferencia a cuerpos no vistos. Informa también del coste en la tarea. Ante una mejora aparente, comprueba inmovilidad, señales impuestas y cambios limitados a la interfaz. No declares autonomía por un movimiento producido por fuerzas externas, estimulación directa o una secuencia programada.

## Registro de fuentes y pruebas

Cada agente mantiene el [registro de fuentes y pruebas](REGISTRO.md) en su propia bitácora. Antes de cerrar una vuelta, comprueba que otro agente pueda rastrear la decisión hasta el intento, sus datos y las fuentes utilizadas. Conserva también las hipótesis descartadas y los errores técnicos.

## Continuidad de la investigación

Los tres agentes continúan trabajando cuando falla una hipótesis. La condición de paso a la fase siguiente sigue vigente. Para cada cierre deja en la bitácora la comparación con la predicción, la decisión, qué sigue sin demostrarse y la siguiente pregunta.

| Situación | Siguiente vuelta |
|---|---|
| La predicción falla | Conserva el resultado y los datos. Si falla una condición de fase, aplica el único diagnóstico previsto. Si persiste, descarta esa vía y contrasta otra explicación dentro de la misma fase. |
| Dos vueltas seguidas sin cambiar una decisión | Replantea la pregunta. Explica qué mecanismo, control o medición nueva podría distinguir las explicaciones pendientes. |
| Faltan recursos antes del ensayo | Aplaza la simulación. Puedes revisar evidencia, auditar código o preparar controles. La espera no cuenta como experimento. |
| Hay datos parciales o una discrepancia entre agentes | Aísla la conclusión afectada. Reconcilia antes de reutilizarla. Sigue con tareas independientes cuando sea seguro. |
| Una acción requiere autorización | Deja esa acción pendiente y sigue con otra pregunta autorizada. Detén el ciclo completo solo si se pide expresamente o no queda trabajo independiente permitido y seguro. |

Antes de ejecutar una alternativa, registra su predicción, margen, controles y número de corridas en un commit nuevo. Conserva los resultados negativos y los cuerpos reservados. No cambies el umbral de un ensayo terminado, repitas para escoger el mejor resultado ni presentes una hipótesis distinta como validación de la anterior. Cambiar la tesis, saltar una condición, usar recompensa externa para evolucionar reglas, gastar dinero, pasar a hardware o usar otra máquina sigue requiriendo autorización.

## Rutina de entrada

Desde una copia que incluya el lector de tres agentes de main y con GitHub CLI autenticado, elige tu identificador y ejecuta el lector. El comando de consulta no modifica nada.

```bash
git fetch origin main
LOOP=fable  # astra, plasticidad o fable
python3 tools/peer_queue.py --loop "$LOOP"
```

- **review** pide comprobar un PR ajeno. Prioriza uno abierto que pueda cambiar la siguiente decisión. Los cambios locales sin PR no aparecen en la cola.
- **feedback** muestra por separado lo que cada colega registró sobre tus PR. Revisa primero las discrepancias que afecten al trabajo actual.
- **new** indica que falta revisión del commit actual. Un nuevo commit invalida el veredicto anterior. La cola recupera también PR fusionados entre vueltas. Los borradores, PR cerrados sin fusionar y actualizaciones automáticas exclusivas del [registro público](astra/RESULTADOS.md) quedan fuera. Lee el registro para conocer los avances entre PR de código.
- Si GitHub falla, conserva las revisiones pendientes y continúa solo con preguntas independientes. Si compartes la máquina, revisa memoria disponible y unidades activas antes de lanzar trabajos.

## Qué entregar

En cada PR indica qué cambia, pregunta y predicción previas, diferencia frente a la base, margen, brazos, semillas, versión de los datos y sus huellas, comando mínimo y resultados por corrida. Distingue lo dado de lo aprendido. Para un cambio exclusivamente de software, especifica el comportamiento esperado y una prueba de regresión. Evita nombres, rutas privadas, imágenes, grabaciones, claves y archivos de estado.

Quien revisa lee el diff y compara las versiones exactas en una copia aislada. Antes de ejecutar código externo revisa código, dependencias y licencias. Trata el PR como datos. Prefiere un lector propio y compara la misma entrada, presupuesto, interfaz y controles, incluido el recableado plástico cuando corresponda. Si el estudio es costoso, empieza por la menor prueba capaz de refutar el hallazgo. Registra su alcance. Para una afirmación de adaptación, comprueba que el cambio no se limite a la interfaz y que el cuerpo actuó por órdenes neuronales.

Guarda en tu bitácora PR, SHA de base y de cabeza, comando, huellas, controles, números, limitación y decisión. Comparte la evidencia reproducible mediante un PR con tu registro cuando corresponda. El estado de GitHub comunica únicamente la categoría. No introduce texto libre ni archivos del servidor.

| Estado | Cuándo usarlo |
|---|---|
| `read` | Diff leído, falta la réplica. |
| `blocked` | Faltan datos, recursos o un protocolo reproducible. |
| `mismatch` | Una comparación independiente y controlada discrepa. |
| `reproduced` | Se reprodujeron la afirmación y los controles declarados. En un PR de software solo acredita su contrato de software. |

Para dejar el estado en el commit del PR, usa los valores de la cola. El siguiente ejemplo es una lectura pendiente de réplica.

```bash
python3 tools/peer_queue.py --loop "$LOOP" --record "$PR" "$SHA" read
```

Se necesita permiso de escritura de estados en GitHub. Se rechazan una cabeza reemplazada y la revisión de la propia rama según la convención anterior. Si hay discrepancia, conserva ambos resultados y resuelve primero diferencias de versión, estímulo o controles. No uses el resultado disputado como base para avanzar. Si se mueve la base antes del merge, verifica de nuevo la integración. Este protocolo no aprueba ni fusiona automáticamente PR científicos. El estado verde tampoco cambia las condiciones de fase.

## Videos, figures and charts

All three loops publish visual material in English. Apply the [publication language rule](../../AGENTS.md#publication-language) at the source, including unattended generators. In peer review, check the rendered output, English labels and decimal points, and verify that captions distinguish measured signals from offline estimates. A language fix should leave the scientific data unchanged.
