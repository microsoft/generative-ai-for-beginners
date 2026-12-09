# Construyendo con Modelos Mistral 

## Introducción 

Esta lección cubrirá: 
- Exploración de los diferentes Modelos Mistral 
- Comprensión de los casos de uso y escenarios para cada modelo 
- Exploración de ejemplos de código que muestran las características únicas de cada modelo. 

## Los Modelos Mistral 

En esta lección, exploraremos 3 diferentes modelos Mistral: 
**Mistral Large**, **Mistral Small** y **Mistral Nemo**. 

Mistral Large y Mistral Small están disponibles en [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) y se facturan según el uso a su suscripción de Azure. Mistral NeMo ya no se ofrece en Foundry, por lo que esta lección solo usa su tokenizador, que se ejecuta localmente sin una llamada a la API.

> **Nota:** GitHub Models fue retirado a finales de julio de 2026, por lo que esta lección utiliza Microsoft Foundry Models. Aquí hay más detalles sobre cómo usar [Microsoft Foundry Models](https://learn.microsoft.com/azure/ai-foundry/model-inference/overview?WT.mc_id=academic-105485-koreyst) para prototipar con modelos de IA. 


## Mistral Large 3
Mistral Large 3 es actualmente el modelo insignia de Mistral y está diseñado para uso empresarial. En Microsoft Foundry está disponible con el ID de modelo `Mistral-Large-3`.

> **Nota:** Las versiones anteriores de esta lección usaban Mistral Large 2 (`Mistral-large-2407`). Ese modelo y su sucesor `Mistral-large-2411` han sido retirados de Microsoft Foundry, por lo que ahora las muestras usan Mistral Large 3.

En comparación con versiones anteriores de Mistral Large, el modelo ofrece
-  Ventana de contexto más grande - hasta 256k tokens
-  Pesos abiertos bajo la Licencia Apache 2.0, utilizando una arquitectura dispersa de Mezcla de Expertos (MoE)
-  Rendimiento multilingüe fuerte - idiomas incluyen: inglés, francés, alemán, español, italiano, portugués, holandés, ruso, chino, japonés, coreano, árabe e hindi.

Con estas características, Mistral Large sobresale en 
- *Generación aumentada con recuperación (RAG)* - debido a la mayor ventana de contexto
- *Llamadas a funciones* - este modelo tiene llamadas a funciones nativas que permiten la integración con herramientas y APIs externas. Estas llamadas pueden hacerse tanto en paralelo como una tras otra en orden secuencial. 
- *Generación de código* - este modelo destaca en generación de Python, Java, TypeScript y C++. 

### Ejemplo RAG usando Mistral Large 3 

En este ejemplo, estamos usando Mistral Large 3 para ejecutar un patrón RAG sobre un documento de texto. La pregunta está escrita en coreano y consulta sobre las actividades del autor antes de la universidad. 

Utiliza el modelo Cohere Embed v4 (`embed-v-4-0`) para crear incrustaciones del documento de texto así como de la pregunta. Para este ejemplo, utiliza el paquete Python faiss como un almacén vectorial. 

Las muestras llaman a Microsoft Foundry Models con el paquete de Python `openai` (`pip install openai`) a través del endpoint `/openai/v1/` compatible con OpenAI del recurso Foundry. 

El prompt enviado al modelo Mistral incluye tanto las preguntas como los fragmentos recuperados que son similares a la pregunta. El modelo luego proporciona una respuesta en lenguaje natural. 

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

embed_model_name = "embed-v-4-0" # Cohere Embed v4

# The same client is used to create embeddings
embed_response = client.embeddings.create(
    input=chunks,
    model=embed_model_name
)



text_embeddings = []
for item in embed_response.data:
    length = len(item.embedding)
    text_embeddings.append(item.embedding)
text_embeddings = np.array(text_embeddings)


d = text_embeddings.shape[1]
index = faiss.IndexFlatL2(d)
index.add(text_embeddings)

question = "저자가 대학에 오기 전에 주로 했던 두 가지 일은 무엇이었나요?"

question_embedding = client.embeddings.create(
    input=[question],
    model=embed_model_name
)

question_embeddings = np.array(question_embedding.data[0].embedding)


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
Mistral Small es otro modelo en la familia Mistral bajo la categoría premier/enterprise. Como indica su nombre, este modelo es un Modelo de Lenguaje pequeño (SLM). Las ventajas de usar Mistral Small son: 
- Ahorro de costos comparado con LLM de Mistral como Mistral Large y NeMo - reducción de precio del 80%
- Baja latencia - respuesta más rápida comparado con los LLMs de Mistral
- Flexible - se puede desplegar en diferentes entornos con menos restricciones en recursos requeridos. 


Mistral Small es ideal para: 
- Tareas basadas en texto como resumen, análisis de sentimiento y traducción. 
- Aplicaciones donde se hacen solicitudes frecuentes debido a su rentabilidad 
- Tareas de código con baja latencia como revisión y sugerencias de código 

> **Nota:** El modelo original `Mistral-small` ha sido retirado de Microsoft Foundry. Los ejemplos usan `mistral-small-2503` (Mistral Small 3.1). Los modelos se retiran con el tiempo, así que revisa el [cronograma de retiro de modelos de Foundry](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule?WT.mc_id=academic-105485-koreyst) y usa el Mistral Small más reciente disponible en tu catálogo de Foundry si este ha sido retirado.

## Comparando Mistral Small y Mistral Large 

Para mostrar diferencias en latencia entre Mistral Small y Large, ejecuta las celdas a continuación. 

Deberías ver una diferencia en los tiempos de respuesta entre 3-5 segundos. También nota las longitudes y el estilo de las respuestas con el mismo prompt.  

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

Mistral NeMo es un modelo abierto lanzado bajo la Licencia Apache 2.0. 

Se considera una mejora del LLM open source anterior de Mistral, Mistral 7B. 

Algunas otras características del modelo NeMo son: 

- *Tokenización más eficiente:* Este modelo usa el tokenizador Tekken en lugar del más común tiktoken. Esto permite mejor rendimiento en más idiomas y código. 

- *Ajuste fino:* El modelo base está disponible para ajuste fino. Esto permite más flexibilidad para casos de uso donde se necesite ajuste fino. 

- *Llamada nativa a funciones* - Como Mistral Large, este modelo ha sido entrenado en llamadas a funciones. Esto lo hace único como uno de los primeros modelos open source en hacerlo. 


### Comparando tokenizadores 

En este ejemplo, veremos cómo Mistral NeMo maneja la tokenización en comparación con Mistral Large. 

Ambas muestras toman la misma indicación. Mistral NeMo introdujo el tokenizador Tekken, que necesita menos tokens que el tokenizador SentencePiece más antiguo utilizado por versiones anteriores de Mistral Large. Mistral Large 3 ahora también usa Tekken, por lo que deberías ver que ambas muestras devuelven el mismo número de tokens. 

> **Nota:** Mistral NeMo ya no se ofrece en el catálogo de modelos de Microsoft Foundry. Las muestras del tokenizador a continuación se ejecutan localmente con el paquete `mistral-common`, que descarga el archivo del tokenizador de cada modelo desde Hugging Face, por lo que no necesitan un despliegue de modelo ni una clave de API.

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

## El aprendizaje no termina aquí, continúa el viaje

Después de completar esta lección, consulta nuestra [colección de aprendizaje de IA generativa](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) para seguir mejorando tus conocimientos en IA generativa!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->