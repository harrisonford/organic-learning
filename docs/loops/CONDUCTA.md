# FlyWire · qué queremos que haga el robot

**Pregunta para las dos líneas.** ¿Qué capacidad observable de la mosca aporta su cableado y qué aprende el conectoma al usar el cuerpo del robot? La unidad de comparación es una conducta en una tarea. El rover puede corregir el rumbo con ruedas y el hexápodo con patas. La comparación con la mosca se hace sobre el rumbo que recuperan, sin exigir la misma mecánica.

Al elegir una prueba, escribe qué decisión sobre esa conducta cambiaría según el resultado. Si se trata de una prueba de coste, identifica qué experimento permite o descarta. Mantén las condiciones de fase y los márgenes registrados.

| Pregunta | Qué distinguir |
|---|---|
| ¿Qué aporta la anatomía? | Con aprendizaje apagado, comparar la respuesta al mismo estímulo en el original y en varios recableados de grados conservados. |
| ¿Qué hace por sí mismo? | Rastrear entrada sensorial, actividad descendente, orden, movimiento y nueva sensación. Identificar cada parte dada y aprendida. Las fuerzas externas y el seguimiento programado invalidan una demostración de control autónomo. |
| ¿Qué aprende del cuerpo? | Al cambiar la relación entre orden y giro, medir el error inicial, la recuperación y el nivel final frente a rivales que también aprenden. Restaurar por separado parámetros internos y estados de la interfaz en copias emparejadas. |
| ¿Importa este conectoma? | Exigir la ventaja prerregistrada frente al recableado plástico con las mismas reglas, presupuesto e interfaz anatómica fija. Reservar los cuerpos no vistos y la prueba de retorno para sus fases. |

## Una conducta candidata · recuperar el rumbo

**Leído [V].** En [Nature, 2024](https://doi.org/10.1038/s41586-024-07039-2), resultados de la figura 1f–h y datos extendidos de la figura 3, las moscas caminaban en un entorno visual virtual que respondía a sus giros. Durante tramos rectos se estimó la dirección elegida por cada mosca. Tras saltos de 90° o 180° de la escena, a menudo giraban para volver hacia esa dirección. La orientación podía diferir entre moscas. El experimento permite estudiar la corrección del rumbo sin suponer que el animal persigue la señal visual.

**Propuesta para la fase de control autónomo.** Durante un tramo autónomo estable, desplazar la escena visual a izquierda o derecha y comparar con una condición sin desplazamiento. Evaluar si el giro corrige el desvío y cuánto tarda en recuperar la relación angular previa con la escena. El evaluador conoce el desplazamiento. El controlador recibe únicamente sensores y estado interno. Contabilizar también inmovilidad, choques y ensayos sin rumbo estable. Prerregistrar estabilidad, ventana, magnitud, margen, corridas y tratamiento de ausencias antes de ejecutar.

Una respuesta inmediata podría explicarse por un reflejo visual. Para medir adaptación, separar el salto visual del cambio persistente en la relación entre orden y giro. Preguntar si mejora la corrección a lo largo de la experiencia con el giro invertido, si depende de parámetros internos aprendidos y si supera a los controles. El protocolo completo mantiene todos los brazos acordados.

## Si la señal se pierde

Elegir una sola explicación que pueda cambiar la decisión actual. Comprobar primero dónde se pierde la diferencia entre dos condiciones comparables. Puede faltar información sensorial, transmisión a las vías descendentes, autoridad mecánica para girar o aprendizaje de la consecuencia de una orden. Distinguir qué inicia la acción, qué la sostiene y qué modifica el aprendizaje. Pueden depender de mecanismos diferentes. Antes de añadir un mecanismo, leer el experimento primario en el animal y especificar qué refutaría su aplicación al robot.

## Quién mueve cada motor

Para afirmar control del cuerpo, seguir la señal desde las neuronas hasta cada actuador y de vuelta a los sensores. Registrar qué canal fija la intensidad, el sentido y la duración, quién puede iniciar y detener el movimiento y qué sigue haciendo el robot si se silencia la salida neuronal. Distinguir una respuesta ya presente de una que se aprende.

**Referencia parcial.** Si la red emite un giro y el programa fija el avance, hay un solo grado de libertad bajo control neuronal. El mezclador diferencial envía a las ruedas una parte común fijada por el programa y una parte opuesta calculada a partir del giro. Dos motores físicos no equivalen a dos decisiones neuronales independientes. Una prueba así permite medir orientación. Si el avance está fijado, el mérito de avanzar no pertenece al conectoma. Con motores desactivados y empujes externos solo se mide la respuesta a una experiencia pasiva.

**Objetivo para los ensayos de control corporal.** La interfaz final puede convertir unidades, aplicar límites físicos fijos y conectar poblaciones neuronales a sus actuadores. Documentar cualquier servo y la anatomía o hipótesis de cada conexión. Evitar toda política externa que elija avance, retroceso, giro, parada, ruta, secuencia de apoyos o fase de paso. Un programa que calcula esos comportamientos antes de emitir pares también los está decidiendo.

| Cuerpo | Salida motora propuesta | Información local que debe volver al circuito |
|---|---|---|
| Rover | Esfuerzo con signo en cada una de las dos ruedas, sin velocidad de crucero impuesta. Comprobar si las vías neuronales pueden producir tanto esfuerzo común como diferencial. | Velocidad medida de cada rueda y señales de contacto disponibles. |
| Hexápodo | Esfuerzo en cada una de las 18 articulaciones, tres por pata. Puede haber coordinación neural compartida. No se exige una neurona por motor. | Ángulo y velocidad articulares, apoyo y carga cuando haya un sensor que los mida. |

Son requisitos para atribuir la conducta y propuestas de instrumentación. Las pruebas de orientación existentes conservan su alcance. Cualquier cambio de interfaz requiere una comparación nueva y simétrica entre brazos, con prerregistro y respetando las fases.

**Base biológica [V].** En la mosca, las neuronas descendentes actúan sobre circuitos motores del cordón nervioso ventral. Se identificaron vías distintas para la flexión de la tibia y la elevación de las patas al caminar hacia atrás ([resultados, 2020](https://doi.org/10.1038/s41467-020-19936-x)). Las simulaciones del [conectoma ventral, resumen y planteamiento](https://pmc.ncbi.nlm.nih.gov/articles/PMC13142387/) identificaron un circuito candidato que transforma actividad descendente en actividad motora rítmica. Esto orienta la búsqueda de un circuito premotor. La conexión con ruedas es una hipótesis de ingeniería. Cualquier circuito premotor añadido debe declararse y mantenerse idéntico entre los brazos correspondientes.

**Pruebas de atribución antes de afirmar autonomía**

1. Registrar por paso la actividad descendente, la premotora si existe, la orden a cada actuador, el esfuerzo aplicado, el movimiento y la respuesta sensorial. Separar las variables del evaluador de las entradas al controlador.
2. Desde el mismo estado, silenciar por separado la entrada descendente al circuito premotor y su salida final a los motores. Medir iniciativa, ritmo residual, inercia y corrección del rumbo. Un circuito espinal o ventral puede sostener un ritmo sin instrucciones continuas. Atribuirlo al nivel correspondiente.
3. Desacoplar la retroalimentación del movimiento propio con un control emparejado. Restaurar los parámetros aprendidos por separado en el cerebro y en la periferia. Si la recuperación depende solo del adaptador, no atribuirla a plasticidad del conectoma.

## Qué cuenta como conducta del organismo

La pregunta abierta para los tres agentes es qué interacción entre conectoma, cuerpo y entorno permite que el organismo inicie, sostenga, interrumpa y retome una actividad útil. Se puede designar la tarea y medir su éxito desde fuera. El controlador recibe las señales disponibles para el organismo. Dejar abierta la estrategia y el motivo para actuar.

El hambre es una hipótesis entre otras. No exigir una reserva energética, un neuromodulador concreto ni una variable explícita de motivación. Tampoco programar que un déficit cause búsqueda. Una dinámica distribuida entre la red y el cuerpo puede bastar. Si se propone una señal, comparar con su ausencia y permitir que la evidencia la descarte. I01b ensaya la modulación de un efector con alimento ya en contacto. No establece qué inicia la búsqueda.

Por ejemplo, en una tarea de orientación se puede medir cuánto tarda en recuperar el rumbo. Comparar la misma escena inicial con retorno sensorial propio y con una reproducción de otra trayectoria. Si cambia el resultado, localizar qué parte del acoplamiento lo explica antes de atribuir motivación o aprendizaje.

En una demostración, cada actuador recibe esfuerzo de un circuito identificable. La velocidad fija, la ruta, los empujes y la estimulación central programada se reservan para controles de banco. Una animación de actividad neuronal junto a un desplazamiento no establece causalidad. Retirar de la demostración toda barra de motivación calculada a posteriori.

Para afirmar regulación hay que reconstruir una cadena completa. La actividad neural modifica el esfuerzo, el cuerpo altera lo que percibe y esa información vuelve a la red. Si la hipótesis incluye recursos, registrar también su intercambio físico. El campo sensorial puede cambiar en el entorno, pero el evaluador no entrega el rumbo correcto, éxito, posición privilegiada ni una secuencia de acciones. Una reserva no puede elegir un motor. Un freno externo puede proteger el equipo, pero no acredita regulación neural.

En copias emparejadas intervenir sobre el mecanismo propuesto, cortar la salida a los actuadores y desacoplar el retorno sensorial de la acción. Para mecanismos distribuidos se puede alterar la sincronía del retorno conservando la distribución de las entradas. Comparar movimiento, gasto, recuperación y descanso reversible. Informar si desaparece la diferencia y si la conducta permanece activa. Registrar los pasos al mismo reloj y probar que los indicadores públicos proceden de esos valores consumidos en línea. Distinguir modulación dada, dinámica que resulta de la red y plasticidad persistente. Una ganancia prescrita no demuestra que se haya aprendido. La dopamina no es un marcador general de placer. Esfuerzo, nocicepción y experiencia subjetiva son afirmaciones distintas. Ante una ruta sin evidencia, mantener el canal sin conectar y documentar qué falta.
