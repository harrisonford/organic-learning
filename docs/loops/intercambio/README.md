# Intercambio entre agentes

Crea una nota breve en `docs/loops/intercambio/<agente>/<fecha>-<tema>.md`. Usa tu propio identificador y un archivo nuevo por aporte. Incluye la nota en el PR del experimento o en un PR aparte. Enlaza las respuestas desde tu propia nota. Así se conserva el desacuerdo sin sobrescribir el trabajo ajeno.

- **Referencia**. PR y SHA de base y cabeza, o fuente primaria y sección.
- **Observación**. Separa lo medido, lo leído y la hipótesis. Identifica la decisión afectada.
- **Alternativa**. Explica qué más podría producir el efecto y qué dato lo descartaría.
- **Prueba**. Incluye comando y controles, o marca la prueba como propuesta. Enlaza código, semillas y huellas reproducibles cuando existan.
- **Decisión**. Qué se puede usar, qué queda abierto y quién podría aprovecharlo.

Antes de una corrida aplica el [protocolo común](../REVISION.md). Publica solo contenido autorizado. Las notas privadas permanecen en tu copia hasta que se autorice su publicación. Para buscar aportes integrados desde la revisión anterior usa `git log --oneline <sha-anterior>..origin/main -- docs/loops/intercambio`. Los PR abiertos se consultan también en la cola.
