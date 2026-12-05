# Integración con llamadas a funciones

[![Integración con llamadas a funciones](../../../translated_images/es/11-lesson-banner.d78860d3e1f041e2.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/DgUdCLX8qYQ?si=f1ouQU5HQx6F8Gl2)

Has aprendido bastante hasta ahora en las lecciones anteriores. Sin embargo, podemos mejorar aún más. Algunas cosas que podemos abordar son cómo obtener un formato de respuesta más consistente para facilitar el trabajo con la respuesta en etapas posteriores. Además, podríamos querer añadir datos de otras fuentes para enriquecer aún más nuestra aplicación.

Los problemas mencionados anteriormente son los que este capítulo busca abordar.

## Introducción

Esta lección cubrirá:

- Explicar qué es la llamada a funciones y sus casos de uso.
- Crear una llamada a función usando Azure OpenAI.
- Cómo integrar una llamada a función en una aplicación.

## Objetivos de aprendizaje

Al finalizar esta lección, podrás:

- Explicar el propósito de usar llamadas a funciones.
- Configurar la llamada a función usando el servicio Azure OpenAI.
- Diseñar llamadas a funciones efectivas para el caso de uso de tu aplicación.

## Escenario: Mejorar nuestro chatbot con funciones

Para esta lección, queremos construir una función para nuestra startup educativa que permita a los usuarios usar un chatbot para encontrar cursos técnicos. Recomendaremos cursos que se ajusten a su nivel de habilidad, rol actual y tecnología de interés.

Para completar este escenario, usaremos una combinación de:

- `Azure OpenAI` para crear una experiencia de chat para el usuario.
- `Microsoft Learn Catalog API` para ayudar a los usuarios a encontrar cursos basados en la solicitud del usuario.
- `Function Calling` para tomar la consulta del usuario y enviarla a una función para realizar la solicitud API.

Para comenzar, veamos por qué querríamos usar llamadas a funciones en primer lugar:

## Por qué usar llamadas a funciones

Antes de las llamadas a funciones, las respuestas de un LLM eran no estructuradas e inconsistentes. Los desarrolladores debían escribir código complejo para validar y manejar cada variación de una respuesta. Los usuarios no podían obtener respuestas como “¿Cuál es el clima actual en Estocolmo?”. Esto es porque los modelos estaban limitados al tiempo en el que se entrenaron los datos.

La llamada a funciones es una característica del Servicio Azure OpenAI para superar las siguientes limitaciones:

- **Formato de respuesta consistente**. Si podemos controlar mejor el formato de la respuesta, podemos integrar más fácilmente la respuesta hacia otros sistemas.
- **Datos externos**. Capacidad de usar datos de otras fuentes de una aplicación en un contexto de chat.

## Ilustrando el problema a través de un escenario

> Recomendamos usar el [notebook incluido](./python/aoai-assignment.ipynb?WT.mc_id=academic-105485-koreyst) si quieres ejecutar el escenario siguiente. También puedes sólo leerlo mientras tratamos de ilustrar un problema donde las funciones pueden ayudar a resolverlo.

Veamos un ejemplo que ilustra el problema del formato de la respuesta:

Digamos que queremos crear una base de datos de datos de estudiantes para poder sugerirles el curso correcto. A continuación tenemos dos descripciones de estudiantes que son muy similares en los datos que contienen.

1. Crea una conexión a nuestro recurso Azure OpenAI:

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

   A continuación hay un código Python para configurar nuestra conexión a Azure OpenAI. Porque usamos el endpoint v1, solo necesitamos configurar `api_key` y `base_url` (no se requiere `api_version`).

1. Creando dos descripciones de estudiantes usando las variables `student_1_description` y `student_2_description`.

   ```python
   student_1_description="Emily Johnson is a sophomore majoring in computer science at Duke University. She has a 3.7 GPA. Emily is an active member of the university's Chess Club and Debate Team. She hopes to pursue a career in software engineering after graduating."

   student_2_description = "Michael Lee is a sophomore majoring in computer science at Stanford University. He has a 3.8 GPA. Michael is known for his programming skills and is an active member of the university's Robotics Club. He hopes to pursue a career in artificial intelligence after finishing his studies."
   ```

   Queremos enviar las descripciones anteriores a un LLM para analizar los datos. Estos datos pueden usarse más tarde en nuestra aplicación y enviarse a una API o almacenarse en una base de datos.

1. Creamos dos prompts idénticos donde indicamos al LLM qué información nos interesa:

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

   Los prompts anteriores indican al LLM que extraiga información y devuelva la respuesta en formato JSON.

1. Después de configurar los prompts y la conexión a Azure OpenAI, ahora enviaremos los prompts al LLM usando `client.responses.create`. Guardamos el prompt en la variable `input` y asignamos el rol a `user`. Esto es para simular un mensaje de un usuario escribiéndose a un chatbot.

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

Ahora podemos enviar ambas solicitudes al LLM y examinar la respuesta que recibimos encontrándola así `openai_response1.output_text`.

1. Por último, podemos convertir la respuesta a formato JSON llamando `json.loads`:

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

   Aunque los prompts son iguales y las descripciones similares, vemos valores de la propiedad `Grades` formateados de manera diferente, ya que a veces podemos obtener el formato `3.7` o `3.7 GPA` por ejemplo.

   Este resultado se debe a que el LLM toma datos no estructurados en forma del prompt escrito y devuelve también datos no estructurados. Necesitamos tener un formato estructurado para saber qué esperar cuando almacenamos o usamos estos datos.

¿Entonces cómo resolvemos el problema del formato? Usando llamadas a funciones, podemos asegurarnos de recibir datos estructurados de vuelta. Cuando usamos llamadas a funciones, el LLM no llama ni ejecuta realmente funciones. En su lugar, creamos una estructura para que el LLM siga en sus respuestas. Luego usamos esas respuestas estructuradas para saber qué función ejecutar en nuestras aplicaciones.

![flujo de función](../../../translated_images/es/Function-Flow.083875364af4f4bb.webp?WT.mc_id=academic-105485-koreyst)

Podemos entonces tomar lo que retorna la función y enviarlo de vuelta al LLM. El LLM responderá usando lenguaje natural para contestar la consulta del usuario.

## Casos de uso para llamadas a funciones

Hay muchos casos de uso diferentes donde las llamadas a funciones pueden mejorar tu aplicación, como:

- **Llamar herramientas externas**. Los chatbots son excelentes para proporcionar respuestas a preguntas de los usuarios. Al usar llamadas a funciones, los chatbots pueden usar mensajes de los usuarios para completar ciertas tareas. Por ejemplo, un estudiante puede pedirle al chatbot que "Envíe un correo a mi instructor diciendo que necesito más ayuda con esta materia". Esto puede hacer una llamada a función a `send_email(to: string, body: string)`

- **Crear consultas API o a bases de datos**. Los usuarios pueden encontrar información usando lenguaje natural que se convierte en una consulta formateada o una petición API. Un ejemplo es un profesor que solicita "¿Quiénes son los estudiantes que completaron la última tarea?" lo cual podría llamar a una función llamada `get_completed(student_name: string, assignment: int, current_status: string)`

- **Crear datos estructurados**. Los usuarios pueden tomar un bloque de texto o CSV y usar el LLM para extraer información importante. Por ejemplo, un estudiante puede convertir un artículo de Wikipedia sobre acuerdos de paz para crear tarjetas didácticas AI. Esto se puede hacer usando una función llamada `get_important_facts(agreement_name: string, date_signed: string, parties_involved: list)`

## Creando tu primera llamada a función

El proceso de crear una llamada a función incluye 3 pasos principales:

1. **Llamar** a la API de respuestas con una lista de tus funciones (herramientas) y un mensaje de usuario.
2. **Leer** la respuesta del modelo para realizar una acción, es decir, ejecutar una función o llamada API.
3. **Hacer** otra llamada a la API de respuestas con la respuesta de tu función para usar esa información para crear una respuesta al usuario.

![Flujo LLM](../../../translated_images/es/LLM-Flow.3285ed8caf4796d7.webp?WT.mc_id=academic-105485-koreyst)

### Paso 1 - creando mensajes

El primer paso es crear un mensaje de usuario. Esto puede asignarse dinámicamente tomando el valor de una entrada de texto o puedes asignar un valor aquí. Si es la primera vez que trabajas con la API de respuestas, necesitamos definir el `role` y el `content` del mensaje.

El `role` puede ser `system` (creando reglas), `assistant` (el modelo) o `user` (el usuario final). Para llamada a funciones, asignaremos esto como `user` y una pregunta de ejemplo.

```python
messages= [ {"role": "user", "content": "Find me a good course for a beginner student to learn Azure."} ]
```

Al asignar diferentes roles, queda claro para el LLM si es el sistema quien dice algo o el usuario, lo que ayuda a construir un historial de conversación sobre el cual el LLM puede basarse.

### Paso 2 - creando funciones

A continuación definiremos una función y los parámetros de esa función. Usaremos sólo una función aquí llamada `search_courses` pero puedes crear múltiples funciones.

> **Importante**: Las funciones se incluyen en el mensaje del sistema al LLM y se contarán dentro de la cantidad de tokens disponibles que tengas.

Abajo, creamos las funciones como un arreglo de ítems. Cada ítem es una herramienta en el formato plano de la API de respuestas, con propiedades `type`, `name`, `description` y `parameters`:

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

Describamos cada instancia de función con más detalle a continuación:

- `name` - El nombre de la función que queremos que sea llamada.
- `description` - Esta es la descripción de cómo funciona la función. Aquí es importante ser específico y claro.
- `parameters` - Una lista de valores y formato que quieres que el modelo produzca en su respuesta. El arreglo de parámetros consiste en ítems donde cada ítem tiene las siguientes propiedades:
  1.  `type` - El tipo de dato donde se almacenarán las propiedades.
  1.  `properties` - Listado de valores específicos que el modelo usará para su respuesta.
      1. `name` - La clave es el nombre de la propiedad que usará el modelo en su respuesta formateada, por ejemplo, `product`.
      1. `type` - El tipo de dato de esta propiedad, por ejemplo, `string`.
      1. `description` - Descripción de la propiedad específica.

También hay una propiedad opcional `required` - propiedad requerida para que la llamada a función se complete.

### Paso 3 - Haciendo la llamada a la función

Después de definir una función, ahora necesitamos incluirla en la llamada a la API de respuestas. Lo hacemos añadiendo `tools` a la solicitud. En este caso `tools=functions`.

También hay una opción para establecer `tool_choice` a `auto`. Esto significa que dejaremos que el LLM decida qué función debe llamarse basado en el mensaje del usuario en lugar de asignarla nosotros mismos.

Abajo hay un código donde llamamos `client.responses.create`, observa cómo configuramos `tools=functions` y `tool_choice="auto"` dándole al LLM la opción de llamar a las funciones que le proveemos:

```python
response = client.responses.create(model=deployment,
                                        input=messages,
                                        tools=functions,
                                        tool_choice="auto",
                                        store=False)

print(response.output)
```

La respuesta que regresa ahora incluye un ítem `function_call` en `response.output` que luce así:

```json
{
  "type": "function_call",
  "name": "search_courses",
  "call_id": "call_abc123",
  "arguments": "{\n  \"role\": \"student\",\n  \"product\": \"Azure\",\n  \"level\": \"beginner\"\n}"
}
```

Aquí vemos cómo la función `search_courses` fue llamada y con qué argumentos, listados en la propiedad `arguments` en la respuesta JSON.

La conclusión es que el LLM pudo encontrar los datos para ajustar los argumentos de la función ya que los estaba extrayendo del valor proporcionado al parámetro `input` en la llamada a la API de respuestas. A continuación hay un recordatorio del valor `messages`:

```python
messages= [ {"role": "user", "content": "Find me a good course for a beginner student to learn Azure."} ]
```

Como puede verse, `student`, `Azure` y `beginner` fueron extraídos de `messages` y usados como entrada para la función. Usar funciones de esta manera es una excelente forma de extraer información de un prompt pero también para proporcionar estructura al LLM y tener funcionalidades reutilizables.

A continuación, necesitamos ver cómo usar esto en nuestra aplicación.

## Integrando llamadas a funciones en una aplicación

Después de probar la respuesta formateada del LLM, ahora podemos integrar esto en una aplicación.

### Gestionando el flujo

Para integrar esto en nuestra aplicación, sigamos los siguientes pasos:

1. Primero, hagamos la llamada a los servicios OpenAI y extraigamos los ítems de llamada a función de la respuesta `output`.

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

   Observa cómo ahora creamos una función Python real que mapea a los nombres de función introducidos en la variable `functions`. También hacemos llamadas API externas reales para obtener los datos que necesitamos. En este caso, usamos la API Microsoft Learn para buscar módulos de entrenamiento.

Ok, hemos creado variables `functions` y una función Python correspondiente, ¿cómo indicamos al LLM cómo mapear estos dos para que nuestra función Python sea llamada?

1. Para saber si necesitamos llamar a una función Python, debemos mirar la respuesta del LLM y ver si un ítem `function_call` forma parte de ella y llamar la función indicada. Aquí está cómo hacer esta comprobación:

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

   Estas tres líneas aseguran que extraemos el nombre de la función, los argumentos y hacemos la llamada:

   ```python
   function_to_call = available_functions[function_name]

   function_args = json.loads(tool_call.arguments)
   function_response = function_to_call(**function_args)
   ```

   Abajo está la salida de ejecutar nuestro código:

   **Salida**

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

1. Ahora enviaremos el mensaje actualizado, `messages` al LLM para recibir una respuesta en lenguaje natural en lugar de una respuesta JSON formateada de API.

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

   **Salida**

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

Para continuar tu aprendizaje sobre Azure OpenAI Function Calling puedes crear:

- Más parámetros de la función que puedan ayudar a los estudiantes a encontrar más cursos.
- Crear otra llamada a función que tome más información del estudiante como su idioma nativo.
- Crear manejo de errores cuando la llamada a la función y/o la llamada a la API no devuelvan cursos adecuados.

Pista: Sigue la página de [Documentación de referencia de la API de aprendizaje](https://learn.microsoft.com/training/support/catalog-api-developer-reference?WT.mc_id=academic-105485-koreyst) para ver cómo y dónde está disponible esta información.

## ¡Gran trabajo! Continúa el viaje

Después de completar esta lección, revisa nuestra [colección de aprendizaje de IA generativa](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) para seguir mejorando tus conocimientos en IA generativa.

Dirígete a la Lección 12, donde veremos cómo [diseñar UX para aplicaciones de IA](../12-designing-ux-for-ai-applications/README.md?WT.mc_id=academic-105485-koreyst).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->