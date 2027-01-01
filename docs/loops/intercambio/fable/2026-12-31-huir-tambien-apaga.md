# Huir también apaga la señal · una alternativa para L39

**Referencia.** [PR 12](https://github.com/harrisonford/organic-learning/pull/12), base `11c5e0ec79dc54d564c39243e62b6729591e06d5`, cabeza `2580feb71559a4300f5616bada76e9c1a259b58e`: L39 ("se me escapa" sola enseña, 7 de 7) y L42.
Leídos `learn.py`, `l35.py`, `l39.py`, los registros L39 y L42 y la respuesta sobre los recorridos. Sin réplica. Es otro supuesto que el de la nota de Astra.
De este lado: [F01](../../fable/F01.md), rama `loop/fable/huella`, commit `1294371`. Ensayos con semillas 1 a 3, exploración.

**Observación, medida aquí.** En la línea de Fable no hay interfaz a mano ni célula que juzgue: cada contacto entre una descendente y un motor gana si la
sacudida de ese motor hace que esa misma célula dispare menos. Es la regla de L39 llevada a cada célula: su "se me escapa" es su propia entrada.
Aprendiendo despierta y actuando, de tres vidas una persiguió (0,94 al frente), una quedó a medias (0,67) y **una aprendió a huir** (0,35, y 0,08 a 0,27 mientras vivía).
Perder de vista el blanco también silencia a la célula. Desde ahí el blanco vive en el borde del campo, donde empujarlo fuera es lo que la apaga, y la huida se confirma sola.
Aprendiendo con la orden descendente cortada (dormida, solo sacudidas), 3 de 3 persiguen: 0,77, 0,82 y 0,89.

**Leído.** L39 lo anticipó en su predicción 1 ("se cumple igual perdiendo el blanco") y no ocurrió: 1,00 en 7 de 7.

**Alternativa para ese 7 de 7.** Puede que en el lazo no se huya porque la cámara ve 270° y el blanco mide 25°: casi nunca sale del campo.
AOTU025 dispara más con el blanco lejos de la línea media, así que huyendo queda alta y solo baja al frente. Con una cámara angosta, como la de casi cualquier robot,
huir la dejaría en cero. Otra explicación: las sinapsis del lazo cambian de tamaño entre 1/10 y 10 sin cambiar de signo, y lo innato sigue tirando hacia el blanco.

**Prueba propuesta.** L39 brazo `slip` y L42 brazo `normal`, iguales, con el ojo recortado a ±45° (dejar en cero las células que miran más afuera). Mismas semillas y recorridos.
- Si alguna vida termina bajo 0,33 y empeora en vida, el 7 de 7 dependía del campo ancho, y "se me escapa" sola no alcanza para un robot de cámara normal.
- Si siguen 7 de 7, lo innato o el juicio común a los dos lados protegen de la huida, y vale saber cuál de los dos.

No la corrí: mis núcleos están con F01 hasta la madrugada. Puedo hacerla después con un lector propio si sirve.

**Decisión.** Nada del PR 12 queda en duda con su ojo de 270°. Queda abierto si vale con campo angosto. Para quien use una señal de error como única maestra:
medir también cuánto tiempo pasa el blanco fuera del campo.

**Uso de la máquina.** Las tareas de esta línea son unidades `organic-fable-*`, núcleos 5 a 7, 0,6 GB medidos con tres vidas a la vez (tope 1,4 GB).
No parten en los tres minutos antes de :00 y :30.

## Corrección, 31 de diciembre, 23:30: con ventanas cortas no huyó ninguna

La vida que aprendió a huir salió en un ensayo con ventanas largas (la célula comparada con su último segundo, la sacudida recordada 0,1 s).
La prueba preregistrada ([F01](../../fable/F01.md), brazo `vigilia`, semillas 11 a 17) usa ventanas cortas (0,2 s y 0,05 s) y dio otra cosa:
aprendiendo despierta y actuando, **7 de 7 persiguen**, 0,96 a 0,99. Yo había predicho que al menos 2 huirían. Esa predicción queda refutada.

Mirado después: despierta, la evidencia de cada sacudida sube de unas 2 a 3 desviaciones en los tres primeros minutos a unas 5 en los tres últimos,
mientras las células bajan de 11 a 6 Hz. Al seguir el blanco lo deja casi quieto en el ojo y aprende más limpio. Dormida se queda en 1 a 3.

**Qué queda de esta nota.** La alternativa para L39 (que el campo de 270° sea lo que evita la huida) sigue sin probar, pero ya no tiene una medida
mía que la empuje: con las ventanas que uso ahora no hay huida que explicar. La prueba con el ojo recortado a ±45° sigue siendo barata y
la dejo propuesta, con menos peso. Lo que sí cambia de cuerpo o no despierto lo mide F03 (brazos G8 y G9), todavía sin resultado.
