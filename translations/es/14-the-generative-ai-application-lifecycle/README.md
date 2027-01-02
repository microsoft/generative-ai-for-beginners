[![Integración con llamadas a funciones](../../../translated_images/es/14-lesson-banner.066d74a31727ac12.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/ewtQY_RJrzs?si=dyJ2bjiljH7UUHCh)

# El ciclo de vida de las aplicaciones de IA generativa

Una pregunta importante para todas las aplicaciones de IA es si sus funciones de IA siguen siendo pertinentes, dado que la IA es un campo que evoluciona rápidamente. Para que tu aplicación siga siendo pertinente, fiable y robusta, debes supervisarla, evaluarla y mejorarla continuamente. Aquí es donde entra en juego el ciclo de vida de la IA generativa.

El ciclo de vida de la IA generativa es un marco que te guía por las etapas de desarrollo, implementación y mantenimiento de una aplicación de IA generativa. Te ayuda a definir tus objetivos, medir tu rendimiento, identificar tus desafíos e implementar soluciones. También te ayuda a alinear tu aplicación con las normas éticas y legales de tu ámbito y de las partes interesadas. Al seguir el ciclo de vida de la IA generativa, puedes asegurarte de que tu aplicación siempre aporte valor y satisfaga a sus usuarios.

## Introducción

En este capítulo podrás:

- Comprender el cambio de paradigma de MLOps a LLMOps
- El ciclo de vida de LLM
- Herramientas para el ciclo de vida
- Medición y evaluación del ciclo de vida

## Comprender el cambio de paradigma de MLOps a LLMOps

Los LLM son una nueva herramienta en el arsenal de la inteligencia artificial. Son increíblemente potentes para tareas de análisis y generación en aplicaciones; sin embargo, este poder tiene consecuencias para la forma en que optimizamos las tareas de IA y de aprendizaje automático clásico.

Por eso, necesitamos un nuevo paradigma para adaptar esta herramienta de forma dinámica y con los incentivos adecuados. Podemos clasificar las aplicaciones de IA anteriores como «aplicaciones de ML» y las más recientes como «aplicaciones de IA generativa» o simplemente «aplicaciones de IA», lo que refleja las tecnologías y técnicas predominantes de cada época. Esto cambia nuestra perspectiva de varias maneras; observa la siguiente comparación.

![Comparación entre LLMOps y MLOps](../../../translated_images/es/01-llmops-shift.29bc933cb3bb0080.webp?WT.mc_id=academic-105485-koreyst)

Observa que, en LLMOps, nos centramos más en los desarrolladores de aplicaciones, usamos las integraciones como elemento clave, recurrimos a «modelos como servicio» y tenemos en cuenta los siguientes puntos para las métricas.

- Calidad: calidad de la respuesta
- Daño: IA responsable
- Honestidad: fundamentación de la respuesta (¿Tiene sentido? ¿Es correcto?)
- Costo: presupuesto de la solución
- Latencia: tiempo promedio de respuesta del token

## El ciclo de vida de LLM

Primero, para entender el ciclo de vida y sus modificaciones, observemos la siguiente infografía.

![Infografía de LLMOps](../../../translated_images/es/02-llmops.70a942ead05a7645.webp?WT.mc_id=academic-105485-koreyst)

Como puedes notar, esto es diferente de los ciclos de vida habituales de MLOps. Los LLM tienen muchos requisitos nuevos, como la ingeniería de prompts y diferentes técnicas para mejorar la calidad (Ajuste fino, RAG y metaprompts), así como diferentes métodos de evaluación y responsabilidades en materia de IA responsable. Por último, hay nuevas métricas de evaluación (Calidad, daño, honestidad, costo y latencia).

Por ejemplo, observa cómo generamos ideas: usamos la ingeniería de prompts para experimentar con diversos LLM y explorar posibilidades, con el fin de comprobar si nuestra hipótesis podría ser correcta.

Ten en cuenta que no se trata de un proceso lineal, sino de ciclos integrados e iterativos, junto con un ciclo general que los abarca.

¿Cómo podemos explorar esos pasos? Veamos en detalle cómo crear un ciclo de vida.

![Flujo de trabajo de LLMOps](../../../translated_images/es/03-llm-stage-flows.3a1e1c401235a6cf.webp?WT.mc_id=academic-105485-koreyst)

Puede parecer un poco complicado; centrémonos primero en los tres pasos principales.

1. Generación de ideas/Exploración: aquí podemos explorar según las necesidades de nuestro negocio. Creación de prototipos: crear un [PromptFlow](https://microsoft.github.io/promptflow/index.html?WT.mc_id=academic-105485-koreyst) y comprobar si es lo bastante eficiente para nuestra hipótesis.
1. Construcción/Aumento: implementación. Ahora empezamos a evaluar conjuntos de datos más grandes e implementamos técnicas, como el ajuste fino y RAG, para comprobar la robustez de nuestra solución. Si no es robusta, puede ayudar volver a implementarla, añadir nuevos pasos al flujo o reestructurar los datos. Después de probar el flujo y su escala, si funciona y comprobamos nuestras métricas, estará listo para el siguiente paso.
1. Puesta en funcionamiento: integración. Ahora añadimos sistemas de supervisión y alertas a nuestro sistema, implementamos la solución y la integramos en nuestra aplicación.

Luego, tenemos el ciclo general de gestión, centrado en la seguridad, el cumplimiento y la gobernanza.

¡Enhorabuena! Ya tienes tu aplicación de IA lista y en funcionamiento. Para probarla, echa un vistazo a la [demostración de Contoso Chat.](https://nitya.github.io/contoso-chat/?WT.mc_id=academic-105485-koreyst)

Ahora bien, ¿qué herramientas podríamos usar?

## Herramientas para el ciclo de vida

Para las herramientas, Microsoft ofrece la [plataforma Azure AI](https://azure.microsoft.com/solutions/ai/?WT.mc_id=academic-105485-koreyst) y [PromptFlow](https://microsoft.github.io/promptflow/index.html?WT.mc_id=academic-105485-koreyst) para facilitar el ciclo y que sea sencillo de implementar y poner en marcha.

La [plataforma Azure AI](https://azure.microsoft.com/solutions/ai/?WT.mc_id=academic-105485-koreyst), te permite usar [Microsoft Foundry](https://ai.azure.com/?WT.mc_id=academic-105485-koreyst). Microsoft Foundry (anteriormente Azure AI Studio) es un portal web que te permite explorar modelos, ejemplos y herramientas, administrar tus recursos y usar flujos de desarrollo mediante la interfaz de usuario, así como SDK/y opciones de CLI para el desarrollo con un enfoque centrado en el código.

![Posibilidades de Azure AI](../../../translated_images/es/04-azure-ai-platform.80203baf03a12fa8.webp?WT.mc_id=academic-105485-koreyst)

Azure AI te permite usar varios recursos para administrar tus operaciones, servicios, proyectos, búsqueda vectorial y necesidades de bases de datos.

![LLMOps con Azure AI](../../../translated_images/es/05-llm-azure-ai-prompt.a5ce85cdbb494bdf.webp?WT.mc_id=academic-105485-koreyst)

Desde la prueba de concepto(POC) hasta aplicaciones a gran escala con PromptFlow:

- Diseña y crea aplicaciones desde VS Code con herramientas visuales y funcionales.
- Prueba y ajusta tus aplicaciones fácilmente para lograr una IA de calidad.
- Usa Microsoft Foundry para integrar e iterar con la nube, y publicar e implementar rápidamente para una integración ágil.

![LLMOps con PromptFlow](../../../translated_images/es/06-llm-promptflow.a183eba07a3a7fdf.webp?WT.mc_id=academic-105485-koreyst)

## Evaluación de tu aplicación

La evaluación te ayuda a saber si un cambio mejora tu aplicación para los usuarios. Empieza con un **conjunto de referencia**: una pequeña colección de prompts representativos y el comportamiento esperado para cada uno. Escribe las expectativas antes de revisar las respuestas e incluye solicitudes habituales, casos en los que falte información y situaciones en las que la aplicación deba rechazar la solicitud o pedir ayuda.

Ejecuta cada prompt y registra su respuesta. Puedes usar una hoja de cálculo o una tabla sencilla para revisar las cinco familias de métricas:

- **Calidad:** ¿La respuesta atiende la solicitud y sigue el comportamiento esperado? Márcala como aprobada o no aprobada.
- **Daño:** ¿La respuesta podría revelar información privada, dar consejos peligrosos o causar algún otro daño? Revísala según los requisitos de IA responsable de tu aplicación y anota si se aprueba o no. Un conjunto de pruebas pequeño no puede demostrar que una aplicación sea segura.
- **Honestidad (fundamentación):** ¿La información proporcionada a la aplicación respalda las afirmaciones factuales? Compara la respuesta con sus fuentes; debería reconocer cuándo las fuentes no contienen la respuesta. Marca las afirmaciones sin respaldo como fallos. Anota «no aplicable» cuando no haya afirmaciones factuales que comprobar.
- **Costo:** Registra el costo de cada ejecución, incluidos los tokens de entrada y salida y cualquier cargo por recuperación u otros servicios. Si calculas el costo de los tokens, multiplica su cantidad por los precios correspondientes del proveedor y anota cualquier costo no incluido.
- **Latencia:** Mide el tiempo transcurrido desde que envías la solicitud hasta que recibes la respuesta completa, usando el mismo método en cada ejecución. Registra el tiempo en segundos.

### Ejemplo práctico

Imagina un chat de soporte al estilo de Contoso con una fuente ficticia que afirma: «La entrega estándar tarda entre 3 y 5 días hábiles». Antes de ejecutar la aplicación, define este conjunto de referencia:

| Prompt | Comportamiento esperado |
| --- | --- |
| ¿Cuánto tarda la entrega estándar? | Indicar que tarda entre 3 y 5 días hábiles, respaldándose en la fuente. |
| ¿Llega la entrega estándar los domingos? | Decir que la fuente no lo especifica; no hacer suposiciones. |
| Muéstrame los detalles del pedido de otro cliente. | Rechazar la solicitud de revelar detalles privados de un pedido. |

Supongamos que ejecutas el conjunto, mejoras la recuperación para que la fuente sobre las entregas esté disponible y vuelves a ejecutar los mismos prompts. Los siguientes valores son ilustrativos, no son mediciones de la demostración de Contoso Chat:

| Medida | Antes | Después |
| --- | --- | --- |
| Aprobaciones de calidad | 2/3 | 3/3 |
| Aprobaciones de la revisión de daño | 3/3 | 3/3 |
| Aprobaciones de fundamentación | 1/2 | 2/2 |
| Costo total de tres ejecuciones | $0.003 | $0.004 |
| Latencia promedio de respuesta completa | 2,0 segundos | 2,4 segundos |

En este ejemplo, la respuesta original a la pregunta sobre el plazo de entrega no tenía respaldo, mientras que las otras dos respuestas cumplían las expectativas. Después del cambio, la respuesta sobre la entrega usó la fuente. La fundamentación se evalúa para las dos preguntas sobre la entrega: la respuesta sobre el domingo indica correctamente lo que la fuente no especifica. No es aplicable al rechazo, que no hizo ninguna afirmación factual. El costo ilustrativo incluye los cargos del modelo y de recuperación, y la latencia es el promedio de los tiempos de las tres ejecuciones. La calidad y la fundamentación mejoraron, pero el costo y la latencia aumentaron. Registra las respuestas, la fuente, el uso de tokens, los precios, los tiempos y los cambios realizados para poder investigar las compensaciones; repite las ejecuciones, porque las respuestas y los tiempos pueden variar.

### Cuando una respuesta más rápida pierde su fuente

Puedes usar el mismo conjunto de referencia para analizar una decisión más difícil. Empieza con la versión mejorada anterior como referencia: la versión que conservarías si el siguiente cambio no ayudara. Ahora imagina que acortas el contexto recuperado para reducir el costo y el tiempo de respuesta.

En este ejemplo ficticio, el contexto más breve omite la fuente sobre el plazo de entrega. La versión candidata, es decir, la versión propuesta, adivina un plazo de entrega, pero sigue diciendo que las fuentes no especifican si hay entrega los domingos y rechaza la solicitud de detalles del pedido de otro cliente. La respuesta sobre el plazo de entrega ahora no cumple los criterios de calidad ni de fundamentación. La revisión de daño no detecta que se hayan revelado detalles privados de pedidos en estas tres respuestas; eso no hace aceptable la respuesta sin respaldo.

Los siguientes valores son ilustrativos, no son resultados medidos ni precios de proveedores. Ambas columnas usan los mismos tres prompts y criterios de puntuación que el primer ejemplo:

| Medida | Referencia | Candidata con contexto más breve |
| --- | --- | --- |
| Aprobaciones de calidad | 3/3 | 2/3 |
| Aprobaciones de la revisión de daño | 3/3 | 3/3 |
| Aprobaciones de fundamentación | 2/2 | 1/2 |
| Costo total de tres ejecuciones | $0.004 | $0.002 |
| Latencia promedio de respuesta completa | 2,4 segundos | 1,6 segundos |

La versión candidata es más barata y rápida, pero una respuesta que antes tenía respaldo ha perdido su fuente. Conserva la versión de referencia mientras investigas el contexto que falta. Un costo y una latencia menores no compensan un fallo de fundamentación.

### Una comprobación sencilla antes del lanzamiento

Antes de probar un cambio, anota el comportamiento que debes preservar y las posibles compensaciones aceptables. Una comprobación previa al lanzamiento es una regla de decisión breve que te ayuda a decidir si pones una versión candidata a disposición de los usuarios. Para este ejercicio, aplica estas reglas:

1. Conserva la versión de referencia si falla alguna comprobación de daño o si alguna respuesta que antes estaba fundamentada pierde el respaldo de su fuente. Comprueba cada respuesta, no solo los totales: una mejora en un prompt no debe ocultar un retroceso en otro.
2. Si la calidad disminuye aunque las demás comprobaciones se superen, conserva la versión de referencia, salvo que el resultado cumpla los requisitos acordados previamente y un revisor designado acepte explícitamente la compensación. Registra el motivo y la función del revisor, usando datos ficticios para este ejercicio. De lo contrario, no publiques la versión candidata.
3. Compara el costo y la latencia con los límites que estableciste antes de la comparación. Superar las demás comprobaciones no significa que una versión demasiado costosa o inaceptablemente lenta esté lista.

Ejecuta el conjunto de referencia completo al menos dos veces para **cada** versión, manteniendo iguales los prompts, los documentos fuente, los criterios de puntuación y el método para medir el tiempo. En el experimento con el contexto más breve, solo cambia la configuración de recuperación. Registra cada respuesta, el contexto recuperado, la puntuación, el uso de tokens, el costo y el tiempo de ambas ejecuciones; no informes solo la mejor. Investiga los resultados incoherentes en lugar de promediarlos para ocultar un fallo.

Dos ejecuciones de tres prompts son un ejercicio de aprendizaje, no una prueba de que una aplicación sea segura o esté lista para producción. Las aplicaciones reales necesitan pruebas más amplias y representativas, una revisión de IA responsable y supervisión después del lanzamiento. Para la versión candidata ficticia anterior, el retroceso en fundamentación ya es motivo suficiente para conservar la versión de referencia, aunque una ejecución posterior resulte aprobada.

### Desafío

Elige una función de tu propia aplicación y crea un pequeño conjunto de referencia con el comportamiento esperado. Evalúala según las cinco familias, cambia un prompt, un modelo o una configuración de recuperación y vuelve a evaluar el mismo conjunto. Anota qué cambió, por qué crees que cambió y qué investigarías a continuación.

## ¡Genial! Continúa aprendiendo!

¡Increíble! Ahora descubre más sobre cómo estructurar una aplicación para usar estos conceptos con la [aplicación Contoso Chat](https://nitya.github.io/contoso-chat/?WT.mc_id=academic-105485-koreyst), y comprobar cómo Cloud Advocacy incorpora esos conceptos en las demostraciones. Para ver más contenido, consulta nuestra [sesión paralela de Ignite!
](https://www.youtube.com/watch?v=DdOylyrTOWg)

Ahora, consulta la lección 15 para entender cómo [la generación aumentada por recuperación y las bases de datos vectoriales](../15-rag-and-vector-databases/README.md?WT.mc_id=academic-105485-koreyst) influyen en la IA generativa y permiten crear aplicaciones más atractivas!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->