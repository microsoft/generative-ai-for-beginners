# Fundamentos de la ingeniería de prompts

[![Fundamentos de la ingeniería de prompts](../../../translated_images/es/04-lesson-banner.a2c90deba7fedacd.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/GElCu2kUlRs?si=qrXsBvXnCW12epb8)

## Introducción
Este módulo abarca conceptos y técnicas esenciales para crear prompts eficaces en modelos de IA generativa. También importa cómo redactas tu prompt para un LLM. Un prompt cuidadosamente elaborado puede lograr una respuesta de mayor calidad. Pero ¿qué significan exactamente términos como _prompt_ e _ingeniería de prompts_ ? ¿Y cómo puedo mejorar la _entrada_ que envío al LLM? Estas son las preguntas que intentaremos responder en este capítulo y en el siguiente.

_La IA generativa_ es capaz de crear contenido nuevo (por ejemplo, texto, imágenes, audio, código, etc.) en respuesta a las solicitudes de los usuarios. Lo logra mediante _modelos de lenguaje grandes_ como GPT de OpenAI («Generative Pre-trained Transformer») (Transformador generativo preentrenado), serie entrenada para usar lenguaje natural y código.

Ahora los usuarios pueden interactuar con estos modelos mediante paradigmas conocidos, como el chat, sin necesidad de conocimientos técnicos ni formación. Los modelos se basan en _prompts_ : los usuarios envían una entrada de texto, un (prompt,) y reciben a cambio la respuesta de la IA, la (compleción). Luego pueden «chatear con la IA» de forma iterativa, en conversaciones de varios turnos, y perfeccionar el prompt hasta que la respuesta cumpla sus expectativas.

Los «prompts» se convierten ahora en la principal _interfaz de programación_ de las aplicaciones de IA generativa: indican a los modelos qué hacer e influyen en la calidad de las respuestas obtenidas. La «ingeniería de prompts» es un campo de estudio en rápido crecimiento que se centra en el _diseño y la optimización_ de prompts para ofrecer respuestas coherentes y de calidad a gran escala.

## Objetivos de aprendizaje

En esta lección, aprenderemos qué es la ingeniería de prompts, por qué es importante y cómo podemos crear prompts más eficaces para un modelo y un objetivo de aplicación determinados. Comprenderemos los conceptos fundamentales y las prácticas recomendadas de la ingeniería de prompts, y conoceremos un entorno interactivo de «pruebas» en Jupyter Notebooks donde veremos estos conceptos aplicados a ejemplos reales.

Al final de esta lección, podremos:

1. Explicar qué es la ingeniería de prompts y por qué es importante.
2. Describir los componentes de un prompt y cómo se utilizan.
3. Aprender prácticas recomendadas y técnicas de ingeniería de prompts.
4. Aplicar las técnicas aprendidas a ejemplos reales mediante un punto de conexión de OpenAI.

## Términos clave

Ingeniería de prompts: práctica de diseñar y perfeccionar entradas para orientar a los modelos de IA a producir los resultados deseados.
Tokenización: proceso de convertir texto en unidades más pequeñas, llamadas tokens, que un modelo puede comprender y procesar.
LLM ajustados mediante instrucciones: modelos de lenguaje grandes ((LLM)) que se han perfeccionado con instrucciones específicas para mejorar la precisión y pertinencia de sus respuestas.

## Entorno de pruebas

En la actualidad, la ingeniería de prompts es más un arte que una ciencia. La mejor manera de desarrollar nuestra intuición es _practicar más_ y adoptar un enfoque de ensayo y error que combine conocimientos del dominio de aplicación con técnicas recomendadas y optimizaciones específicas para cada modelo.

El Jupyter Notebook que acompaña esta lección proporciona un entorno de _pruebas_ donde puedes poner en práctica lo que aprendes, a medida que avanzas o como parte del desafío de código final. Para ejecutar los ejercicios, necesitarás:

1. **Una clave de API de Azure OpenAI** : el punto de conexión del servicio para un LLM implementado.
2. **Un entorno de ejecución de Python** , en el que se pueda ejecutar el Notebook.
3. **Variables de entorno locales** - _completa los pasos de [CONFIGURACIÓN](./../00-course-setup/02-setup-local.md?WT.mc_id=academic-105485-koreyst) ahora para prepararte_.

El notebook incluye _ejercicios iniciales_ , pero te animamos a añadir tus propias secciones de _descripción en Markdown_ (y) solicitudes de prompts de _código_ (para probar más ejemplos o ideas y desarrollar tu intuición sobre el diseño de prompts.) Guía ilustrada

## ¿Quieres tener una visión general de los temas de esta lección antes de profundizar? Echa un vistazo a esta guía ilustrada, que ofrece una idea de los temas principales y de los puntos clave que debes tener en cuenta en cada uno. La hoja de ruta de la lección te lleva desde la comprensión de los conceptos y desafíos fundamentales hasta cómo abordarlos con técnicas de ingeniería de prompts y prácticas recomendadas pertinentes. Ten en cuenta que la sección «Técnicas avanzadas» de esta guía se refiere al contenido tratado en el

siguiente _capítulo de este plan de estudios._ Guía ilustrada sobre ingeniería de prompts

![Nuestra startup](../../../translated_images/es/04-prompt-engineering-sketchnote.d5f33336957a1e4f.webp?WT.mc_id=academic-105485-koreyst)

## Ahora, hablemos de cómo

este tema _se relaciona con la misión de nuestra startup de_ impulsar la innovación de la IA en la educación [. Queremos crear aplicaciones basadas en IA para el](https://educationblog.microsoft.com/2023/06/collaborating-to-bring-ai-innovation-to-education?WT.mc_id=academic-105485-koreyst)aprendizaje personalizado _, así que pensemos en cómo podrían «diseñar» prompts los distintos usuarios de nuestra aplicación:_ Administradores

- **podrían pedirle a la IA que** analice los datos del plan de estudios para identificar lagunas en la cobertura _. La IA puede resumir los resultados o visualizarlos con código._. Educadores
- **podrían pedirle a la IA que** genere un plan de lección para un público y un tema determinados _. La IA puede crear el plan personalizado en un formato especificado._. Estudiantes
- **podrían pedirle a la IA que** les enseñe una materia difícil _. La IA ahora puede guiar a los estudiantes con lecciones, pistas y ejemplos adaptados a su nivel._. Esto es solo la punta del iceberg. Echa un vistazo a

Prompts para la educación [—una biblioteca de prompts de código abierto seleccionada por expertos en educación— para hacerte una idea más amplia de las posibilidades](https://github.com/microsoft/prompts-for-edu/tree/main?WT.mc_id=academic-105485-koreyst) ¡Prueba a ejecutar algunos de esos prompts en el entorno de pruebas o a usar OpenAI Playground para ver qué ocurre! _!!_

<!--
LESSON TEMPLATE:
This unit should cover core concept #1.
Reinforce the concept with examples and references.

CONCEPT #1:
Prompt Engineering.
Define it and explain why it is needed.
-->

## ¿Qué es la ingeniería de prompts?

Comenzamos esta lección definiendo la **ingeniería de prompts** como el proceso de _diseñar y optimizar_ entradas de texto, o (prompts,) para ofrecer respuestas coherentes y de calidad, o (compleciones,) para un objetivo de aplicación y un modelo determinados. Podemos pensar en ello como un proceso de dos pasos:

- _diseñar_ el prompt inicial para un modelo y un objetivo determinados
- _perfeccionar_ el prompt de forma iterativa para mejorar la calidad de la respuesta

Este proceso necesariamente implica ensayo y error, y requiere intuición y esfuerzo por parte del usuario para obtener resultados óptimos. Entonces, ¿por qué es importante? Para responder a esa pregunta, primero debemos comprender tres conceptos:

- _Tokenización_ = cómo «ve» el modelo el prompt
- _LLM base_ = cómo «procesa» un prompt el modelo fundacional
- _LLM ajustados mediante instrucciones_ = cómo puede ahora el modelo ver «tareas»

### Tokenización

Un LLM ve los prompts como una _secuencia de tokens_ en la que distintos modelos (o versiones de un modelo) pueden tokenizar el mismo prompt de distintas maneras. Como los LLM se entrenan con tokens (y no con texto sin procesar), la forma en que se tokenizan los prompts afecta directamente a la calidad de la respuesta generada.

Para desarrollar una intuición sobre cómo funciona la tokenización, prueba herramientas como [OpenAI Tokenizer](https://platform.openai.com/tokenizer?WT.mc_id=academic-105485-koreyst) que se muestra a continuación. Copia tu prompt y observa cómo se convierte en tokens, prestando atención a cómo se procesan los espacios en blanco y los signos de puntuación. Ten en cuenta que este ejemplo muestra un LLM anterior, (GPT-3,) por lo que probarlo con un modelo más nuevo podría dar un resultado diferente.

![Tokenización](../../../translated_images/es/04-tokenizer-example.e71f0a0f70356c5c.webp?WT.mc_id=academic-105485-koreyst)

### Concepto: modelos fundacionales

Una vez tokenizado un prompt, un [LLM base](https://learn.microsoft.com/agent-framework/journey/llm-fundamentals?WT.mc_id=academic-105485-koreyst#stage-1-pretraining) predice qué token podría venir a continuación. Durante el **preentrenamiento,**, aprende patrones a partir de grandes colecciones de texto. Después utiliza esos patrones para continuar un prompt, un token a la vez, hasta alcanzar una condición de parada. Este entrenamiento proporciona una base para otras tareas, pero por sí solo no enseña al modelo a seguir instrucciones de forma fiable.

¿Quieres ver cómo funciona la compleción basada en prompts? Introduce el prompt anterior en [Microsoft Foundry playground](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) con la configuración predeterminada. El sistema está configurado para tratar los prompts como solicitudes de información, así que deberías ver una compleción que se ajuste a este contexto.

Pero ¿y si el usuario quisiera ver algo específico que cumpliera ciertos criterios o el objetivo de una tarea? Aquí es donde entran en juego los LLM _ajustados mediante instrucciones._ Compleción de chat de un LLM base

![Concepto: LLM ajustados mediante instrucciones](../../../translated_images/es/04-playground-chat-base.65b76fcfde0caa67.webp?WT.mc_id=academic-105485-koreyst)

### Un

LLM ajustado mediante instrucciones [parte de un modelo base y se entrena aún más con ejemplos de instrucciones y respuestas útiles. Este paso, llamado](https://learn.microsoft.com/agent-framework/journey/llm-fundamentals?WT.mc_id=academic-105485-koreyst#stage-2-post-training) ajuste fino supervisado, **ayuda al modelo a aprender a responder a una solicitud en lugar de limitarse a continuar el texto.**, El entrenamiento adicional puede utilizar el

aprendizaje por refuerzo a partir de comentarios humanos **(RLHF), (que emplea las comparaciones de respuestas hechas por las personas para orientar al modelo hacia respuestas más útiles. Estos pasos de entrenamiento mejoran el seguimiento de instrucciones, pero no garantizan que todas las respuestas sean correctas.)**, Probémoslo: vuelve al prompt anterior, pero cambia ahora el

mensaje del sistema _para proporcionar la siguiente instrucción como contexto:_ Resume el contenido que se te proporcione para un estudiante de segundo grado. Limita el resultado a un párrafo con entre 3 y 5 viñetas.

> _Fíjate en cómo el resultado ahora se ajusta al objetivo y al formato deseados. Un educador puede utilizar directamente esta respuesta en las diapositivas de esa clase.._

Compleción de chat de un LLM ajustado mediante instrucciones

![¿Por qué necesitamos la ingeniería de prompts?](../../../translated_images/es/04-playground-chat-instructions.b30bbfbdf92f2d05.webp?WT.mc_id=academic-105485-koreyst)

## Ahora que sabemos cómo procesan los LLM los prompts, hablemos de

por qué _necesitamos la ingeniería de prompts. La respuesta radica en que los LLM actuales plantean varios desafíos que hacen que sea_ más difícil obtener compleciones fiables y coherentes _sin dedicar esfuerzo a la construcción y optimización de prompts. Por ejemplo:_ Las respuestas de los modelos son estocásticas

1. **El.** mismo prompt _probablemente producirá respuestas diferentes con distintos modelos o versiones de modelos. E incluso podría generar resultados distintos con el_ mismo modelo _en momentos diferentes._ Las técnicas de ingeniería de prompts pueden ayudarnos a minimizar estas variaciones al proporcionar mejores salvaguardas. _Los modelos pueden inventar respuestas_.

1. **Los modelos se preentrenan con.** conjuntos de datos grandes, pero finitos, _lo que significa que carecen de conocimientos sobre conceptos que quedan fuera del alcance de ese entrenamiento. Como resultado, pueden generar compleciones inexactas, inventadas o directamente contradictorias con hechos conocidos._ Las técnicas de ingeniería de prompts ayudan a los usuarios a identificar y mitigar estas invenciones, por ejemplo, pidiendo a la IA citas o razonamientos. _Las capacidades de los modelos varían_.

1. **Los modelos o generaciones más recientes tendrán capacidades más avanzadas, pero también presentarán peculiaridades y compensaciones únicas en cuanto a costo y complejidad..** La ingeniería de prompts puede ayudarnos a desarrollar prácticas recomendadas y flujos de trabajo que abstraigan las diferencias y se adapten a los requisitos específicos de cada modelo de forma escalable y fluida. _Veamos esto en acción en OpenAI Playground o Azure OpenAI Playground:_.

Usa el mismo prompt con distintas implementaciones de LLM

- por ejemplo, OpenAI, Azure OpenAI, Hugging Face (: ¿notaste las variaciones?) Usa el mismo prompt varias veces con la
- misma _implementación de LLM_ por ejemplo, Azure OpenAI Playground (: ¿en qué se diferenciaron estas variaciones?) Ejemplo de invenciones

### En este curso, usamos el término

invención **"para referirnos al fenómeno por el que los LLM a veces generan información objetivamente incorrecta debido a limitaciones de su entrenamiento u otras restricciones. Es posible que también hayas oído llamarlo"** alucinaciones _"en artículos populares o trabajos de investigación. Sin embargo, recomendamos encarecidamente utilizar"_ invención _"como término para evitar antropomorfizar accidentalmente el comportamiento al atribuir a un resultado producido por una máquina un rasgo propio de los seres humanos. Esto también refuerza las"_ directrices de IA responsable [desde el punto de vista terminológico, eliminando términos que también podrían considerarse ofensivos o excluyentes en algunos contextos.](https://www.microsoft.com/ai/responsible-ai?WT.mc_id=academic-105485-koreyst) ¿Quieres hacerte una idea de cómo funcionan las invenciones? Piensa en un prompt que pida a la IA generar contenido sobre un tema inexistente

para asegurarte de que no aparezca en los datos de entrenamiento (. Por ejemplo, probé este prompt:)Prompt

> **genera un plan de lección sobre la Guerra Marciana de 2076.:** Una búsqueda en la web mostró que existían relatos ficticios

por ejemplo, series de televisión o libros (sobre guerras marcianas, pero ninguno de 2076. El sentido común también nos dice que 2076 está) en el futuro _y, por lo tanto, no puede asociarse con un hecho real._ Entonces, ¿qué ocurre al ejecutar este prompt con distintos proveedores de LLM?

Respuesta 1

> **OpenAI Playground**: GPT-35 (Respuesta 1)

![Respuesta 2](../../../translated_images/es/04-fabrication-oai.5818c4e0b2a2678c.webp?WT.mc_id=academic-105485-koreyst)

> **Azure OpenAI Playground**: GPT-35 (Respuesta 2)

![Respuesta 3](../../../translated_images/es/04-fabrication-aoai.b14268e9ecf25caf.webp?WT.mc_id=academic-105485-koreyst)

> **Hugging Face Chat Playground**: : LLama-2 (Respuesta 3)

![Como era de esperar, cada modelo](../../../translated_images/es/04-fabrication-huggingchat.faf82a0a51278956.webp?WT.mc_id=academic-105485-koreyst)

o versión del modelo (produce respuestas ligeramente distintas debido al comportamiento estocástico y a las variaciones en las capacidades de los modelos. Por ejemplo, un modelo se dirige a un público de octavo grado, mientras que otro supone que se trata de un estudiante de secundaria. Sin embargo, los tres modelos generaron respuestas que podrían convencer a un usuario desinformado de que el acontecimiento fue real.) Las técnicas de ingeniería de prompts, como el

metaprompting _y la_ configuración de la temperatura, _pueden reducir en cierta medida las invenciones de los modelos. Las nuevas_ arquitecturas _de ingeniería de prompts también incorporan nuevas herramientas y técnicas de forma fluida en el flujo de prompts para mitigar o reducir algunos de estos efectos._ Estudio de caso: GitHub Copilot

## Terminemos esta sección haciéndonos una idea de cómo se utiliza la ingeniería de prompts en soluciones del mundo real mediante el análisis de un estudio de caso:

GitHub Copilot [GitHub Copilot](https://github.com/features/copilot?WT.mc_id=academic-105485-koreyst).

GitHub Copilot es tu «programador en pareja de IA»: convierte indicaciones de texto en completados de código y está integrado en tu entorno de desarrollo (por ejemplo, Visual Studio Code) para ofrecer una experiencia de usuario fluida. Como se documenta en la serie de blogs que aparece a continuación, la primera versión se basaba en el modelo OpenAI Codex; los ingenieros no tardaron en darse cuenta de que era necesario ajustar el modelo y desarrollar mejores técnicas de ingeniería de prompts para mejorar la calidad del código. En julio, [presentaron un modelo de IA mejorado que va más allá de Codex](https://github.blog/2023-07-28-smarter-more-efficient-coding-github-copilot-goes-beyond-codex-with-improved-ai-model/?WT.mc_id=academic-105485-koreyst) para ofrecer sugerencias aún más rápido.

Lee las publicaciones en orden para seguir su trayectoria de aprendizaje.

- **Mayo de 2023** | [GitHub Copilot mejora su capacidad para entender tu código](https://github.blog/2023-05-17-how-github-copilot-is-getting-better-at-understanding-your-code/?WT.mc_id=academic-105485-koreyst)
- **Mayo de 2023** | [Dentro de GitHub: trabajar con los LLM que impulsan GitHub Copilot](https://github.blog/2023-05-17-inside-github-working-with-the-llms-behind-github-copilot/?WT.mc_id=academic-105485-koreyst).
- **Junio de 2023** | [Cómo escribir mejores prompts para GitHub Copilot](https://github.blog/2023-06-20-how-to-write-better-prompts-for-github-copilot/?WT.mc_id=academic-105485-koreyst).
- **Julio de 2023** | [.. GitHub Copilot va más allá de Codex con un modelo de IA mejorado](https://github.blog/2023-07-28-smarter-more-efficient-coding-github-copilot-goes-beyond-codex-with-improved-ai-model/?WT.mc_id=academic-105485-koreyst)
- **Julio de 2023** | [Guía para desarrolladores sobre ingeniería de prompts y LLM](https://github.blog/2023-07-17-prompt-engineering-guide-generative-ai-llms/?WT.mc_id=academic-105485-koreyst)
- **Septiembre de 2023** | [Cómo crear una aplicación empresarial con LLM: lecciones de GitHub Copilot](https://github.blog/2023-09-06-how-to-build-an-enterprise-llm-application-lessons-from-github-copilot/?WT.mc_id=academic-105485-koreyst)

También puedes consultar su [blog de ingeniería](https://github.blog/category/engineering/?WT.mc_id=academic-105485-koreyst) para encontrar más publicaciones como [esta](https://github.blog/2023-09-27-how-i-used-github-copilot-chat-to-build-a-reactjs-gallery-prototype/?WT.mc_id=academic-105485-koreyst) que muestran cómo se _aplican_ estos modelos y técnicas para impulsar aplicaciones del mundo real.

---

<!--
LESSON TEMPLATE:
This unit should cover core concept #2.
Reinforce the concept with examples and references.

CONCEPT #2:
Prompt Design.
Illustrated with examples.
-->

## Construcción de prompts

Ya hemos visto por qué es importante la ingeniería de prompts; ahora entendamos cómo se _construyen_ los prompts para poder evaluar distintas técnicas y diseñarlos de forma más eficaz.

### Prompt básico

Empecemos con el prompt básico: una entrada de texto que se envía al modelo sin ningún otro contexto. Aquí tienes un ejemplo: cuando enviamos las primeras palabras del himno nacional de EE. UU. a la [API Completion](https://platform.openai.com/docs/api-reference/completions?WT.mc_id=academic-105485-koreyst) de OpenAI, esta _completa_ al instante la respuesta con las siguientes líneas, lo que ilustra el comportamiento básico de predicción.

| Prompt (Entrada)     | Completado (Salida)                                                                                                                        |
| :----------------- | :----------------------------------------------------------------------------------------------------------------------------------------- |
| Oh, di, ¿puedes ver? | Parece que estás empezando la letra de «The Star-Spangled Banner», el himno nacional de Estados Unidos. La letra completa es... |

### Prompt complejo

Ahora añadamos contexto e instrucciones a ese prompt básico. La [API Chat Completion](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/chatgpt?WT.mc_id=academic-105485-koreyst) nos permite construir un prompt complejo como una colección de _mensajes_ con:

- pares de entrada/y salida que reflejan la _entrada del usuario_ y la _respuesta del asistente_ .
- Un mensaje del sistema que establece el contexto del comportamiento o la personalidad del asistente.

La solicitud ahora tiene el formato que se muestra a continuación, donde la _tokenización_ captura eficazmente la información relevante del contexto y la conversación. Por lo tanto, cambiar el contexto del sistema puede influir tanto en la calidad de los completados como las entradas del usuario.

```python
response = client.responses.create(
    model="gpt-6-luna",
    input=[
        {"role": "system", "content": "You are a helpful assistant."},
        {"role": "user", "content": "Who won the world series in 2020?"},
        {"role": "assistant", "content": "The Los Angeles Dodgers won the World Series in 2020."},
        {"role": "user", "content": "Where was it played?"}
    ]
)
```

### Prompt con instrucciones

En los ejemplos anteriores, el prompt del usuario era una consulta de texto sencilla que podía interpretarse como una solicitud de información. Con los prompts de _instrucciones_ podemos usar ese texto para especificar una tarea con más detalle y orientar mejor a la IA. Aquí tienes un ejemplo:

| Prompt (Entrada)                                                                                                                                                                                                                         | Completado (Salida)                                                                                                        | Tipo de instrucción    |
| :------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | :------------------------------------------------------------------------------------------------------------------------- | :------------------ |
| Escribe una descripción de la Guerra Civil                                                                                                                                                                                                   | _devolvió un párrafo sencillo_                                                                                              | Sencilla              |
| Escribe una descripción de la Guerra Civil. Incluye fechas y acontecimientos clave y describe su importancia                                                                                                                                     | _devolvió un párrafo seguido de una lista de fechas de acontecimientos clave con descripciones_                                             | Compleja             |
| Escribe una descripción de la Guerra Civil en 1 párrafo. Proporciona 3 viñetas con fechas clave y su importancia. Proporciona otras 3 viñetas con figuras históricas clave y sus contribuciones. Devuelve la salida como un archivo JSON | _devuelve más detalles en un cuadro de texto, con formato JSON que puedes copiar y pegar en un archivo y validar según sea necesario_ | Compleja. Con formato. |

## Contenido principal

En los ejemplos anteriores, el prompt seguía siendo bastante abierto y permitía que el LLM decidiera qué parte de sus datos preentrenados era relevante. Con el patrón de diseño de _contenido principal_ el texto de entrada se divide en dos partes:

- una instrucción (de acción)
- contenido relevante (que influye en la acción)

Aquí tienes un ejemplo en el que la instrucción es «resume esto en 2 oraciones».

| Prompt (Entrada)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                      | Completado (Salida)                                                                                                                                                                                                                                                                             |
| :-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | :---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Júpiter es el quinto planeta desde el Sol y el más grande del Sistema Solar. Es un gigante gaseoso con una masa equivalente a una milésima parte de la del Sol, pero dos veces y media mayor que la de todos los demás planetas del Sistema Solar juntos. Júpiter es uno de los objetos más brillantes que se pueden ver a simple vista en el cielo nocturno y las civilizaciones antiguas lo conocían desde antes de que existieran registros históricos. Su nombre proviene del dios romano Júpiter.[19] Visto desde la Tierra, Júpiter puede ser lo bastante brillante como para que la luz que refleja proyecte sombras visibles,[20] y es, en promedio, el tercer objeto natural más brillante del cielo nocturno, después de la Luna y Venus. <br/> **Resume esto en 2 oraciones breves** | Júpiter, el quinto planeta desde el Sol, es el más grande del Sistema Solar y destaca por ser uno de los objetos más brillantes del cielo nocturno. Su nombre proviene del dios romano Júpiter y es un gigante gaseoso cuya masa equivale a dos veces y media la de todos los demás planetas del Sistema Solar juntos. |

El segmento de contenido principal se puede usar de varias maneras para crear instrucciones más eficaces:

- **Ejemplos** : en lugar de decirle explícitamente al modelo qué hacer, dale ejemplos de lo que debe hacer y deja que deduzca el patrón.
- **Pistas** : después de la instrucción, añade una «pista» que prepare el completado y guíe al modelo hacia respuestas más relevantes.
- **Plantillas** : son «recetas» reutilizables para prompts con marcadores de posición (variables) que se pueden personalizar con datos para casos de uso específicos.

Veamos cómo funcionan.

### Uso de ejemplos

Este enfoque consiste en usar el contenido principal para «alimentar al modelo» con algunos ejemplos de la salida deseada para una instrucción determinada y dejar que deduzca el patrón. Según la cantidad de ejemplos proporcionados, podemos usar prompting de cero ejemplos, de un ejemplo, de pocos ejemplos, etc.

El prompt ahora consta de tres componentes:

- Una descripción de la tarea
- Algunos ejemplos de la salida deseada
- El comienzo de un ejemplo nuevo (que se convierte en una descripción implícita de la tarea)

| Tipo de aprendizaje | Prompt (Entrada)                                                                                                                                        | Completado (Salida)         |
| :------------ | :---------------------------------------------------------------------------------------------------------------------------------------------------- | :-------------------------- |
| Cero ejemplos     | «The Sun is Shining». Tradúcelo al español                                                                                                            | «El Sol está brillando».    |
| Un ejemplo      | «The Sun is Shining» => «El Sol está brillando». <br> «It's a Cold and Windy Day» =>                                                                 | «Es un día frío y ventoso». |
| Pocos ejemplos      | El jugador recorrió las bases => Béisbol <br/> El jugador hizo un ace => Tenis <br/> El jugador anotó un seis => Críquet <br/> El jugador hizo un mate => | Baloncesto                  |
|               |                                                                                                                                                       |                             |

Observa que tuvimos que proporcionar la instrucción explícita («Tradúcelo al español») al usar prompting de cero ejemplos, pero se deduce en el ejemplo de un solo ejemplo. El ejemplo con pocos ejemplos muestra cómo añadir más ejemplos permite que los modelos hagan inferencias más precisas sin instrucciones adicionales.

### Pistas para prompts

Otra técnica para usar el contenido principal consiste en proporcionar _pistas_ en lugar de ejemplos. En este caso, damos al modelo un empujoncito en la dirección correcta al _iniciar la respuesta_ con un fragmento que refleja el formato de respuesta deseado. Entonces, el modelo «capta la pista» y continúa en esa línea.

| Número de pistas | Prompt (Entrada)                                                                                                                                                                                                                                                                                                                                                                                                                                               | Completado (Salida)                                                                                                                                                                                                                                                                                       |
| :------------- | :----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | :-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 0              | Júpiter es el quinto planeta desde el Sol y el más grande del Sistema Solar. Es un gigante gaseoso con una masa equivalente a una milésima parte de la del Sol, pero dos veces y media mayor que la de todos los demás planetas del Sistema Solar juntos. Júpiter es uno de los objetos más brillantes que se pueden ver a simple vista en el cielo nocturno y las civilizaciones antiguas lo conocían desde antes de que existieran registros históricos. <br/>**Resume esto**                                       | Júpiter es el planeta más grande de nuestro Sistema Solar y el quinto desde el Sol. Es un gigante gaseoso con una masa equivalente a 1/milésima parte de la del Sol, pero pesa más que todos los demás planetas juntos. Las civilizaciones antiguas conocían Júpiter desde hacía mucho tiempo y se ve fácilmente en el cielo nocturno... |
| 1              | Júpiter es el quinto planeta desde el Sol y el más grande del Sistema Solar. Es un gigante gaseoso con una masa equivalente a una milésima parte de la del Sol, pero dos veces y media mayor que la de todos los demás planetas del Sistema Solar juntos. Júpiter es uno de los objetos más brillantes que se pueden ver a simple vista en el cielo nocturno y las civilizaciones antiguas lo conocían desde antes de que existieran registros históricos. <br/>**Resume esto** <br/> Lo que aprendimos es que Júpiter | es el quinto planeta desde el Sol y el más grande del Sistema Solar. Es un gigante gaseoso con una masa equivalente a una milésima parte de la del Sol, pero dos veces y media mayor que la de todos los demás planetas juntos. Se ve fácilmente a simple vista y se conoce desde la antigüedad.                        |
| 2              | Júpiter es el quinto planeta desde el Sol y el más grande del Sistema Solar. Es un gigante gaseoso con una masa equivalente a una milésima parte de la del Sol, pero dos veces y media mayor que la de todos los demás planetas del Sistema Solar juntos. Júpiter es uno de los objetos más brillantes que se pueden ver a simple vista en el cielo nocturno y las civilizaciones antiguas lo conocían desde antes de que existieran registros históricos. <br/>**Resume esto** <br/> Los 3 datos principales que aprendimos:         | 1. Júpiter es el quinto planeta desde el Sol y el más grande del Sistema Solar. <br/> 2. Es un gigante gaseoso con una masa equivalente a una milésima parte de la del Sol...<br/> 3. Júpiter se ve a simple vista desde la antigüedad...                                                                       |
|                |                                                                                                                                                                                                                                                                                                                                                                                                                                                              |                                                                                                                                                                                                                                                                                                           |

### Plantillas de prompts

Una plantilla de prompt es una _receta predefinida para un prompt_ que se puede guardar y reutilizar según sea necesario para ofrecer experiencias de usuario más coherentes a escala. En su forma más sencilla, es simplemente una colección de ejemplos de prompts, como [este de OpenAI](https://cookbook.openai.com/examples/gpt4-1_prompting_guide?WT.mc_id=academic-105485-koreyst) que proporciona tanto los componentes interactivos del prompt (mensajes del usuario y del sistema) como el formato de solicitud controlado por la API, para facilitar su reutilización.

En una forma más compleja, como [este ejemplo de LangChain](https://python.langchain.com/docs/concepts/prompt_templates/?WT.mc_id=academic-105485-koreyst) contiene _marcadores de posición_ que se pueden sustituir por datos de diversas fuentes (como la entrada del usuario, el contexto del sistema, fuentes de datos externas, etc.) para generar un prompt dinámicamente. Esto nos permite crear una biblioteca de prompts reutilizables que se pueden usar para ofrecer experiencias de usuario coherentes **mediante programación** a escala.

Por último, el verdadero valor de las plantillas reside en la posibilidad de crear y publicar _bibliotecas de prompts_ para ámbitos de aplicación verticales, donde la plantilla de prompt se _optimiza_ para reflejar el contexto o los ejemplos específicos de la aplicación que hacen que las respuestas sean más relevantes y precisas para el público objetivo. El [repositorio Prompts For Edu](https://github.com/microsoft/prompts-for-edu?WT.mc_id=academic-105485-koreyst) es un excelente ejemplo de este enfoque: reúne una biblioteca de prompts para el ámbito educativo, con énfasis en objetivos clave como la planificación de clases, el diseño curricular y la tutoría de estudiantes, entre otros.

## Contenido de apoyo

Si pensamos en la construcción de prompts como una instrucción (de tarea) y un objetivo de (contenido principal), entonces el _contenido secundario_ es como contexto adicional que proporcionamos para **influir de algún modo en la salida**. Puede consistir en parámetros de ajuste, instrucciones de formato, taxonomías temáticas, etc., que ayuden al modelo a _adaptar_ su respuesta para que se ajuste a los objetivos o expectativas deseados por el usuario.

Por ejemplo: con un catálogo de cursos que incluya metadatos detallados (como nombre, descripción, nivel, etiquetas de metadatos, instructor, etc.) sobre todos los cursos disponibles en el plan de estudios:

- podemos definir una instrucción para «resumir el catálogo de cursos del otoño de 2023»
- podemos usar el contenido principal para proporcionar algunos ejemplos de la salida deseada
- podemos usar el contenido secundario para identificar las 5 «etiquetas» principales de interés.

Ahora, el modelo puede proporcionar un resumen con el formato que muestran los pocos ejemplos; pero, si un resultado tiene varias etiquetas, puede dar prioridad a las 5 etiquetas identificadas en el contenido secundario.

---

<!--
LESSON TEMPLATE:
Esta unidad debe abarcar el concepto fundamental #1.
Refuerza el concepto con ejemplos y referencias.

CONCEPTO #3:
Técnicas de ingeniería de prompts.
¿Cuáles son algunas técnicas básicas de ingeniería de prompts?
Ilústralo con algunos ejercicios.
-->

## Buenas prácticas para crear prompts

Ahora que sabemos cómo se pueden _construir_, podemos empezar a pensar en cómo _diseñarlos_ para que reflejen las buenas prácticas. Podemos pensar en esto en dos partes: tener la _mentalidad_ adecuada y aplicar las _técnicas_.

### Mentalidad para la ingeniería de prompts

La ingeniería de prompts es un proceso de prueba y error, así que ten en cuenta tres factores orientativos generales:

1. **La comprensión del dominio es importante.** La precisión y pertinencia de la respuesta dependen del _dominio_ en el que opera esa aplicación o usuario. Aplica tu intuición y experiencia en el dominio para **adaptar aún más las técnicas** . Por ejemplo, define _personalidades específicas del dominio_ en tus prompts de sistema, o utiliza _plantillas específicas del dominio_ en tus prompts de usuario. Proporciona contenido secundario que refleje contextos específicos del dominio, o utiliza _indicaciones y ejemplos específicos del dominio_ para guiar al modelo hacia patrones de uso conocidos.

2. **La comprensión del modelo es importante.** Sabemos que los modelos son estocásticos por naturaleza. Sin embargo, las implementaciones de los modelos también pueden variar en cuanto al conjunto de datos de entrenamiento que utilizan (conocimiento preentrenado), las capacidades que ofrecen (por ejemplo, mediante API o SDK) y el tipo de contenido para el que están optimizados (por ejemplo, código, imágenes o texto). Comprende las fortalezas y limitaciones del modelo que utilizas y aprovecha ese conocimiento para _priorizar tareas_ o crear _plantillas personalizadas_ optimizadas para las capacidades del modelo.

3. **La iteración y la validación son importantes.** Los modelos evolucionan rápidamente, al igual que las técnicas de ingeniería de prompts. Como experto en el dominio, quizá tengas otro contexto o criterios _para tu_ aplicación específica que quizá no se apliquen a la comunidad en general. Utiliza herramientas y técnicas de ingeniería de prompts para dar un impulso inicial a la creación de prompts; luego, itera y valida los resultados usando tu propia intuición y experiencia en el dominio. Registra tus observaciones y crea una **base de conocimientos** (por ejemplo, bibliotecas de prompts) que otras personas puedan utilizar como nuevo punto de partida para iterar más rápido en el futuro.

## Buenas prácticas

Ahora veamos las buenas prácticas habituales que recomiendan los profesionales de [OpenAI](https://help.openai.com/en/articles/6654000-best-practices-for-prompt-engineering-with-openai-api?WT.mc_id=academic-105485-koreyst) y [Azure OpenAI](https://learn.microsoft.com/azure/ai-foundry/openai/concepts/prompt-engineering#best-practices?WT.mc_id=academic-105485-koreyst) .

| Qué                              | Por qué                                                                                                                                                                                                                                               |
| :-------------------------------- | :------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| Evalúa los modelos más recientes.       | Es probable que las nuevas generaciones de modelos ofrezcan mejores funciones y calidad, pero también pueden tener un costo mayor. Evalúalos para determinar su impacto y luego decide si conviene migrar.                                                                                |
| Separa las instrucciones del contexto   | Comprueba si tu proveedor de/modelos define _delimitadores_ para distinguir más claramente las instrucciones, el contenido principal y el secundario. Esto puede ayudar a los modelos a asignar pesos con mayor precisión a los tokens.                                                         |
| Sé específico y claro             | Proporciona más detalles sobre el contexto deseado, el resultado, la longitud, el formato, el estilo, etc. Esto mejorará tanto la calidad como la coherencia de las respuestas. Recopila las fórmulas en plantillas reutilizables.                                                          |
| Sé descriptivo y usa ejemplos      | Los modelos pueden responder mejor a un enfoque de «mostrar y explicar». Empieza con un `zero-shot` enfoque en el que le das una instrucción (pero ningún ejemplo) y luego prueba `few-shot` como refinamiento, proporcionar algunos ejemplos del resultado deseado. Usa analogías. |
| Usa indicaciones para iniciar las respuestas | Oriéntalo hacia el resultado deseado dándole algunas palabras o frases iniciales que pueda usar como punto de partida para la respuesta.                                                                                                               |
| Insiste                       | A veces quizá tengas que repetir las instrucciones al modelo. Da instrucciones antes y después del contenido principal, utiliza una instrucción y una indicación, etc. Itera y valida para ver qué funciona.                                                         |
| El orden importa                     | El orden en que presentas la información al modelo puede afectar el resultado, incluso en los ejemplos de aprendizaje, debido al sesgo de recencia. Prueba distintas opciones para ver cuál funciona mejor.                                                               |
| Dale una salida al modelo           | Dale al modelo una _respuesta alternativa_ que pueda proporcionar si no puede completar la tarea por algún motivo. Esto puede reducir la probabilidad de que los modelos generen respuestas falsas o inventadas.                                                         |
|                                   |                                                                                                                                                                                                                                                   |

Como ocurre con cualquier buena práctica, recuerda que _los resultados pueden variar_ según el modelo, la tarea y el dominio. Úsalas como punto de partida e itera para encontrar lo que mejor te funcione. Reevalúa constantemente tu proceso de ingeniería de prompts a medida que haya nuevos modelos y herramientas, centrándote en la escalabilidad del proceso y la calidad de las respuestas.

<!--
LESSON TEMPLATE:
This unit should provide a code challenge if applicable

CHALLENGE:
Link to a Jupyter Notebook with only the code comments in the instructions (code sections are empty).

SOLUTION:
Link to a copy of that Notebook with the prompts filled in and run, showing what one example could be.
-->

## Tarea

¡Enhorabuena! ! Has llegado al final de la lección! ! Es hora de poner a prueba algunos de estos conceptos y técnicas con ejemplos reales!

Para esta tarea, utilizaremos un Jupyter Notebook con ejercicios que puedes completar de forma interactiva. También puedes ampliar el Notebook con tus propias celdas de Markdown y código para explorar ideas y técnicas por tu cuenta.

### Para empezar, crea un fork del repositorio y luego

- (Recomendado) Inicia GitHub Codespaces
- (Como alternativa) clona el repositorio en tu dispositivo local y úsalo con Docker Desktop
- (Como alternativa) abre el Notebook con el entorno de ejecución de Notebook que prefieras.

### A continuación, configura las variables de entorno

- Copia el `.env.copy` archivo de la raíz del repositorio a `.env` y completa los `AZURE_OPENAI_API_KEY`, `AZURE_OPENAI_ENDPOINT` y `AZURE_OPENAI_DEPLOYMENT` valores. Vuelve a la sección [Entorno de aprendizaje](#learning-sandbox) para saber cómo hacerlo.

### A continuación, abre el Jupyter Notebook

- Selecciona el kernel de ejecución. Si usas la opción 1 o 2, selecciona **Python (del curso GenAI)**, el kernel de Python 3.14.11 proporcionado por el contenedor de desarrollo.

Ya puedes realizar los ejercicios. Ten en cuenta que aquí no hay respuestas _correctas ni incorrectas_ : solo se trata de explorar opciones mediante prueba y error y desarrollar intuición sobre lo que funciona para un modelo y un dominio de aplicación determinados.

_Por este motivo, esta lección no incluye secciones con soluciones de código. En su lugar, el Notebook tendrá celdas de Markdown tituladas «Mi solución:» que muestran un ejemplo de resultado como referencia._

 <!--
LESSON TEMPLATE:
Wrap the section with a summary and resources for self-guided learning.
-->

## Comprobación de conocimientos

¿Cuál de los siguientes es un buen prompt que sigue algunas prácticas recomendadas razonables?

1. Muéstrame una imagen de un coche rojo
2. Muéstrame una imagen de un coche rojo de la marca Volvo, modelo XC90, aparcado junto a un acantilado al atardecer
3. Muéstrame una imagen de un coche rojo de la marca Volvo, modelo XC90

A: 2; es el mejor prompt porque especifica «qué» y ofrece detalles concretos: (no cualquier coche, sino una marca y un modelo específicos) y también describe el entorno general. La opción 3 es la siguiente mejor, ya que también incluye muchos detalles.

## 🚀 Desafío

Intenta aprovechar la técnica de «indicación» con el prompt: Completa la oración «Muéstrame una imagen de un coche rojo de la marca Volvo y». ¿Qué responde y cómo lo mejorarías?

## ¡Buen trabajo! ! Sigue aprendiendo

¿Quieres aprender más sobre distintos conceptos de ingeniería de prompts? Visita la [página para seguir aprendiendo](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) y encontrarás otros excelentes recursos sobre este tema.

Ve a la lección 5, donde veremos las [técnicas avanzadas de ingeniería de prompts](../05-advanced-prompts/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->