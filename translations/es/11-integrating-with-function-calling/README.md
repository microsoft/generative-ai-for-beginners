# Integración con llamadas a funciones

[![Integración con llamadas a funciones](../../../translated_images/es/11-lesson-banner.d78860d3e1f041e2.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/DgUdCLX8qYQ?si=f1ouQU5HQx6F8Gl2)

Hasta ahora has aprendido bastante en las lecciones anteriores. Sin embargo, podemos mejorar aún más. Algunos aspectos que podemos abordar son cómo obtener un formato de respuesta más coherente para facilitar el trabajo posterior con ella. También podríamos querer añadir datos de otras fuentes para enriquecer aún más nuestra aplicación.

Este capítulo busca abordar los problemas mencionados anteriormente.

## Introducción

En esta lección veremos lo siguiente:

- Explicar qué son las llamadas a funciones y cuáles son sus casos de uso.
- Crear una llamada a función con Azure OpenAI.
- Integrar una llamada a función en una aplicación.

## Objetivos de aprendizaje

Al final de esta lección, podrás:

- Explicar el propósito de usar llamadas a funciones.
- Configurar una llamada a función mediante el servicio Azure OpenAI.
- Diseñar llamadas a funciones eficaces para el caso de uso de tu aplicación.

## Escenario: mejorar nuestro chatbot con funciones

En esta lección, queremos crear una función para nuestra startup educativa que permita a los usuarios usar un chatbot para encontrar cursos técnicos. Recomendaremos cursos que se ajusten a su nivel de conocimientos, puesto actual y tecnologías de interés.

Para completar este escenario, usaremos una combinación de:

- `Azure OpenAI` para crear una experiencia de chat para el usuario.
- `Microsoft Learn Catalog API` para ayudar a los usuarios a encontrar cursos según su solicitud.
- `Function Calling` para tomar la consulta del usuario y enviarla a una función que realice la solicitud a la API.

Para empezar, veamos por qué querríamos usar llamadas a funciones:

## Por qué usar llamadas a funciones

Antes de las llamadas a funciones, las respuestas de un LLM no tenían una estructura definida y eran incoherentes. Los desarrolladores tenían que escribir código de validación complejo para asegurarse de poder manejar cada variante de una respuesta. Los usuarios no podían obtener respuestas a preguntas como «¿Cuál es el tiempo actual en Estocolmo?». Esto se debe a que los modelos estaban limitados al período en el que se entrenaron con los datos.

Las llamadas a funciones son una característica del servicio Azure OpenAI que permite superar las siguientes limitaciones:

- **Formato de respuesta coherente**. Si podemos controlar mejor el formato de la respuesta, podremos integrarla más fácilmente en otros sistemas.
- **Datos externos**. Posibilidad de usar datos de otras fuentes de una aplicación en un contexto de chat.

## Ilustración del problema mediante un escenario

> Te recomendamos usar el [cuaderno incluido](./python/aoai-assignment.ipynb?WT.mc_id=academic-105485-koreyst) si quieres ejecutar el escenario siguiente. También puedes limitarte a leer mientras ilustramos un problema que las funciones pueden ayudar a resolver.

Veamos el ejemplo que ilustra el problema del formato de respuesta:

Supongamos que queremos crear una base de datos de estudiantes para poder sugerirles el curso adecuado. A continuación, tenemos dos descripciones de estudiantes con datos muy similares.

1. Crea una conexión con nuestro recurso de Azure OpenAI:

   ```python
   import os
   import json
   from openai import OpenAI
   from dotenv import load_dotenv
   load_dotenv()

   # The Responses API is served from the Azure OpenAI (Microsoft Foundry) v1
   # endpoint, so we point the OpenAI client at <your-endpoint>/openai/v1/.
   endpoint = os.environ['AZURE_OPENAI_ENDPOINT']
   client = OpenAI(
   api_key=os.environ['AZURE_OPENAI_API_KEY'],
   base_url=f"{endpoint.rstrip('/')}/openai/v1/",
   )

   deployment=os.environ['AZURE_OPENAI_DEPLOYMENT']
   ```

   A continuación, se muestra código Python para configurar nuestra conexión con Azure OpenAI. Como usamos el punto de conexión v1, solo tenemos que establecer el `api_key` y `base_url` (no `api_version` es necesario).

1. Crear dos descripciones de estudiantes mediante variables `student_1_description` y `student_2_description`.

   ```python
   student_1_description="Emily Johnson is a sophomore majoring in computer science at Duke University. She has a 3.7 GPA. Emily is an active member of the university's Chess Club and Debate Team. She hopes to pursue a career in software engineering after graduating."

   student_2_description = "Michael Lee is a sophomore majoring in computer science at Stanford University. He has a 3.8 GPA. Michael is known for his programming skills and is an active member of the university's Robotics Club. He hopes to pursue a career in artificial intelligence after finishing his studies."
   ```

   Queremos enviar las descripciones de los estudiantes anteriores a un LLM para que analice los datos. Estos datos se podrán usar más adelante en nuestra aplicación y enviar a una API o almacenar en una base de datos.

1. Creemos dos indicaciones idénticas en las que le indiquemos al LLM qué información nos interesa:

   ```python
   prompt1 = f'''
   Please extract the following information from the given text and return it as a JSON object:

   name
   major
   school
   grades
   club

   This is the body of text to extract the information from:
   {student_1_description}
   '''

   prompt2 = f'''
   Please extract the following information from the given text and return it as a JSON object:

   name
   major
   school
   grades
   club

   This is the body of text to extract the information from:
   {student_2_description}
   '''
   ```

   Las indicaciones anteriores le indican al LLM que extraiga información y devuelva la respuesta en formato JSON.

1. Después de configurar las indicaciones y la conexión con Azure OpenAI, ahora enviaremos las indicaciones al LLM usando `client.responses.create`. Guardamos la indicación en la `input` variable y asignamos el rol de `user`. Esto sirve para imitar el envío de un mensaje de un usuario a un chatbot.

   ```python
   # response from prompt one
   openai_response1 = client.responses.create(
   model=deployment,
   input = [{'role': 'user', 'content': prompt1}],
   store=False,
   )
   openai_response1.output_text

   # response from prompt two
   openai_response2 = client.responses.create(
   model=deployment,
   input = [{'role': 'user', 'content': prompt2}],
   store=False,
   )
   openai_response2.output_text
   ```

Ahora podemos enviar ambas solicitudes al LLM y examinar la respuesta que recibimos buscándola de la siguiente manera `openai_response1.output_text`.

1. Por último, podemos convertir la respuesta al formato JSON llamando a `json.loads`:

   ```python
   # Loading the response as a JSON object
   json_response1 = json.loads(openai_response1.output_text)
   json_response1
   ```

   Respuesta 1:

   ```json
   {
     "name": "Emily Johnson",
     "major": "computer science",
     "school": "Duke University",
     "grades": "3.7",
     "club": "Chess Club"
   }
   ```

   Respuesta 2:

   ```json
   {
     "name": "Michael Lee",
     "major": "computer science",
     "school": "Stanford University",
     "grades": "3.8 GPA",
     "club": "Robotics Club"
   }
   ```

   Aunque las indicaciones son iguales y las descripciones son similares, vemos que los valores de la propiedad `Grades` tienen formatos diferentes, ya que a veces podemos obtener el formato `3.7` o `3.7 GPA` por ejemplo.

   El resultado se debe a que el LLM recibe datos sin estructura en forma de la indicación escrita y también devuelve datos sin estructura. Necesitamos un formato estructurado para saber qué esperar al almacenar o usar estos datos

Entonces, ¿cómo resolvemos el problema del formato? Con las llamadas a funciones, podemos asegurarnos de recibir datos estructurados. Al usar llamadas a funciones, el LLM no llama ni ejecuta ninguna función. En su lugar, creamos una estructura que el LLM debe seguir al responder. Después usamos esas respuestas estructuradas para saber qué función ejecutar en nuestras aplicaciones.

![flujo de funciones](../../../translated_images/es/Function-Flow.083875364af4f4bb.webp?WT.mc_id=academic-105485-koreyst)

Luego podemos tomar lo que devuelve la función y enviarlo de vuelta al LLM. A continuación, el LLM responderá en lenguaje natural a la consulta del usuario.

## Casos de uso de las llamadas a funciones

Hay muchos casos de uso diferentes en los que las llamadas a funciones pueden mejorar tu aplicación, por ejemplo:

- **Llamar a herramientas externas**. Los chatbots son excelentes para responder a las preguntas de los usuarios. Al usar llamadas a funciones, los chatbots pueden utilizar los mensajes de los usuarios para completar determinadas tareas. Por ejemplo, un estudiante puede pedirle al chatbot: «Envía un correo electrónico a mi instructor para decirle que necesito más ayuda con esta materia». Esto puede generar una llamada a una función para `send_email(to: string, body: string)`

- **Crear consultas a API o bases de datos**. Los usuarios pueden buscar información en lenguaje natural, que se convierte en una consulta con formato o en una solicitud a una API. Por ejemplo, un docente podría preguntar «¿Qué estudiantes completaron la última tarea?», lo que podría llamar a una función llamada `get_completed(student_name: string, assignment: int, current_status: string)`

- **Crear datos estructurados**. Los usuarios pueden tomar un bloque de texto o un archivo CSV y usar el LLM para extraer información importante. Por ejemplo, un estudiante puede convertir un artículo de Wikipedia sobre acuerdos de paz para crear tarjetas didácticas con IA. Esto se puede hacer mediante una función llamada `get_important_facts(agreement_name: string, date_signed: string, parties_involved: list)`

## Crear tu primera llamada a función

El proceso para crear una llamada a función consta de tres pasos principales:

1. **Llamar a** la API de Responses con una lista de tus funciones (herramientas) y un mensaje de usuario.
2. **Leer** la respuesta del modelo para realizar una acción, es decir, ejecutar una función o una llamada a una API.
3. **Realizar** otra llamada a la API de Responses con la respuesta de tu función para usar esa información y crear una respuesta para el usuario.

![Flujo del LLM](../../../translated_images/es/LLM-Flow.3285ed8caf4796d7.webp?WT.mc_id=academic-105485-koreyst)

### Paso 1: crear mensajes

El primer paso es crear un mensaje de usuario. Puedes asignarlo dinámicamente tomando el valor de una entrada de texto, o puedes asignar un valor aquí. Si es la primera vez que trabajas con la API de Responses, tenemos que definir el `role` y el `content` del mensaje.

El `role` puede ser `system` (crear reglas), `assistant` (para el modelo) o `user` (para el usuario final). Para las llamadas a funciones, lo asignaremos como `user` y una pregunta de ejemplo.

```python
messages= [ {"role": "user", "content": "Find me a good course for a beginner student to learn Azure."} ]
```

Al asignar distintos roles, queda claro para el LLM si quien dice algo es el sistema o el usuario, lo que ayuda a crear un historial de conversación que el LLM puede usar como contexto.

### Paso 2: crear funciones

A continuación, definiremos una función y sus parámetros. Aquí usaremos una sola función llamada `search_courses` pero puedes crear varias funciones.

> **Importante** : Las funciones se incluyen en el mensaje del sistema enviado al LLM y cuentan para el límite de tokens disponibles.

A continuación, creamos las funciones como una matriz de elementos. Cada elemento es una herramienta en el formato plano de la API de Responses, con las propiedades `type`, `name`, `description` y `parameters`:

```python
functions = [
   {
      "type":"function",
      "name":"search_courses",
      "description":"Retrieves courses from the search index based on the parameters provided",
      "parameters":{
         "type":"object",
         "properties":{
            "role":{
               "type":"string",
               "description":"The role of the learner (i.e. developer, data scientist, student, etc.)"
            },
            "product":{
               "type":"string",
               "description":"The product that the lesson is covering (i.e. Azure, Power BI, etc.)"
            },
            "level":{
               "type":"string",
               "description":"The level of experience the learner has prior to taking the course (i.e. beginner, intermediate, advanced)"
            }
         },
         "required":[
            "role"
         ]
      }
   }
]
```

Veamos con más detalle cada instancia de función:

- `name` - El nombre de la función que queremos que se llame.
- `description` - Es la descripción de cómo funciona la función. En este caso, es importante ser específico y claro.
- `parameters` - Una lista de valores y formatos que quieres que el modelo genere en su respuesta. La matriz de parámetros consta de elementos que tienen las siguientes propiedades:
  1.  `type` - El tipo de datos en que se almacenarán las propiedades.
  1.  `properties` - Lista de valores específicos que el modelo usará en su respuesta
      1. `name` - La clave es el nombre de la propiedad que el modelo usará en su respuesta con formato, por ejemplo, `product`.
      1. `type` - El tipo de datos de esta propiedad, por ejemplo, `string`.
      1. `description` - Descripción de la propiedad específica.

También hay una propiedad opcional `required` - propiedad requerida para que se complete la llamada a la función.

### Paso 3: realizar la llamada a la función

Después de definir una función, tenemos que incluirla en la llamada a la API de Responses. Lo hacemos añadiendo `tools` a la solicitud. En este caso, `tools=functions`.

También existe la opción de establecer `tool_choice` en `auto`. Esto significa que dejaremos que el LLM decida qué función se debe llamar según el mensaje del usuario, en lugar de asignarla nosotros.

A continuación, se muestra código para llamar a `client.responses.create`. Observa cómo establecemos `tools=functions` y `tool_choice="auto"` para que el LLM pueda elegir cuándo llamar a las funciones que le proporcionamos:

```python
response = client.responses.create(model=deployment,
                                        input=messages,
                                        tools=functions,
                                        tool_choice="auto",
                                        store=False)

print(response.output)
```

La respuesta que recibimos ahora incluye un elemento `function_call` en `response.output` que se ve así:

```json
{
  "type": "function_call",
  "name": "search_courses",
  "call_id": "call_abc123",
  "arguments": "{\n  \"role\": \"student\",\n  \"product\": \"Azure\",\n  \"level\": \"beginner\"\n}"
}
```

Aquí podemos ver cómo se llamó a la función `search_courses` y con qué argumentos, como se indica en la propiedad `arguments` de la respuesta JSON.

La conclusión es que el LLM pudo encontrar los datos que se ajustaban a los argumentos de la función al extraerlos del valor proporcionado al `input` parámetro de la llamada a la API de Responses. A continuación, se recuerda el valor de `messages` :

```python
messages= [ {"role": "user", "content": "Find me a good course for a beginner student to learn Azure."} ]
```

Como puedes ver, `student`, `Azure` y `beginner` se extrajo de `messages` y se estableció como entrada de la función. Usar las funciones de este modo es una excelente manera de extraer información de una indicación, así como de proporcionar estructura al LLM y disponer de funcionalidad reutilizable.

A continuación, veremos cómo podemos usar esto en nuestra aplicación.

## Integrar llamadas a funciones en una aplicación

Después de probar la respuesta con formato del LLM, ya podemos integrarla en una aplicación.

### Administrar el flujo

Para integrar esto en nuestra aplicación, sigamos estos pasos:

1. Primero, hagamos la llamada a los servicios de OpenAI y extraigamos los elementos de llamada a funciones de la respuesta `output`.

   ```python
   response_items = response.output
   tool_calls = [item for item in response_items if item.type == "function_call"]
   ```

1. Ahora definiremos la función que llamará a la API de Microsoft Learn para obtener una lista de cursos:

   ```python
   import requests

   def search_courses(role, product, level):
     url = "https://learn.microsoft.com/api/catalog/"
     params = {
        "role": role,
        "product": product,
        "level": level
     }
     response = requests.get(url, params=params)
     modules = response.json()["modules"]
     results = []
     for module in modules[:5]:
        title = module["title"]
        url = module["url"]
        results.append({"title": title, "url": url})
     return str(results)
   ```

   Observa que ahora creamos una función de Python real que corresponde a los nombres de función introducidos en la `functions` variable. También hacemos llamadas reales a API externas para obtener los datos que necesitamos. En este caso, usamos la API de Microsoft Learn para buscar módulos de formación.

Bien, hemos creado las variables `functions` y una función de Python correspondiente. ¿Cómo le indicamos al LLM que relacione ambas para que se llame a nuestra función de Python?

1. Para saber si tenemos que llamar a una función de Python, debemos revisar la respuesta del LLM y ver si contiene un elemento `function_call` y llamar a la función indicada. A continuación, se muestra cómo hacer la comprobación:

   ```python
   # Check if the model wants to call a function
   if tool_calls:
    for tool_call in tool_calls:
     print("Recommended Function call:")
     print(tool_call.name)
     print()

     # Call the function.
     function_name = tool_call.name

     available_functions = {
             "search_courses": search_courses,
     }
     function_to_call = available_functions[function_name]

     function_args = json.loads(tool_call.arguments)
     function_response = function_to_call(**function_args)

     print("Output of function call:")
     print(function_response)
     print(type(function_response))

     # Add the function call and its result back to the conversation.
     # The model's function_call item must be appended before its output.
     messages.append(tool_call)  # the assistant's function_call item
     messages.append( # the function result
         {
             "type": "function_call_output",
             "call_id": tool_call.call_id,
             "output": function_response,
         }
     )
   ```

   Estas tres líneas garantizan que extraigamos el nombre de la función y los argumentos, y que realicemos la llamada:

   ```python
   function_to_call = available_functions[function_name]

   function_args = json.loads(tool_call.arguments)
   function_response = function_to_call(**function_args)
   ```

   A continuación, se muestra el resultado de ejecutar nuestro código:

   **Resultado**

   ```Recommended Function call:
   {
     "name": "search_courses",
     "arguments": "{\n  \"role\": \"student\",\n  \"product\": \"Azure\",\n  \"level\": \"beginner\"\n}"
   }

   Output of function call:
   [{'title': 'Describe concepts of cryptography', 'url': 'https://learn.microsoft.com/training/modules/describe-concepts-of-cryptography/?
   WT.mc_id=api_CatalogApi'}, {'title': 'Introduction to audio classification with TensorFlow', 'url': 'https://learn.microsoft.com/en-
   us/training/modules/intro-audio-classification-tensorflow/?WT.mc_id=api_CatalogApi'}, {'title': 'Design a Performant Data Model in Azure SQL
   Database with Azure Data Studio', 'url': 'https://learn.microsoft.com/training/modules/design-a-data-model-with-ads/?
   WT.mc_id=api_CatalogApi'}, {'title': 'Getting started with the Microsoft Cloud Adoption Framework for Azure', 'url':
   'https://learn.microsoft.com/training/modules/cloud-adoption-framework-getting-started/?WT.mc_id=api_CatalogApi'}, {'title': 'Set up the
   Rust development environment', 'url': 'https://learn.microsoft.com/training/modules/rust-set-up-environment/?WT.mc_id=api_CatalogApi'}]
   <class 'str'>
   ```

1. Ahora enviaremos el mensaje actualizado, `messages` al LLM para recibir una respuesta en lenguaje natural en lugar de una respuesta con formato JSON de API.

   ```python
   print("Messages in next request:")
   print(messages)
   print()

   second_response = client.responses.create(
      input=messages,
      model=deployment,
      tool_choice="auto",
      tools=functions,
      store=False,
         )  # get a new response from the model where it can see the function response


   print(second_response.output_text)
   ```

   **Resultado**

   ```text
   I found some good courses for beginner students to learn Azure:

   1. [Describe concepts of cryptography](https://learn.microsoft.com/training/modules/describe-concepts-of-cryptography/?WT.mc_id=api_CatalogApi)
   2. [Introduction to audio classification with TensorFlow](https://learn.microsoft.com/training/modules/intro-audio-classification-tensorflow/?WT.mc_id=api_CatalogApi)
   3. [Design a Performant Data Model in Azure SQL Database with Azure Data Studio](https://learn.microsoft.com/training/modules/design-a-data-model-with-ads/?WT.mc_id=api_CatalogApi)
   4. [Getting started with the Microsoft Cloud Adoption Framework for Azure](https://learn.microsoft.com/training/modules/cloud-adoption-framework-getting-started/?WT.mc_id=api_CatalogApi)
   5. [Set up the Rust development environment](https://learn.microsoft.com/training/modules/rust-set-up-environment/?WT.mc_id=api_CatalogApi)

   You can click on the links to access the courses.
   ```

## Tarea

Para continuar aprendiendo sobre las llamadas a funciones de Azure OpenAI, puedes crear:

- Más parámetros de la función que podrían ayudar a los estudiantes a encontrar más cursos.
- Crea otra llamada a función que recopile más información del estudiante, como su idioma nativo
- Crea un manejo de errores cuando la llamada a la función y/o la llamada a la API no devuelvan ningún curso adecuado

Pista: Sigue la [documentación de referencia de Learn API](https://learn.microsoft.com/training/support/catalog-api-developer-reference?WT.mc_id=academic-105485-koreyst) para ver cómo y dónde están disponibles estos datos.

## ¡Buen trabajo! Continúa el recorrido

Después de completar esta lección, consulta nuestra [colección de aprendizaje de IA generativa](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) para seguir ampliando tus conocimientos sobre IA generativa!

Ve a la lección 12, donde veremos cómo [diseñar la experiencia de usuario para aplicaciones de IA](../12-designing-ux-for-ai-applications/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->