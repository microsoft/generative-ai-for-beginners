# Desarrollo con modelos Mistral 

## Introducción 

En esta lección veremos: 
- Explorar los distintos modelos Mistral 
- Comprender los casos de uso y las situaciones de cada modelo 
- Explorar ejemplos de código que muestran las características únicas de cada modelo. 

## Los modelos Mistral 

En esta lección, exploraremos 3 modelos Mistral diferentes: 
**Mistral Large**, **Mistral Small** y **Mistral Nemo**. 

Los ejercicios alojados de Mistral que aparecen a continuación necesitan una actualización de su ciclo de vida antes de poder usarse durante el período de revisión de seis meses. Según la comprobación del **11 de diciembre de 2026**, `Mistral-Large-3` está en vista previa y no tiene una fecha de retirada publicada, y `mistral-small-2503` ya está obsoleto y se retirará el **15 de febrero de 2027**. Consulta la [revisión del ciclo de vida del proveedor](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review) antes de implementarlo.

Las opciones de modelos de generación no cambian hasta que se verifique que un reemplazo compatible de Mistral funciona. El reemplazo Small sugerido, `mistralai-mistral-small-4-119b-2603`, usa computación administrada. La [guía de computación administrada](https://learn.microsoft.com/azure/foundry/how-to/deploy-models-managed?WT.mc_id=academic-105485-koreyst) documenta el mismo `/openai/v1/` formato de solicitud, pero las solicitudes deben usar un **nombre de implementación**, en lugar del ID del modelo del catálogo. Que la API compartida tenga el mismo formato no demuestra el comportamiento de muestreo ni la compatibilidad de este modelo en particular hasta el **11 de junio de 2027**.

Para desbloquear el ejercicio alojado, un responsable debe obtener la aprobación de una versión de modelo Mistral/y una plantilla de entorno de ejecución, cuota de aceleradores de computación administrada, un presupuesto de inferencia y pruebas del ciclo de vida para esa ruta de alojamiento. La computación administrada factura los aceleradores asignados y tiene responsabilidades de filtrado de contenido distintas de las de la oferta alojada actual; no la aprovisiones solo para que funcione el nombre del modelo antiguo. `mistral-large-4-latest` también está en vista previa según el calendario consultado, por lo que no es una alternativa documentada para seis meses. Los ejercicios de tokenizador NeMo local/Large son independientes: la retirada de una oferta alojada no implica la retirada de los archivos de tokenizador descargados.

El catálogo de Foundry Local incluye `mistral-nemo-12b-instruct`. El 11 de diciembre de 2026,
descargamos su variante para CPU, `mistral-nemo-12b-instruct-generic-cpu:1` (de aproximadamente
7 GB), y la probamos con Foundry Local CLI 0.14.0 y el paquete de entorno de ejecución 2.4.1. Respondió a una solicitud breve y tradujo una frase al español. Una solicitud que
ofrecía al modelo una herramienta de función falló con un error del servidor, así que no dependas
de las llamadas a herramientas locales con esta variante en esa versión. Estas comprobaciones breves no
validan la comparación entre Large
y Small/ni el ejercicio completo de recuperación. La
[matriz de compatibilidad local](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#offline--local-providers)
mantiene separados estos límites de capacidad y ciclo de vida.

> **Nota:** GitHub Models se retiró a finales de julio de 2026, así que esta lección usa Microsoft Foundry Models. Aquí encontrarás más detalles sobre cómo usar [Microsoft Foundry Models](https://learn.microsoft.com/azure/ai-foundry/model-inference/overview?WT.mc_id=academic-105485-koreyst) para crear prototipos con modelos de IA. 


## Mistral Large 3
Mistral Large 3 es actualmente el modelo insignia de Mistral y está diseñado para uso empresarial. En Microsoft Foundry está disponible con el ID de modelo `Mistral-Large-3`.

> **Nota:** En versiones anteriores de esta lección se usaba Mistral Large 2 (`Mistral-large-2407`). Ese modelo y su sucesor `Mistral-large-2411` se han retirado de Microsoft Foundry, por lo que los ejemplos ahora usan Mistral Large 3.

En comparación con las versiones anteriores de Mistral Large, el modelo ofrece
-  Una ventana de contexto más amplia: hasta 256k tokens
-  Pesos abiertos con licencia Apache 2.0 y una arquitectura dispersa de mezcla de expertos (MoE) arquitectura
-  Gran rendimiento multilingüe: incluye los idiomas inglés, francés, alemán, español, italiano, portugués, neerlandés, ruso, chino, japonés, coreano, árabe e hindi.

Gracias a estas características, Mistral Large destaca en 
- *generación aumentada por recuperación (RAG)* - gracias a la ventana de contexto más amplia
- *llamadas a funciones* - este modelo cuenta con llamadas a funciones nativas que permiten la integración con herramientas y API externas. Estas llamadas pueden realizarse en paralelo o una tras otra, de forma secuencial. 
- *generación de código* - este modelo destaca en la generación de código Python, Java, TypeScript y C++. 

### Ejemplo de RAG con Mistral Large 3 

En este ejemplo, usamos Mistral Large 3 para ejecutar un patrón RAG sobre un documento de texto. La pregunta está escrita en coreano y consulta sobre las actividades del autor antes de la universidad. 

Usa la versión de `text-embedding-3-small` (Azure `1`) para crear incrustaciones tanto del documento como de la pregunta. Una **incrustación** es una lista de números que representa el significado de un texto; FAISS busca en esas listas pasajes similares. Esto reemplaza la `embed-v-4-0` oferta alojada de Cohere, que se retira el **1 de junio de 2027**, sin cambiar el ejercicio de generación de Mistral.

Implementa el modelo de incrustación en el mismo recurso de Foundry y configura `AZURE_INFERENCE_EMBEDDINGS_MODEL` con el nombre de su implementación. Vuelve a ejecutar toda la celda de recuperación para volver a generar **todos los** vectores del documento y de la consulta, y reconstruir el índice. Aunque dos modelos produzcan la misma cantidad de valores, sus vectores no son intercambiables. Este cambio de incrustación no resuelve el bloqueo del ciclo de vida de la generación de Mistral.

Los ejemplos llaman a Microsoft Foundry Models con el `openai` paquete de Python (`pip install openai`) a través del punto de conexión compatible con OpenAI del recurso de Foundry `/openai/v1/` . 

La solicitud que se envía al modelo Mistral incluye tanto las preguntas como los fragmentos recuperados que son similares a la pregunta. Luego, el modelo proporciona una respuesta en lenguaje natural. 

```python 
pip install faiss-cpu
```

```python 
import requests
import numpy as np
import faiss
import os

from openai import OpenAI

# Get these from your Microsoft Foundry project's "Overview" page
endpoint = os.environ["AZURE_INFERENCE_ENDPOINT"]
model_name = "Mistral-Large-3"
token = os.environ["AZURE_INFERENCE_CREDENTIAL"]

# The openai SDK uses the Foundry resource's OpenAI-compatible /openai/v1/ route.
# This works whether your endpoint is the resource URL, ends in /models, or is a project endpoint.
# e.g. https://<resource>.services.ai.azure.com/models -> https://<resource>.services.ai.azure.com/openai/v1/
from urllib.parse import urlsplit

parsed_endpoint = urlsplit(endpoint)
resource_url = f"{parsed_endpoint.scheme}://{parsed_endpoint.netloc}"
base_url = f"{resource_url}/openai/v1/"

client = OpenAI(
    base_url=base_url,
    api_key=token,
)

response = requests.get('https://raw.githubusercontent.com/run-llama/llama_index/main/docs/examples/data/paul_graham/paul_graham_essay.txt')
text = response.text

chunk_size = 2048
chunks = [text[i:i + chunk_size] for i in range(0, len(text), chunk_size)]
len(chunks)

# Deploy text-embedding-3-small version 1; use it for both documents and queries.
embed_model_name = os.environ.get("AZURE_INFERENCE_EMBEDDINGS_MODEL", "text-embedding-3-small")

# The same client is used to create embeddings
embed_response = client.embeddings.create(
    input=chunks,
    model=embed_model_name
)



text_embeddings = []
for item in embed_response.data:
    length = len(item.embedding)
    text_embeddings.append(item.embedding)
text_embeddings = np.array(text_embeddings, dtype=np.float32)


d = text_embeddings.shape[1]
# Rebuild from these new document vectors; do not reuse an index from another model.
index = faiss.IndexFlatL2(d)
index.add(text_embeddings)

question = "저자가 대학에 오기 전에 주로 했던 두 가지 일은 무엇이었나요?"

question_embedding = client.embeddings.create(
    input=[question],
    model=embed_model_name
)

question_embeddings = np.array(question_embedding.data[0].embedding, dtype=np.float32)


D, I = index.search(question_embeddings.reshape(1, -1), k=2) # distance, index
retrieved_chunks = [chunks[i] for i in I.tolist()[0]]

prompt = f"""
Context information is below.
---------------------
{retrieved_chunks}
---------------------
Given the context information and not prior knowledge, answer the query.
Query: {question}
Answer:
"""


chat_response = client.chat.completions.create(
    messages=[
        {"role": "system", "content": "You are a helpful assistant."},
        {"role": "user", "content": prompt},
    ],
    temperature=1.0,
    top_p=1.0,
    max_tokens=1000,
    model=model_name
)

print(chat_response.choices[0].message.content)
```

## Mistral Small 
Mistral Small es otro modelo de la familia Mistral, perteneciente a la categoría/empresarial prémium. Como su nombre indica, este modelo es un modelo de lenguaje pequeño (SLM). Las ventajas de usar Mistral Small son las siguientes: 
- Ahorro de costos en comparación con los modelos LLM de Mistral, como Mistral Large y NeMo: reducción del precio del 80 %
- Baja latencia: respuestas más rápidas que las de los LLM de Mistral
- Flexible: se puede implementar en distintos entornos con menos restricciones en cuanto a los recursos necesarios. 


Mistral Small es ideal para: 
- Tareas basadas en texto, como resumen, análisis de opiniones y traducción. 
- Aplicaciones con solicitudes frecuentes gracias a su rentabilidad 
- Tareas de código de baja latencia, como revisiones y sugerencias de código 

> **Bloqueo del ciclo de vida:** `mistral-small-2503` quedó obsoleto el **9 de octubre de 2026** y se retirará el **15 de febrero de 2027**. No inicies una implementación nueva para este ejercicio. Consulta el [calendario de retirada de modelos de Foundry](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule?WT.mc_id=academic-105485-koreyst); el reemplazo debe conservar el objetivo de esta comparación con Mistral y contar con un contrato de API verificado.

## Comparación entre Mistral Small y Mistral Large 

Para mostrar las diferencias de latencia entre Mistral Small y Large, ejecuta las celdas que aparecen a continuación. 

Deberías notar una diferencia en los tiempos de respuesta de entre 3 y 5 segundos. Observa también la longitud y el estilo de las respuestas para la misma solicitud.  

```python 

import os 
from urllib.parse import urlsplit
from openai import OpenAI

endpoint = os.environ["AZURE_INFERENCE_ENDPOINT"]
model_name = "mistral-small-2503"
token = os.environ["AZURE_INFERENCE_CREDENTIAL"]

# Point the openai SDK at the Foundry resource's /openai/v1/ route
# e.g. https://<resource>.services.ai.azure.com/models -> https://<resource>.services.ai.azure.com/openai/v1/
parsed_endpoint = urlsplit(endpoint)
resource_url = f"{parsed_endpoint.scheme}://{parsed_endpoint.netloc}"
base_url = f"{resource_url}/openai/v1/"

client = OpenAI(
    base_url=base_url,
    api_key=token,
)

response = client.chat.completions.create(
    messages=[
        {"role": "system", "content": "You are a helpful coding assistant."},
        {"role": "user", "content": "Can you write a Python function to the fizz buzz test?"},
    ],
    temperature=1.0,
    top_p=1.0,
    max_tokens=1000,
    model=model_name
)

print(response.choices[0].message.content)

```

```python 

import os
from urllib.parse import urlsplit
from openai import OpenAI

endpoint = os.environ["AZURE_INFERENCE_ENDPOINT"]
model_name = "Mistral-Large-3"
token = os.environ["AZURE_INFERENCE_CREDENTIAL"]

# Point the openai SDK at the Foundry resource's /openai/v1/ route
# e.g. https://<resource>.services.ai.azure.com/models -> https://<resource>.services.ai.azure.com/openai/v1/
parsed_endpoint = urlsplit(endpoint)
resource_url = f"{parsed_endpoint.scheme}://{parsed_endpoint.netloc}"
base_url = f"{resource_url}/openai/v1/"

client = OpenAI(
    base_url=base_url,
    api_key=token,
)

response = client.chat.completions.create(
    messages=[
        {"role": "system", "content": "You are a helpful coding assistant."},
        {"role": "user", "content": "Can you write a Python function to the fizz buzz test?"},
    ],
    temperature=1.0,
    top_p=1.0,
    max_tokens=1000,
    model=model_name
)

print(response.choices[0].message.content)

```

## Mistral NeMo

Mistral NeMo es un modelo abierto publicado con licencia Apache 2.0. 

Se considera una mejora del LLM de código abierto anterior de Mistral, Mistral 7B. 

Otras características del modelo NeMo son: 

- *Tokenización más eficiente:* Este modelo usa el tokenizador Tekken en lugar del más utilizado tiktoken. Esto permite un mejor rendimiento con más idiomas y código. 

- *Ajuste fino:* El modelo base está disponible para el ajuste fino. Esto ofrece más flexibilidad para los casos de uso en los que puede ser necesario ajustar el modelo. 

- *Llamadas a funciones:* Mistral entrenó NeMo para realizar llamadas a funciones, lo que significa que el modelo puede pedirle a tu código que ejecute una herramienta. Tu entorno de ejecución también debe admitir llamadas a herramientas. En esta revisión, Foundry Local rechazó una solicitud de herramienta de función para la variante NeMo para CPU, así que prueba primero tu propia configuración.


### Comparación de tokenizadores 

En este ejemplo, veremos cómo Mistral NeMo gestiona la tokenización en comparación con Mistral Large. 

Ambos ejemplos usan la misma solicitud. Mistral NeMo introdujo el tokenizador Tekken, que necesita menos tokens que el tokenizador SentencePiece más antiguo que usaban las versiones anteriores de Mistral Large. Mistral Large 3 también usa ahora Tekken, así que ambos ejemplos deberían devolver la misma cantidad de tokens. 

> **Nota:** NeMo de Mistral ya no está disponible en el catálogo de modelos de Microsoft Foundry. Los ejemplos de tokenizadores que aparecen a continuación se ejecutan localmente con el `mistral-common` paquete, que descarga de Hugging Face el archivo de tokenizador de cada modelo, por lo que no necesitan una implementación de modelo ni una clave de API.

```bash
pip install "mistral-common[hf-hub]"
```

```python 
# Import needed packages:
from mistral_common.protocol.instruct.messages import (
    UserMessage,
)
from mistral_common.protocol.instruct.request import ChatCompletionRequest
from mistral_common.protocol.instruct.tool_calls import (
    Function,
    Tool,
)
from mistral_common.tokens.tokenizers.mistral import MistralTokenizer

# Load the Mistral tokenizer from Hugging Face

model_name = "mistralai/Mistral-Nemo-Instruct-2407"

tokenizer = MistralTokenizer.from_hf_hub(model_name)

# Tokenize a list of messages
tokenized = tokenizer.encode_chat_completion(
    ChatCompletionRequest(
        tools=[
            Tool(
                function=Function(
                    name="get_current_weather",
                    description="Get the current weather",
                    parameters={
                        "type": "object",
                        "properties": {
                            "location": {
                                "type": "string",
                                "description": "The city and state, e.g. San Francisco, CA",
                            },
                            "format": {
                                "type": "string",
                                "enum": ["celsius", "fahrenheit"],
                                "description": "The temperature unit to use. Infer this from the user's location.",
                            },
                        },
                        "required": ["location", "format"],
                    },
                )
            )
        ],
        messages=[
            UserMessage(content="What's the weather like today in Paris"),
        ],
        model=model_name,
    )
)
tokens, text = tokenized.tokens, tokenized.text

# Count the number of tokens
print(len(tokens))
```

```python
# Import needed packages:
from mistral_common.protocol.instruct.messages import (
    UserMessage,
)
from mistral_common.protocol.instruct.request import ChatCompletionRequest
from mistral_common.protocol.instruct.tool_calls import (
    Function,
    Tool,
)
from mistral_common.tokens.tokenizers.mistral import MistralTokenizer

# Load the Mistral tokenizer from Hugging Face

model_name = "mistralai/Mistral-Large-3-675B-Instruct-2512"

tokenizer = MistralTokenizer.from_hf_hub(model_name)

# Tokenize a list of messages
tokenized = tokenizer.encode_chat_completion(
    ChatCompletionRequest(
        tools=[
            Tool(
                function=Function(
                    name="get_current_weather",
                    description="Get the current weather",
                    parameters={
                        "type": "object",
                        "properties": {
                            "location": {
                                "type": "string",
                                "description": "The city and state, e.g. San Francisco, CA",
                            },
                            "format": {
                                "type": "string",
                                "enum": ["celsius", "fahrenheit"],
                                "description": "The temperature unit to use. Infer this from the user's location.",
                            },
                        },
                        "required": ["location", "format"],
                    },
                )
            )
        ],
        messages=[
            UserMessage(content="What's the weather like today in Paris"),
        ],
        model=model_name,
    )
)
tokens, text = tokenized.tokens, tokenized.text

# Count the number of tokens
print(len(tokens))
```

## El aprendizaje no termina aquí; continúa tu recorrido

Después de completar esta lección, consulta nuestra [colección de aprendizaje sobre IA generativa](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) para seguir ampliando tus conocimientos sobre IA generativa!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->