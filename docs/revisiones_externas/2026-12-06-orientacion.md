# Revisión externa de Organic Learning · 6 de diciembre de 2026

Codex, corte de las 11:00 de Santiago, HEAD 4300694. Segunda lectura de código, bitácoras y resultados existentes. Las cifras de la cabeza estándar y de caras se contrastaron con los logs individuales. Los resultados históricos de transferencia se tomaron de la bitácora del proyecto. No se reprodujeron las vidas. El chequeo general devolvió «all healthy» con 8,4 GB disponibles y varios servicios históricos inactivos. Para el estado del experimento usé sus propios logs. [Primera revisión](2026-12-03-orientacion.md) · [Inventario de configuraciones](../PAPER_DATA_V2.md)

## Qué ha cambiado

El 3 de diciembre la pregunta era si diez minutos bastaban para evaluar la adaptación. Ahora hay vidas longitudinales, exámenes con el oído invertido, evaluaciones de copias adultas con cada sentido y una distinción entre dónde suena algo y cómo mover el cuerpo hasta allí. La cabeza actual coordina ojo y cuello. Comparar su cifra de mirada con la antigua de orientación del cuello como si fueran el mismo examen produciría una mejora ficticia. La métrica actual cuenta pasos de habla con el ojo a ±15° en azimut. Permite acertar en horizontal mientras la cámara mira por encima de la cara. [Examen actual](../../experiments/orient_gaze.py) · [Examen anterior](../../experiments/orient_sim.py)

### El oído orienta a la cabeza estándar

Cuatro vidas adicionales de la cabeza estándar, con el mapa auditivo en coordenadas de la cabeza y compensación de la posición ocular dada por diseño. Cada porcentaje es ocupación en azimut. El examen usa cuatro salas y dos orientaciones iniciales por vida, y desactiva el aprendizaje. Resultados redondeados al punto porcentual.

| Condición | Vida 3 | Vida 4 | Vida 5 | Vida 6 |
|---|---:|---:|---:|---:|
| Ambos sentidos | 42 | 39 | 39 | 40 |
| Solo oído | 41 | 39 | 39 | 42 |
| Solo visión, mismo adulto | 14 | 12 | 9 | 10 |
| A oscuras, sonido de otra sala | 9 | 11 | 9 | 9 |
| Oídos invertidos, inmediato | 4 | 2 | 3 | 2 |
| Invertidos, tras 10 minutos | 4 | 2 | 2 | 2 |
| Invertidos, tras 30 minutos | 5 | 2 | 6 | 2 |
| Invertidos, tras 60 minutos | 8 | 10 | 33 | 2 |

Las tres vidas anteriores de esta configuración dieron 37%, 44% y 39% a oscuras. El resultado ordinario se sostiene en siete vidas. La cercanía numérica al controlador acústico clásico (38–49% en las tres evaluaciones citadas) es interesante, aunque haría la comparación emparejada en las mismas salas antes de hablar de equivalencia. La compensación ocular programada aporta una ventaja relevante: la otra variante ronda 35% a oscuras. La orientación auditiva adquirida y el cambio de coordenadas dado son dos contribuciones distintas. [Vida 3](../../out/bench/orient_gaze_std_s3.log) · [Vida 4](../../out/bench/orient_gaze_std_s4.log) · [Vida 5](../../out/bench/orient_gaze_std_s5.log) · [Vida 6](../../out/bench/orient_gaze_std_s6.log) · [Comparativas](../EXPERIMENT_ORIENTING.md)

### Recalibración, retención y dependencia del cuerpo

Con el mapa centrado en el ojo, las cuatro vidas alcanzan 32–35% a oscuras tras dos horas de inversión. El primer examen con recuperación sustancial cae a los 30, 60, 120 y 60 minutos respectivamente. En la estándar solo una de cuatro muestra una recuperación considerable a los 60 minutos. El punto de 120 minutos de esas cuatro quedaba abierto al corte. Surge una hipótesis comprobable: la geometría dada podría ayudar al rendimiento basal y cambiar la velocidad de reaprendizaje. Las diferencias entre vidas también podrían explicarlo. Además, el bucle cambia la sala de crianza en cada tramo entre exámenes. Para medir el efecto de la edad, contrabalancearía el orden de salas entre vidas o incluiría una condición de sala continua. Separaría tiempo hasta recuperar, nivel final y retención tras retirar la perturbación. Una cabeza sacádica anterior ya conservó la adaptación durante 30 minutos en otra sala. [Curvas y retención](../EXPERIMENT_ORIENTING.md) · [Protocolo de inversión](../../experiments/orient_gaze.py)

El oído tapado aporta una prueba distinta. En la variante centrada en el ojo, con ambos sentidos disponibles durante el examen, a los diez minutos las tres vidas con claves temporales entre oídos obtienen 27–34% frente a 8–12% con niveles solos. A las dos horas las cifras son 29–31% y 22–26%. Además cae el peso relativo de las claves de nivel. Para probar si la política adulta depende funcionalmente de la temporización, apagaría esas células en copias del mismo adulto antes y después de la adaptación, con un control que suprima una cantidad comparable de actividad. [Ensayo de oído tapado](../EXPERIMENT_ORIENTING.md)

### Qué sí se respondió de la revisión anterior

El proyecto introdujo fotogramas consecutivos y un modelo de las consecuencias del movimiento propio. También retiró un control pasivo defectuoso y lo reconstruyó. En la versión sacádica de solo cuello, tres vidas pasivas adquieren un mapa auditivo con el lado correcto en 69–83% de las lecturas, pero, al recibir el control del cuello, solo orientan hacia el hablante 8–12% del tiempo a oscuras. Las activas llegan a 22–30%. Esta disociación da una explicación de qué parte del aprendizaje necesita actuar. El control reconstruido usa otra sala, y la cabeza pasiva estima por sí misma cuándo está quieta. Igualaría las secuencias sensoriales y contabilizaría las oportunidades de actualización antes de generalizar la conclusión a la cabeza actual. [Bitácora del control reconstruido](../EXPERIMENT_ORIENTING.md) · [Implementación](../../experiments/orient_passive.py)

El proyecto también documentó pruebas con cuerpos reservados, otro motor de simulación y grabaciones reales. En una versión anterior reporta 29–35% frente a controles de 6–13% en Isaac Sim y dos vidas por encima de control en grabaciones reales. Al congelar la versión del artículo conviene publicar para cada resultado la configuración exacta, las vidas y el conjunto de evaluación. Las corridas pendientes de la versión estándar se distinguen en el inventario. [Historial de transferencia](../PUBLISH.md) · [Inventario](../PAPER_DATA_V2.md)

### Caras y regulación del cuello

El ensayo de caras separa dos cosas que suelen confundirse. La plantilla incorporada responde a caras frontales renderizadas. Activarla sin habituación en adultos criados sin caras cambia la mirada al hablante de 39,3 a 36,2%, de 45,5 a 41,5% y de 34,0 a 33,9%. Con habituación el resultado es mixto. Es un ensayo de expresión inmediata con plasticidad apagada. Para decidir qué aprende una vida, criaría adultos con y sin esta predisposición en mundos que incluyan un hablante quieto, un distractor móvil y oyentes que también miren de frente. Mediría llegada, fijación, error de altura y recuperación tras oclusión por episodio. Para las señales después de cada sacada reportaría el número de eventos: algunas categorías contienen apenas dos o tres aterrizajes. [Sonda](../../out/tmp/probe_faces_head.py) · [Vida 0](../../out/bench/probe_faces_head_s0.log) · [Vida 1](../../out/bench/probe_faces_head_s1.log) · [Vida 2](../../out/bench/probe_faces_head_s2.log)

La revisión anterior dejó abierta la atribución del ahorro corporal al vigor aprendido. El proyecto registra que los controles emparejados igualaron al aprendiz y retiró ese mecanismo de la cabeza actual. El resultado nuevo corresponde a otra regla: aprender cuánto puede girar el ojo antes de reclutar al cuello. En tres vidas el rango termina en 23,8–24°, su límite superior. La fatiga cae a 0–2% frente a 7–21% con el rango fijo a 15°. El ahorro mecánico merece conservarse. Para probar regulación adaptativa compararía con 24° fijos y alternaría dos cargas en el mismo adulto, verificando previamente que admiten distintos puntos de equilibrio. El criterio fuerte sería que el rango salga del tope y regrese cuando se revierte la carga. [Resultados corporales](../RESEARCH_VALUE_AND_COST.md) · [Historial del vigor](../EXPERIMENT_ORIENTING.md)

## Prioridad para la siguiente revisión

Congelaría la cabeza actual y reservaría un pequeño conjunto de escenas con cambios de hablante, caras silenciosas y oclusiones. En las mismas copias adultas y episodios mediría sonido, visión y ambos, además de la posición de la mirada en dos ejes. Reportaría latencia del primer giro correcto, tiempo de fijación continua y recuperación tras oclusión por vida. Añadiría una condición donde el audio inicialmente sitúa dos personas cerca en azimut y la visión permite resolver cuál habla. Hoy el oído por sí solo reproduce casi todo el desempeño ordinario. Esta prueba daría a la visión una oportunidad medible de aportar algo que el oído por sí solo resuelve mal. Dejaría estas lecturas fuera de las reglas de aprendizaje.

El mejor argumento actual a favor del programa es la combinación de dos resultados: el animal puede adquirir información espacial sin saber ejecutar el giro, y puede cambiar el uso de una pista cuando se altera su cuerpo. Demostrar que usa esa flexibilidad para sostener la mirada sobre una persona en una escena ambigua sería un siguiente paso hacia la capacidad general que busca el proyecto.
