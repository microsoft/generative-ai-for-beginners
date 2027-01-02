# Generación aumentada por recuperación (RAG) y bases de datos vectoriales

[![Generación aumentada por recuperación (RAG) y bases de datos vectoriales](../../../translated_images/es/15-lesson-banner.ac49e59506175d4f.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/4l8zhHUBeyI?si=BmvDmL1fnHtgQYkL)

En la lección sobre aplicaciones de búsqueda, aprendimos brevemente cómo integrar tus propios datos en modelos de lenguaje de gran tamaño (LLM). En esta lección, profundizaremos en los conceptos para fundamentar tu aplicación de LLM en tus datos, el funcionamiento del proceso y los métodos para almacenar datos, incluidos tanto los embeddings como el texto.

> **Vídeo próximamente**

## Introducción

En esta lección trataremos lo siguiente:

- Una introducción a RAG, qué es y por qué se utiliza en la IA (inteligencia artificial).

- Comprender qué son las bases de datos vectoriales y crear una para nuestra aplicación.

- Un ejemplo práctico de cómo integrar RAG en una aplicación.

## Objetivos de aprendizaje

Después de completar esta lección, podrás:

- Explicar la importancia de RAG en la recuperación y el procesamiento de datos.

- Configurar una aplicación RAG y fundamentar un LLM en tus datos

- Integrar eficazmente RAG y bases de datos vectoriales en aplicaciones de LLM.

## Nuestro escenario: mejorar nuestros LLM con nuestros propios datos

En esta lección, queremos añadir nuestras propias notas a la startup educativa, lo que permite al chatbot obtener más información sobre las distintas materias. Con las notas que tenemos, los estudiantes podrán estudiar mejor y comprender los distintos temas, lo que les facilitará el repaso para sus exámenes. Para crear nuestro escenario, utilizaremos:

- `Azure OpenAI:` el LLM que utilizaremos para crear nuestro chatbot

- `AI for beginners' lesson on Neural Networks`: estos serán los datos en los que fundamentaremos nuestro LLM

- `Azure AI Search` y `Azure Cosmos DB:` base de datos vectorial para almacenar nuestros datos y crear un índice de búsqueda

Los usuarios podrán crear cuestionarios de práctica y tarjetas de repaso a partir de sus notas, y resumirlas en reseñas concisas. Para empezar, veamos qué es RAG y cómo funciona:

## Generación aumentada por recuperación (RAG)

Un chatbot impulsado por un LLM procesa las instrucciones de los usuarios para generar respuestas. Está diseñado para ser interactivo y conversar con los usuarios sobre una amplia variedad de temas. Sin embargo, sus respuestas están limitadas por el contexto proporcionado y sus datos de entrenamiento originales. Por ejemplo, la fecha de corte del conocimiento de GPT-4 es septiembre de 2021, lo que significa que desconoce los acontecimientos posteriores a ese periodo. Además, los datos utilizados para entrenar los LLM excluyen información confidencial, como notas personales o el manual de un producto de una empresa.

### Cómo funcionan los sistemas RAG (generación aumentada por recuperación) en la práctica

![Dibujo que muestra cómo funcionan los sistemas RAG](../../../translated_images/es/how-rag-works.f5d0ff63942bd3a6.webp?WT.mc_id=academic-105485-koreyst)

Supongamos que quieres desplegar un chatbot que cree cuestionarios a partir de tus notas; necesitarás una conexión con la base de conocimiento. Aquí es donde RAG resulta útil. Los sistemas RAG funcionan de la siguiente manera:

- **Base de conocimiento:** Antes de la recuperación, estos documentos deben incorporarse y preprocesarse, normalmente dividiendo los documentos grandes en fragmentos más pequeños, transformándolos en embeddings de texto y almacenándolos en una base de datos.

- **Consulta del usuario:** el usuario hace una pregunta

- **Recuperación:** Cuando un usuario hace una pregunta, el modelo de embeddings recupera información relevante de nuestra base de conocimiento para proporcionar más contexto que se incorporará a la instrucción.

- **Generación aumentada:** el LLM mejora su respuesta basándose en los datos recuperados. Esto permite que la respuesta generada no solo se base en datos de entrenamiento previo, sino también en información relevante del contexto añadido. Los datos recuperados se utilizan para enriquecer las respuestas del LLM. A continuación, el LLM devuelve una respuesta a la pregunta del usuario.

![Diagrama que muestra la arquitectura RAG](../../../translated_images/es/encoder-decode.f2658c25d0eadee2.webp?WT.mc_id=academic-105485-koreyst)

RAG combina un recuperador con un generador: la consulta se convierte en un vector, se compara con el índice de documentos para encontrar fragmentos de texto relevantes y esos fragmentos se proporcionan como contexto a un LLM, que genera la respuesta. El recuperador y el generador pueden utilizar modelos diferentes; RAG no requiere un transformador codificador-decodificador.

Los dos enfoques para implementar RAG, según el artículo propuesto, [Generación aumentada por recuperación para tareas de PLN (procesamiento del lenguaje natural) intensivas en conocimiento](https://arxiv.org/pdf/2005.11401.pdf?WT.mc_id=academic-105485-koreyst) son:

- **_RAG-Sequence_** utiliza los documentos recuperados para predecir la mejor respuesta posible a una consulta del usuario

- **RAG-Token** utiliza documentos para generar el siguiente token y después los recupera para responder a la consulta del usuario

### ¿Por qué utilizar sistemas RAG? 

- **Riqueza de la información:** garantiza que las respuestas de texto estén actualizadas y sean pertinentes. Por tanto, mejora el rendimiento en tareas específicas de un dominio al acceder a la base de conocimiento interna.

- Reduce la fabricación de información al utilizar **datos verificables** de la base de conocimiento para proporcionar contexto a las consultas de los usuarios.

- Es **rentable** porque estos sistemas son más económicos que el ajuste fino de un LLM

## Creación de una base de conocimiento

Nuestra aplicación se basa en nuestros datos personales, es decir, la lección sobre redes neuronales del programa AI for Beginners.

### Bases de datos vectoriales

Una base de datos vectorial, a diferencia de las bases de datos tradicionales, es una base de datos especializada diseñada para almacenar, gestionar y buscar vectores de embeddings. Almacena representaciones numéricas de documentos. Convertir los datos en embeddings numéricos facilita que nuestro sistema de IA los comprenda y procese.

Como los LLM tienen un límite en el número de tokens de entrada, dividimos los documentos en fragmentos antes de generar sus embeddings. Cuando un usuario hace una pregunta, los embeddings más similares a la consulta permiten identificar los fragmentos de texto relevantes, que se devuelven con la instrucción. La fragmentación también reduce el número de tokens que se pasan al LLM y, por tanto, puede reducir los costes.

Algunas bases de datos vectoriales populares son Azure Cosmos DB, Clarifyai, Pinecone, Chromadb, ScaNN, Qdrant y DeepLake. Puedes crear un modelo de Azure Cosmos DB con Azure CLI mediante el siguiente comando:

```bash
az login
az group create -n <resource-group-name> -l <location>
az cosmosdb create -n <cosmos-db-name> -r <resource-group-name>
az cosmosdb list-keys -n <cosmos-db-name> -g <resource-group-name>
```

### Del texto a los embeddings

Antes de almacenar nuestros datos en la base de datos, tendremos que convertirlos en embeddings vectoriales. Si trabajas con documentos grandes o textos largos, puedes dividirlos en fragmentos según las consultas que esperas recibir. La fragmentación puede hacerse a nivel de oración o de párrafo. Como la fragmentación obtiene significado de las palabras circundantes, puedes añadir más contexto a un fragmento, por ejemplo, incluyendo el título del documento o parte del texto anterior o posterior al fragmento. Puedes fragmentar los datos de la siguiente manera:

```python
def split_text(text, max_length, min_length):
    words = text.split()
    chunks = []
    current_chunk = []

    for word in words:
        current_chunk.append(word)
        if len(' '.join(current_chunk)) < max_length and len(' '.join(current_chunk)) > min_length:
            chunks.append(' '.join(current_chunk))
            current_chunk = []

    # If the last chunk didn't reach the minimum length, add it anyway
    if current_chunk:
        chunks.append(' '.join(current_chunk))

    return chunks
```

Una vez fragmentado el texto, podemos convertirlo en embeddings mediante distintos modelos. Algunos de los modelos que puedes usar son word2vec, ada-002 de OpenAI, Azure Computer Vision y muchos más. La elección del modelo dependerá de los idiomas que utilices, el tipo de contenido codificado (texto/imágenes/audio), el tamaño de entrada que puede codificar y la longitud del embedding de salida.

Un ejemplo de texto convertido en embedding con el modelo `text-embedding-ada-002` de OpenAI es:
![un embedding de la palabra cat](../../../translated_images/es/cat.74cbd7946bc9ca38.webp?WT.mc_id=academic-105485-koreyst)

## Recuperación y búsqueda vectorial

Cuando un usuario hace una pregunta, el recuperador la transforma en un vector mediante el codificador de consultas y después busca en nuestro índice de búsqueda de documentos los vectores relevantes relacionados con la entrada. Una vez hecho esto, convierte tanto el vector de entrada como los vectores de documentos en texto y lo pasa al LLM.

### Recuperación

La recuperación ocurre cuando el sistema intenta encontrar rápidamente en el índice los documentos que cumplen los criterios de búsqueda. El objetivo del recuperador es obtener documentos que se utilizarán para proporcionar contexto y fundamentar el LLM en tus datos.

Existen varias formas de realizar búsquedas en nuestra base de datos, como:

- **Búsqueda por palabras clave** - se utiliza para búsquedas de texto

- **Búsqueda vectorial** - convierte documentos de texto en representaciones vectoriales mediante modelos de embeddings, lo que permite una **búsqueda semántica** utilizando el significado de las palabras. La recuperación se realiza consultando los documentos cuyas representaciones vectoriales son más próximas a la pregunta del usuario.

- **Búsqueda híbrida** - una combinación de búsqueda por palabras clave y búsqueda vectorial.

Un desafío de la recuperación surge cuando no hay una respuesta similar a la consulta en la base de datos: el sistema devolverá la mejor información que pueda obtener. Sin embargo, puedes utilizar estrategias como establecer una distancia máxima de relevancia o emplear una búsqueda híbrida que combine palabras clave y búsqueda vectorial. En esta lección utilizaremos la búsqueda híbrida, una combinación de búsqueda vectorial y por palabras clave. Almacenaremos nuestros datos en un dataframe con columnas que contendrán tanto los fragmentos como los embeddings.

### Similitud vectorial

El recuperador buscará en la base de conocimiento embeddings que estén próximos entre sí —los vecinos más cercanos—, ya que representan textos similares. En este escenario, cuando un usuario envía una consulta, primero se convierte en un embedding y luego se compara con embeddings similares. La medida más común para comparar la similitud vectorial es la similitud del coseno, que se basa en el ángulo entre dos vectores.

Otras métricas que podemos utilizar para medir la similitud incluyen la distancia euclidiana, que es la línea recta entre los extremos de los vectores, y el producto escalar, que mide la suma de los productos de los elementos correspondientes de dos vectores.

### Índice de búsqueda

Para realizar la recuperación, tendremos que crear un índice de búsqueda para nuestra base de conocimiento antes de efectuar búsquedas. Un índice almacenará nuestros embeddings y podrá recuperar rápidamente los fragmentos más similares incluso en una base de datos grande. Podemos crear nuestro índice localmente mediante:

```python
from sklearn.neighbors import NearestNeighbors

embeddings = flattened_df['embeddings'].to_list()

# Create the search index
nbrs = NearestNeighbors(n_neighbors=5, algorithm='ball_tree').fit(embeddings)

# To query the index, you can use the kneighbors method
distances, indices = nbrs.kneighbors(embeddings)
```

### Reordenación

Una vez que hayas consultado la base de datos, puede que necesites ordenar los resultados comenzando por los más relevantes. Un LLM de reordenación utiliza aprendizaje automático para mejorar la relevancia de los resultados de búsqueda, ordenándolos del más relevante al menos relevante. Con Azure AI Search, la reordenación se realiza automáticamente mediante un reordenador semántico. Un ejemplo de cómo funciona la reordenación utilizando los vecinos más cercanos:

```python
# Find the most similar documents
distances, indices = nbrs.kneighbors([query_vector])

# Print the three most similar documents with their distance to the question
for distance, index in zip(distances[0][:3], indices[0][:3]):
    print(flattened_df['chunks'].iloc[index])
    print(flattened_df['path'].iloc[index])
    print(distance)
```

### Ejercicio opcional: rechazar preguntas sin pasajes que las respalden

El índice anterior utiliza la distancia euclidiana predeterminada: **las distancias más pequeñas son mejores**. `kneighbors` sigue devolviendo los pasajes más cercanos incluso cuando ninguno responde a la pregunta. Prueba a establecer una distancia máxima antes de utilizar esos pasajes:

1. Crea un conjunto de calibración etiquetado con varias preguntas que puedan responderse con los datos de la lección, como «¿Qué tipo de clasificación realiza un perceptrón?» y «¿Qué frameworks de redes neuronales se analizan?», y varias preguntas que deliberadamente no tengan respaldo, como «¿Cuál es la capital de Japón?» y «¿Cómo horneo pan de masa madre?». Comprueba los pasajes de origen para confirmar las etiquetas.
2. Convierte cada pregunta en un embedding con `create_embeddings`, consulta `nbrs.kneighbors([query_vector])`y registra la distancia más cercana (`distances[0][0]`) junto a su etiqueta. Compara las distancias y elige un máximo a partir de estos ejemplos etiquetados; puede haber solapamiento, así que ten en cuenta tanto las preguntas con respaldo rechazadas como las preguntas sin respaldo aceptadas.
3. Prueba el máximo elegido con otras preguntas con y sin respaldo que no se hayan utilizado para la calibración. Inspecciona los pasajes recuperados y compara las decisiones con las etiquetas. Si los resultados son deficientes, revisa el conjunto de calibración y evalúa de nuevo con otras preguntas reservadas para la prueba.
4. Como ampliación del chatbot que aparece a continuación, asocia cada distancia devuelta con su índice e incluye únicamente los fragmentos cuya distancia sea **menor o igual que** el máximo establecido. Si ningún fragmento cumple el criterio, devuelve un mensaje como «No hay pruebas suficientes en los documentos proporcionados para responder a esta pregunta» antes de llamar al modelo. En caso contrario, utiliza como contexto únicamente los fragmentos que cumplan el criterio.

La distancia es una heurística, no una prueba de que un pasaje responda a una pregunta. Vuelve a calibrar el máximo si cambian el corpus o los embeddings; no reutilices un umbral de otra métrica de distancia o similitud.

## Unir todas las piezas

El último paso es añadir nuestro LLM para poder obtener respuestas fundamentadas en nuestros datos. Podemos implementarlo de la siguiente manera:

```python
user_input = "what is a perceptron?"

def chatbot(user_input):
    # Convert the question to a query vector
    query_vector = create_embeddings(user_input)

    # Find the most similar documents
    distances, indices = nbrs.kneighbors([query_vector])

    # add documents to query  to provide context
    history = []
    for index in indices[0]:
        history.append(flattened_df['chunks'].iloc[index])

    # combine the history and the user input
    history.append(user_input)

    # create a message object
    messages=[
        {"role": "system", "content": "You are an AI assistant that helps with AI questions."},
        {"role": "user", "content": "\n\n".join(history) }
    ]

    # use the Responses API to generate a response
    response = client.responses.create(
        model="gpt-6-luna",
        max_output_tokens=800,
        reasoning={"effort": "none"},
        input=messages,
        store=False,
    )

    return response.output_text

chatbot(user_input)
```

## Evaluación de nuestra aplicación

### Métricas de evaluación

- Calidad de las respuestas proporcionadas: garantizar que suenen naturales, fluidas y humanas

- Fundamentación en los datos: evaluar si la respuesta proviene de los documentos proporcionados

- Relevancia: evaluar si la respuesta corresponde a la pregunta formulada y está relacionada con ella

- Fluidez: comprobar si la respuesta tiene sentido gramaticalmente

## Casos de uso de RAG (generación aumentada por recuperación) y bases de datos vectoriales

Existen muchos casos de uso en los que RAG puede mejorar tu aplicación, como:

- Preguntas y respuestas: fundamentar un chat en los datos de tu empresa para que los empleados puedan hacer preguntas.

- Sistemas de recomendación: puedes crear un sistema que identifique los valores más similares, por ejemplo, películas, restaurantes y muchos otros.

- Servicios de chatbot: puedes almacenar el historial del chat y personalizar la conversación en función de los datos del usuario.

- Búsqueda de imágenes basada en embeddings vectoriales, útil para el reconocimiento de imágenes y la detección de anomalías.

## Resumen

Esta lección abordó los fundamentos de RAG, desde la incorporación de datos a tu aplicación hasta el procesamiento de una consulta y la generación de una respuesta. Frameworks como Semantic Kernel y LangChain pueden ayudar a organizar los flujos de recuperación. Si tu aplicación necesita un agente que elija cuándo recuperar información o llamar a otras herramientas, continúa con [Lección 17: Creación de agentes de IA](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst), que utiliza Microsoft Agent Framework y Microsoft Foundry.

## Ejercicio

Para seguir aprendiendo sobre la generación aumentada por recuperación (RAG) puedes hacer lo siguiente:

- Crear una interfaz para la aplicación utilizando el framework que prefieras

- Utilizar un framework, ya sea LangChain o Semantic Kernel, y volver a crear tu aplicación.

Enhorabuena por completar la lección 👏.

## El aprendizaje no termina aquí, continúa el camino

Después de completar esta lección, consulta nuestra [colección de aprendizaje sobre IA generativa](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) para seguir mejorando tus conocimientos de IA generativa!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->