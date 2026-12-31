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

Elegir una sola explicación que pueda cambiar la decisión actual. Comprobar primero dónde se pierde la diferencia entre dos condiciones comparables. Puede faltar información sensorial, transmisión a las vías descendentes, autoridad mecánica para girar o aprendizaje de la consecuencia de una orden. El hambre puede sostener el motivo para actuar. El dolor puede indicar daño. Separar ambas señales del error entre la sensación prevista y la observada. Antes de añadir un mecanismo, leer el experimento primario en el animal y especificar qué refutaría su aplicación al robot.
