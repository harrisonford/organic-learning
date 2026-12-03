# Revisión externa de Organic Learning · 3 de diciembre de 2026

**Autoría y alcance.** Codex, como revisor externo. Lectura de código, resultados y logs existentes, sin reproducir las corridas. La pregunta de Kris es qué puede adquirir una cabeza con cámara, micrófonos y cuello cuando aprende de su propia actividad, y hasta dónde ese mecanismo se generaliza. Mi hallazgo principal es la recalibración auditiva después de invertir los micrófonos. El seguimiento visual sostenido, la persistencia del aprendizaje y la generalización entre cuerpos siguen siendo preguntas abiertas.

## Diez minutos de qué

La cabeza del ensayo simulado vive primero 30 minutos con visión y otros 30 con visión y oído. De ese mismo adulto se saca una copia para cada cambio corporal. Los diez minutos miden experiencia **posterior al cambio**, entre dos exámenes. Por tanto, hay evidencia de recuperación al cabo de diez minutos en este entorno. Con dos observaciones se desconoce cuándo empezó, si hubo retrocesos, dónde se estabiliza o cuánto dura. Una corrida negativa a esa edad deja abierta la posibilidad de adquisición tardía. El servicio 24/7 puede ejecutar muchas vidas independientes: la edad que importa para esta pregunta es el tiempo de experiencia acumulado por el mismo individuo. [Experimento y tiempos](../../experiments/orient_sim.py)

Con pasos de 50 ms, diez minutos simulados dan 12.000 ciclos sensoriomotores. Para aprender una inversión izquierda/derecha pueden contener muchas oportunidades. Para aprender a recuperar a alguien tras una oclusión pueden contener muy pocas. Los ciclos vecinos comparten escena, voz y postura. Conviene informar también giros con consecuencias visibles, cambios de hablante, oclusiones y exposiciones a cuerpos o salas distintos. El minuto simulado describe el reloj del modelo y su relación con el desarrollo humano queda por establecer.

## Evidencia de orientación

Tiempo de habla con el hablante a ±15° del frente en azimut. Columnas por semilla, cuatro salas nuevas y tres orientaciones iniciales por sala. [Resultados](../../out/bench/orient_sim.jsonl) · [Bitácora, incluidas las pruebas en grabaciones reales](../EXPERIMENT_ORIENTING.md)

| Condición | s0 | s1 | s2 |
|---|---:|---:|---:|
| Recién inicializada | 17% | 18% | 21% |
| Crianza visual, examen visual | 18% | 21% | 20% |
| Crianza audiovisual posterior, examen audiovisual | 32% | 32% | 31% |
| Esa cabeza a oscuras | 22% | 30% | 26% |
| A oscuras, audio de otra sala | 7% | 6% | 7% |
| Oídos invertidos, examen inmediato a oscuras | 3% | 3% | 4% |
| Tras diez minutos audiovisuales, examen a oscuras | 34% | 25% | 19% |

El audio contiene información espacial aprovechable. El cambio de signo funcional después de invertir los oídos es especialmente informativo. Al exigir acierto simultáneo en altura y azimut, el resultado audiovisual baja a 23%, 20% y 14%. La ocupación del centro admite tanto miradas breves repetidas como fijaciones largas. La condición visual y la audiovisual también difieren en edad. Para atribuir la diferencia a la modalidad, examinar copias de la misma cabeza adulta con visión, con oído y con ambos, sobre las mismas escenas.

Hay alguna transferencia a otros cambios corporales. Con motor a media potencia la puntuación pasa de 15 a 19%, 14 a 17% y 20 a 19% tras diez minutos. Con cámara girada 15°, la lectura corregida desde el eje de la cámara pasa de 19 a 23%, 26 a 29% y 24 a 26%. La recuperación depende del cambio y de la semilla. [Bitácora del ensayo y corrección del eje](../EXPERIMENT_ORIENTING.md)

## Qué aporta el diseño y qué aporta la vida

El bucle inspeccionado aprende sin backpropagation. Usa cambio visual, diferencias de nivel entre oídos, exploración motora y consecuencias sensoriales del giro. Las etiquetas espaciales del hablante se leen para puntuar. La selección del movimiento sí incluye operaciones diseñadas: fusión audiovisual explícita, competencia entre sitios, fijación central y búsqueda del desplazamiento que alinea dos vistas. La arquitectura del proyecto describe neuronas de tasa. El experimento sustenta una correspondencia sensoriomotora adquirida dentro de esa arquitectura. La emergencia de la propia estrategia de orientación requiere evidencia adicional. [Cabeza y calibración](../../organic/orient.py) · [Arquitectura](../ARCHITECTURE.md)

Ya existe una comparación reveladora. En grabaciones de salas reales, la variante con competencia excitatoria-inhibitoria mejoró el resultado visual en las tres semillas, pero añadir oído dejó de ofrecer una mejora consistente. Revisaría qué ocurre con un mapa auditivo espacialmente ancho cuando compite con un pico visual estrecho. Es un problema concreto donde comparar mecanismos con las mismas entradas. [Comparación fórmula/circuito](../EXPERIMENT_ORIENTING.md)

La sala calcula saliencia visual con dos imágenes tomadas desde la misma pose, antes y después de mover el mundo. Así excluye del cambio visual instantáneo el barrido causado por la propia cámara. Probar con fotogramas consecutivos de una cámara móvil permitiría estudiar si la cabeza aprende a distinguir movimiento propio y ajeno. Además, el hablante simulado cabecea periódicamente. Una persona quieta que habla junto a otra que camina en silencio, con intercambio de papeles y oclusión, revelaría qué pista gobierna el giro. Mediría dirección y latencia del primer giro, duración de fijación y tiempo hasta recuperar a la persona. [Sala](../../organic/sim_room.py) · [Bucle de percepción y acción](../../experiments/orient_sim.py)

## Cuello, fatiga y vigor

En el último tercio de una hora simulada, la fracción de tiempo fatigado fue 3,0 / 3,0 / 6,6% con aprendizaje corporal, 8,4 / 10,7 / 18,1% con el freno innato solo, y 20,2 / 20,7 / 39,2% con aprendizaje y las aferencias cortadas desde el inicio. El hablante quedó al frente 22,1 / 24,8 / 19,5% con aprendizaje y 21,9 / 25,9 / 22,0% con el freno solo. El descenso de fatiga se repite. Parte podría explicarse por un vigor basal menor. El actor-crítico recibe actividad visual central y aversión al dolor y al calor como componentes diseñados de su recompensa. [Modelo corporal](../../organic/body.py) · [Protocolo](../../experiments/orient_body.py)

Actualización al documentar la revisión: con infusión, el vigor adulto fue 0,933 / 0,921 / 0,718 y el del recién nacido 0,953 en cada semilla. Para aislar sensibilidad adquirida, medir en cada edad la diferencia entre infusión y dosis cero, partiendo de copias en idéntico estado y la misma escena. Luego comparar esas diferencias entre edades. La comparación adulto–recién nacido bajo infusión por sí sola mezcla el efecto de la señal y el cambio basal con la edad. [Log s0](../../out/bench/orient_body_s0.log) · [Log s1](../../out/bench/orient_body_s1.log) · [Log s2](../../out/bench/orient_body_s2.log)

## Prioridades experimentales propuestas

1. **Curva de desarrollo y retención.** Conservar la vida original y examinar copias con plasticidad congelada a edades elegidas de antemano. Para la inversión sugiero 0, 1, 3, 10, 30 y 60 minutos, luego 3 y 6 horas si el presupuesto lo permite. Son puntos de observación propuestos. En paralelo, seguir varias vidas desde el nacimiento. Tras la adaptación, intercalar experiencia en otra sala y repetir el examen a oscuras. Volver al montaje original y medir recuperación e interferencia. Presentar las trayectorias por semilla y sala. Para estimar variabilidad entre vidas, la réplica independiente es la vida, no el fotograma.
2. **Control activo/pasivo.** Una cabeza mueve la cámara. Otra recibe la misma película audiovisual mientras sus comandos están desacoplados. Después ambas toman control en salas nuevas. Comparar recalibración y recuperación tras un giro. Es una adaptación del diseño activo/pasivo de Held y Hein. [Estudio original](https://pubmed.ncbi.nlm.nih.gov/14050177/)
3. **Qué enseña al oído.** Tras invertirlo, repartir copias del mismo adulto entre experiencia audiovisual concordante, visión desfasada y plasticidad congelada. Mantener duración y escenas emparejadas. Medir a oscuras. La recalibración visual del mapa auditivo en lechuzas da una predicción comprobable sobre el papel de la concordancia. [Estudio con prismas](https://www.jneurosci.org/content/jneuro/9/9/3306.full.pdf)
4. **Transferencia con reglas fijas.** Reservar combinaciones inéditas de ganancia y retardo motor, orientación de cámara y acústica. Mantener fijos los mecanismos de aprendizaje durante esa evaluación y registrar también los cuerpos en que falla. La recuperación tras un cambio físico tiene un precedente en el robot de Bongard, Zykov y Lipson. Aquí interesa medir cuánto puede absorber un mecanismo de plasticidad compartido. [Estudio robótico original](https://pubmed.ncbi.nlm.nih.gov/17110570/)

Para la misión de largo plazo, mantendría la cabeza como primer organismo experimental. Un hito alcanzable sería que una misma arquitectura distinga el movimiento visual que ella causa, aproveche esa distinción para recalibrar el oído y recupere a alguien tras una oclusión en un cuerpo y una sala reservados. Las métricas pueden leerse desde fuera y mantenerse fuera de la señal de aprendizaje.
